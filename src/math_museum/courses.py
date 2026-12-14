import json
from pathlib import Path

COURSES: dict = json.loads((Path(__file__).parent / "courses.json").read_text(encoding="utf-8"))


def known_topics(course: str, topics: list[str]) -> list[str]:
    ids = {t["id"] for t in COURSES[course]["topics"]}
    return [t for t in topics if t in ids]
