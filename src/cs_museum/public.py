import argparse
import html
import json
import re
import shutil
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .app import PIECES, STATIC, museum
from .courses import COURSES

SITE = "https://carlixgonzam.github.io"
FOLDER = "/cs-museum"
OUT = Path(__file__).resolve().parents[2] / "public"
PAGES = ["plan", "catalog", "routes"]
ABOUT = "Nueve cursos de matemáticas y computación montados como un museo: 269 salas con animaciones, y piezas que se pueden tocar."
PRIVATE = {"archive", "upload", "entry"}
LINK = re.compile(r"""(?<=["'`(])/(?=(?:static|pieces|room|plan|catalog|routes)\b)""")


def move(text: str) -> str:
    text = text.replace('"/api/museum"', f'"{FOLDER}/museum.json"')
    text = text.replace('href="/"', f'href="{FOLDER}/"').replace('href="/#', f'href="{FOLDER}/#')
    return LINK.sub(f"{FOLDER}/", text)


def without_private(text: str) -> str:
    text = re.sub(r'\n *<section class="page" id="recent-band".*?</section>', "", text, flags=re.S)
    return re.sub(r'\n *<a [^>]*href="/(?:archive|upload)".*?</a>', "", text)


def page(name: str, address: str, title: str = "", about: str = ABOUT, image: str = "/static/preview.jpg") -> str:
    text = without_private((STATIC / f"{name}.html").read_text(encoding="utf-8"))
    if title:
        text = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)} · CS Museum</title>", text)
    facts = {
        "og:type": "website",
        "og:site_name": "CS Museum",
        "og:locale": "es_CO",
        "og:title": title or "CS Museum",
        "og:description": about,
        "og:url": f"{SITE}{FOLDER}{address}",
        "og:image": f"{SITE}{FOLDER}{image}",
    }
    tags = [f'<meta name="description" content="{html.escape(about)}">', '<meta name="twitter:card" content="summary_large_image">']
    tags += [f'<meta property="{key}" content="{html.escape(value)}">' for key, value in facts.items()]
    return move(text.replace("  </head>", "".join(f"    {tag}\n" for tag in tags) + "  </head>"))


def missing() -> str:
    text = page("room", "/404", "Sala cerrada")
    text = re.sub(r'\n *<script type="module".*?</script>', "", text)
    note = f'<div class="page"><h1>Esta sala no existe</h1><p>Búscala en el <a href="{FOLDER}/catalog">índice</a>.</p></div>'
    return re.sub(r'(<main id="room">).*?(</main>)', rf"\1{note}\2", text)


def write(name: str, text: str) -> None:
    file = OUT / name
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding="utf-8")


def build() -> None:
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(STATIC, OUT / "static", ignore=lambda _, names: [n for n in names if Path(n).stem in PRIVATE or n.endswith(".html")])
    shutil.copytree(PIECES, OUT / "pieces")
    for file in (OUT / "static").rglob("*"):
        if file.suffix in {".js", ".css"}:
            file.write_text(move(file.read_text(encoding="utf-8")), encoding="utf-8")
    data = museum([], uploads=False)
    write("museum.json", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    write("index.html", page("home", "/"))
    for name, title in zip(PAGES, ["Plano", "Índice", "Recorridos"], strict=True):
        write(f"{name}.html", page(name, f"/{name}", title))
    for key, course in COURSES.items():
        for number, topic in enumerate(course["topics"], 1):
            address = f"/room/{key}/{topic['id']}"
            piece = data["exhibits"].get(topic["id"], {}).get("piece")
            about = f"Sala {number} de {course['name']}, en CS Museum."
            write(f"{address[1:]}.html", page("room", address, topic["title"], about, f"/pieces/{piece}.jpg"))
    write("404.html", missing())
    write(".nojekyll", "")


class Visitor(SimpleHTTPRequestHandler):
    def translate_path(self, path: str) -> str:
        asked = path.split("?")[0].split("#")[0]
        if not asked.startswith(FOLDER):
            return str(OUT / "404.html")
        file = Path(super().translate_path(asked.removeprefix(FOLDER) or "/"))
        page_file = file.with_name(f"{file.name}.html")
        return str(page_file if not file.exists() and page_file.exists() else file)

    def log_message(self, *_):
        pass


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--show", action="store_true")
    show = parser.parse_args().show
    build()
    files = [file for file in OUT.rglob("*") if file.is_file()]
    print(f"{len(files)} archivos, {sum(file.stat().st_size for file in files) / 1e6:.0f} MB en {OUT}")
    if show:
        print(f"Para verlo: http://localhost:8001{FOLDER}/")
        ThreadingHTTPServer(("127.0.0.1", 8001), partial(Visitor, directory=OUT)).serve_forever()


if __name__ == "__main__":
    main()
