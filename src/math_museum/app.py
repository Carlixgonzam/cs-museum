import secrets
from pathlib import Path

from fastapi import BackgroundTasks, FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import latex, storage
from .courses import COURSES, known_topics
from .transcribe import TranscriptionError, transcribe

STATIC = Path(__file__).parent / "static"
LOCAL_HOSTS = {"127.0.0.1", "::1"}
COOKIE_MAX_AGE = 60 * 60 * 24 * 365


class EntryChanges(BaseModel):
    title: str | None = None
    latex: str | None = None
    topics: list[str] | None = None


def run_transcription(entry_id: str) -> None:
    meta = storage.update(entry_id, status="transcribing", error=None)
    try:
        result = transcribe(storage.pages(entry_id), meta["course"], meta["title"])
    except TranscriptionError as e:
        storage.update(entry_id, status="error", error=str(e))
        return
    except Exception as e:
        storage.update(entry_id, status="error", error=f"Error inesperado: {e}")
        raise
    storage.write_latex(entry_id, result["latex"])
    storage.update(
        entry_id,
        status="ready",
        title=meta["title"] or result["title"],
        topics=known_topics(meta["course"], result["topics"]),
        unclear=result["unclear"],
        model=result["model"],
        usage=result["usage"],
    )


def create_app(access_key: str) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    app.mount("/static", StaticFiles(directory=STATIC), name="static")

    @app.middleware("http")
    async def require_key(request: Request, call_next):
        if request.client and request.client.host in LOCAL_HOSTS:
            return await call_next(request)
        given = request.query_params.get("key")
        if given and secrets.compare_digest(given, access_key):
            response = RedirectResponse(str(request.url.remove_query_params("key")), status_code=303)
            response.set_cookie("key", access_key, max_age=COOKIE_MAX_AGE, httponly=True, samesite="lax")
            return response
        if secrets.compare_digest(request.cookies.get("key", ""), access_key):
            return await call_next(request)
        return HTMLResponse(
            "<p style='font-family:serif;margin:3rem'>Abre el enlace que imprimió el servidor en la terminal.</p>",
            status_code=401,
        )

    @app.exception_handler(storage.NotFound)
    async def not_found(_request, _error):
        return JSONResponse({"detail": "No existe."}, status_code=404)

    @app.get("/")
    def index_page():
        return FileResponse(STATIC / "index.html")

    @app.get("/upload")
    def upload_page():
        return FileResponse(STATIC / "upload.html")

    @app.get("/entry/{entry_id}")
    def entry_page(entry_id: str):
        storage.read(entry_id)
        return FileResponse(STATIC / "entry.html")

    @app.get("/api/courses")
    def get_courses():
        return COURSES

    @app.get("/api/entries")
    def get_entries():
        return storage.list_entries()

    @app.post("/api/entries", status_code=201)
    async def create_entry(
        background: BackgroundTasks,
        course: str = Form(...),
        title: str = Form(""),
        pages: list[UploadFile] = File(...),
    ):
        if course not in COURSES:
            raise HTTPException(400, "Curso desconocido.")
        if not pages or len(pages) > 20:
            raise HTTPException(400, "Sube entre 1 y 20 páginas.")
        images = [await page.read() for page in pages]
        try:
            meta = storage.create(course, title, images)
        except OSError:
            raise HTTPException(400, "Alguna de las imágenes no se pudo abrir.")
        background.add_task(run_transcription, meta["id"])
        return meta

    @app.get("/api/entries/{entry_id}")
    def get_entry(entry_id: str):
        return {**storage.read(entry_id), "latex": storage.read_latex(entry_id)}

    @app.put("/api/entries/{entry_id}")
    def save_entry(entry_id: str, changes: EntryChanges):
        meta = storage.read(entry_id)
        if meta["status"] == "transcribing":
            raise HTTPException(409, "Todavía se está transcribiendo.")
        updates = {}
        if changes.title is not None:
            updates["title"] = changes.title.strip()
        if changes.topics is not None:
            updates["topics"] = known_topics(meta["course"], changes.topics)
        if changes.latex is not None:
            storage.write_latex(entry_id, changes.latex)
        return storage.update(entry_id, **updates)

    @app.post("/api/entries/{entry_id}/transcribe", status_code=202)
    def retranscribe(entry_id: str, background: BackgroundTasks):
        if storage.read(entry_id)["status"] == "transcribing":
            raise HTTPException(409, "Ya se está transcribiendo.")
        storage.update(entry_id, status="pending")
        background.add_task(run_transcription, entry_id)
        return {"status": "pending"}

    @app.get("/api/entries/{entry_id}/pages/{name}")
    def get_page(entry_id: str, name: str):
        return FileResponse(storage.page_path(entry_id, name), media_type="image/jpeg")

    @app.get("/api/entries/{entry_id}/tex")
    def download_tex(entry_id: str):
        meta = storage.read(entry_id)
        source = latex.document(meta["title"] or meta["id"], storage.read_latex(entry_id))
        return Response(
            source,
            media_type="application/x-tex; charset=utf-8",
            headers={"Content-Disposition": f'attachment; filename="{entry_id}.tex"'},
        )

    @app.post("/api/entries/{entry_id}/pdf")
    def build_pdf(entry_id: str):
        meta = storage.read(entry_id)
        pdf, log = latex.compile_pdf(meta["title"] or meta["id"], storage.read_latex(entry_id))
        if pdf is None:
            return JSONResponse({"log": log}, status_code=422)
        return Response(pdf, media_type="application/pdf")

    return app
