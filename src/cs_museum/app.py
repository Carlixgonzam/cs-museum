import json
import secrets
from pathlib import Path

from fastapi import BackgroundTasks, FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from . import latex, scenes, storage
from .courses import COURSES, MUSEUM, ROUTES, is_room, known_topics
from .transcribe import TranscriptionError, transcribe

STATIC = Path(__file__).parent / "static"
PIECES = Path(__file__).resolve().parents[2] / "pieces" / "video"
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


def page(name: str) -> HTMLResponse:
    version = max(file.stat().st_mtime_ns for file in STATIC.rglob("*"))
    html = (STATIC / name).read_text(encoding="utf-8")
    return HTMLResponse(html.replace('"/static/', f'"/build/{version}/'))


def measures(name: str) -> dict:
    file = PIECES / name
    return json.loads(file.read_text()) if file.exists() else {}


def museum(entries: list[dict], uploads: bool = True) -> dict:
    pieces = sorted(p.stem for p in PIECES.glob("*.mp4"))
    exhibits = {
        topic: {**exhibit, "piece": exhibit.get("piece") or (topic if topic in pieces else None)}
        for topic, exhibit in MUSEUM.items()
    }
    return {
        "courses": COURSES,
        "exhibits": exhibits,
        "pieces": pieces,
        "routes": ROUTES,
        "paintings": measures("wall/sizes.json"),
        "views": measures("views.json"),
        "scene_model": scenes.model_name() if uploads else "",
        "uploads": uploads,
        "entries": [
            {
                "id": e["id"],
                "course": e["course"],
                "title": e.get("title", ""),
                "topics": e.get("topics", []),
                "pages": e.get("pages", 0),
                "created": e.get("created", ""),
                "status": e.get("status", "pending"),
            }
            for e in entries
        ],
    }


def create_app(access_key: str) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    app.mount("/static", StaticFiles(directory=STATIC), name="static")
    app.mount("/build/{version}", StaticFiles(directory=STATIC), name="build")
    PIECES.mkdir(parents=True, exist_ok=True)
    app.mount("/pieces", StaticFiles(directory=PIECES), name="pieces")
    scenes.DRAFTS.mkdir(parents=True, exist_ok=True)
    app.mount("/drafts", StaticFiles(directory=scenes.DRAFTS), name="drafts")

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

    @app.middleware("http")
    async def check_for_updates(request: Request, call_next):
        response = await call_next(request)
        response.headers.setdefault("Cache-Control", "no-cache")
        return response

    @app.exception_handler(storage.NotFound)
    async def not_found(_request, _error):
        return JSONResponse({"detail": "No existe."}, status_code=404)

    @app.get("/")
    def home_page():
        return page("home.html")

    @app.get("/plan")
    def plan_page():
        return page("plan.html")

    @app.get("/room/{course}/{topic}")
    def room_page(course: str, topic: str):
        if not is_room(course, topic):
            raise HTTPException(404, "No existe esa sala.")
        return page("room.html")

    @app.get("/catalog")
    def catalog_page():
        return page("catalog.html")

    @app.get("/routes")
    def routes_page():
        return page("routes.html")

    @app.get("/archive")
    def archive_page():
        return page("archive.html")

    @app.get("/upload")
    def upload_page():
        return page("upload.html")

    @app.get("/entry/{entry_id}")
    def entry_page(entry_id: str):
        storage.read(entry_id)
        return page("entry.html")

    @app.get("/api/courses")
    def get_courses():
        return COURSES

    @app.get("/api/museum")
    def get_museum():
        return museum(storage.list_entries())

    def room_or_404(course: str, topic: str) -> None:
        if not is_room(course, topic):
            raise HTTPException(404, "No existe esa sala.")

    @app.get("/api/rooms/{course}/{topic}/draft")
    def get_draft(course: str, topic: str):
        room_or_404(course, topic)
        return scenes.read_status(topic) or {"status": "none"}

    @app.post("/api/rooms/{course}/{topic}/draft", status_code=202)
    def start_draft(course: str, topic: str):
        room_or_404(course, topic)
        try:
            return scenes.start(course, topic)
        except scenes.SceneError as e:
            raise HTTPException(409, str(e))

    @app.post("/api/rooms/{course}/{topic}/draft/publish")
    def publish_draft(course: str, topic: str):
        room_or_404(course, topic)
        try:
            scenes.publish(topic)
        except scenes.SceneError as e:
            raise HTTPException(409, str(e))
        return {"piece": topic}

    @app.delete("/api/rooms/{course}/{topic}/draft")
    def discard_draft(course: str, topic: str):
        room_or_404(course, topic)
        try:
            scenes.discard(topic)
        except scenes.SceneError as e:
            raise HTTPException(409, str(e))
        return {"status": "none"}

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
