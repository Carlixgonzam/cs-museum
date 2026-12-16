import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops

from wall import VIDEO, bright_parts, runs

SMALL = (960, 540)
TITLE_END = 72
EDGE = 14


def everything_drawn(name):
    command = ["ffmpeg", "-loglevel", "error", "-i", str(VIDEO / f"{name}.mp4"), "-vf", "fps=2,scale=960:540",
               "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(command, capture_output=True, check=True).stdout
    size = SMALL[0] * SMALL[1]
    marks = Image.new("L", SMALL)
    for start in range(0, len(raw) - size + 1, size):
        marks = ImageChops.lighter(marks, bright_parts(Image.frombytes("L", SMALL, raw[start:start + size])))
    return marks


def roomy(marks, area):
    box = marks.crop(area).getbbox()
    if not box:
        return None
    left, top = area[0] + box[0], area[1] + box[1]
    right, bottom = area[0] + box[2], area[1] + box[3]
    return [max(left - EDGE, area[0]), max(top - EDGE, area[1]), min(right + EDGE, area[2]), min(bottom + EDGE, area[3])]


def find_views(name):
    marks = everything_drawn(name)
    width, height = SMALL
    columns, _ = marks.crop((0, TITLE_END, width, height)).getprojection()
    gaps = [(a, b) for a, b in runs([not c for c in columns]) if b - a >= 6 and b > 400 and 260 < a < 640]
    if not gaps:
        return None
    start, end = max(gaps, key=lambda gap: gap[1] - gap[0])
    middle = (start + end) // 2
    areas = [(0, 0, width, TITLE_END), (0, TITLE_END, middle, height), (middle, TITLE_END, width, height)]
    found = [roomy(marks, area) for area in areas]
    if not all(found[1:]) or any(box[2] - box[0] < 170 for box in found[1:]):
        return None
    return [[round(2 * edge) for edge in box] for box in found if box]


def main(names):
    file = VIDEO / "views.json"
    views = json.loads(file.read_text()) if file.exists() else {}
    names = names or sorted(path.stem for path in VIDEO.glob("*.mp4"))
    with ThreadPoolExecutor(6) as helpers:
        for name, found in zip(names, helpers.map(find_views, names)):
            views[name] = found
    lines = [f'"{name}": {json.dumps(views[name])}' for name in sorted(views)]
    file.write_text("{\n" + ",\n".join(lines) + "\n}\n")


if __name__ == "__main__":
    main(sys.argv[1:])
