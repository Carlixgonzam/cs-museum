import json
from pathlib import Path

HERE = Path(__file__).parent
COURSES: dict = json.loads((HERE / "courses.json").read_text(encoding="utf-8"))
MUSEUM: dict = json.loads((HERE / "museum.json").read_text(encoding="utf-8"))
ROUTES: dict = json.loads((HERE / "routes.json").read_text(encoding="utf-8"))


def known_topics(course: str, topics: list[str]) -> list[str]:
    ids = {t["id"] for t in COURSES[course]["topics"]}
    return [t for t in topics if t in ids]


def is_room(course: str, topic: str) -> bool:
    return course in COURSES and any(t["id"] == topic for t in COURSES[course]["topics"])
