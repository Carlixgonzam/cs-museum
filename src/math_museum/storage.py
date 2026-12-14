import io
import json
import os
import re
import threading
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()

ROOT = Path(os.environ.get("MATH_MUSEUM_ARCHIVE", Path(__file__).resolve().parents[2] / "archive"))
MAX_SIDE = 2400

ENTRY_ID = re.compile(r"^\d{4}-\d{3}$")
PAGE_NAME = re.compile(r"^\d{2}\.jpg$")

lock = threading.Lock()


class NotFound(Exception):
    pass


def entry_dir(entry_id: str) -> Path:
    if not ENTRY_ID.match(entry_id):
        raise NotFound(entry_id)
    path = ROOT / entry_id
    if not path.is_dir():
        raise NotFound(entry_id)
    return path


def to_jpeg(data: bytes) -> bytes:
    image = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
    image = image.convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    out = io.BytesIO()
    image.save(out, "JPEG", quality=88)
    return out.getvalue()


def create(course: str, title: str, images: list[bytes]) -> dict:
    jpegs = [to_jpeg(data) for data in images]
    with lock:
        ROOT.mkdir(parents=True, exist_ok=True)
        taken = [int(p.name[5:]) for p in ROOT.glob(f"{course}-*") if ENTRY_ID.match(p.name)]
        entry_id = f"{course}-{max(taken, default=0) + 1:03d}"
        path = ROOT / entry_id
        (path / "pages").mkdir(parents=True)

    for i, jpeg in enumerate(jpegs, start=1):
        (path / "pages" / f"{i:02d}.jpg").write_bytes(jpeg)

    meta = {
        "id": entry_id,
        "course": course,
        "title": title.strip(),
        "created": datetime.now().isoformat(timespec="seconds"),
        "status": "pending",
        "pages": len(jpegs),
        "topics": [],
        "unclear": [],
    }
    write_meta(meta)
    write_latex(entry_id, "")
    return meta


def read(entry_id: str) -> dict:
    return json.loads((entry_dir(entry_id) / "meta.json").read_text(encoding="utf-8"))


def write_meta(meta: dict) -> None:
    path = ROOT / meta["id"] / "meta.json"
    path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update(entry_id: str, **changes) -> dict:
    with lock:
        meta = read(entry_id)
        meta.update(changes)
        write_meta(meta)
    return meta


def read_latex(entry_id: str) -> str:
    return (entry_dir(entry_id) / "transcription.tex").read_text(encoding="utf-8")


def write_latex(entry_id: str, text: str) -> None:
    (ROOT / entry_id / "transcription.tex").write_text(text, encoding="utf-8")


def pages(entry_id: str) -> list[Path]:
    return sorted((entry_dir(entry_id) / "pages").glob("*.jpg"))


def page_path(entry_id: str, name: str) -> Path:
    path = entry_dir(entry_id) / "pages" / name
    if not PAGE_NAME.match(name) or not path.is_file():
        raise NotFound(name)
    return path


def list_entries() -> list[dict]:
    if not ROOT.is_dir():
        return []
    entries = []
    for path in ROOT.iterdir():
        if ENTRY_ID.match(path.name) and (path / "meta.json").is_file():
            entries.append(json.loads((path / "meta.json").read_text(encoding="utf-8")))
    return sorted(entries, key=lambda m: m["created"], reverse=True)
