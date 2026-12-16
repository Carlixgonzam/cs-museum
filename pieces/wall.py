import io
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
VIDEO = HERE / "video"
WALL = VIDEO / "wall"
BRIGHT = 60
TITLE_END = 150
MARGIN = 46
NARROWEST, WIDEST = 0.74, 1.85
LONGEST_SIDE = 900


def moment(name, second):
    command = ["ffmpeg", "-loglevel", "error", "-ss", str(second), "-i", str(VIDEO / f"{name}.mp4"),
               "-frames:v", "1", "-c:v", "png", "-f", "image2pipe", "-"]
    return Image.open(io.BytesIO(subprocess.run(command, capture_output=True, check=True).stdout))


def runs(line):
    found, start = [], None
    for place, value in enumerate([*line, 0]):
        if value and start is None:
            start = place
        if not value and start is not None:
            found.append((start, place))
            start = None
    return found


def bright_parts(picture):
    return picture.convert("L").point(lambda shade: 255 if shade > BRIGHT else 0)


def left_half(marks):
    columns, _ = marks.crop((0, TITLE_END, marks.width, marks.height)).getprojection()
    gaps = [(a, b) for a, b in runs([not c for c in columns]) if b > 820 and 300 < a < 1240]
    if not gaps:
        return (0, TITLE_END, 1010, marks.height)
    start, end = max(gaps, key=lambda gap: min(gap[1], 1300) - max(gap[0], 760))
    return (0, TITLE_END, (start + end) // 2, marks.height)


def tighten(marks, area):
    box = marks.crop(area).getbbox()
    return tuple(area[k % 2] + box[k] for k in range(4))


def without_captions(marks, box):
    left, top, right, bottom = box
    _, rows = marks.crop(box).getprojection()
    bands = runs(rows)
    full = bottom - top
    while len(bands) > 1 and bands[-1][1] - bands[-1][0] < 44 and bands[-1][0] - bands[-2][1] > 12:
        if bands[-2][1] - bands[0][0] < 0.55 * full:
            break
        bands.pop()
    while len(bands) > 1 and bands[0][1] - bands[0][0] < 44 and bands[1][0] - bands[0][1] > 12:
        if bands[-1][1] - bands[1][0] < 0.55 * full:
            break
        bands.pop(0)
    return tighten(marks, (left, top + bands[0][0], right, top + bands[-1][1]))


def grow(box):
    left, top, right, bottom = box
    wide, tall = right - left + 2 * MARGIN, bottom - top + 2 * MARGIN
    wide, tall = max(wide, round(tall * NARROWEST)), max(tall, round(wide / WIDEST))
    middle, level = (left + right) // 2, (top + bottom) // 2
    return (middle - wide // 2, level - tall // 2, middle - wide // 2 + wide, level - tall // 2 + tall)


def cut(picture, marks, box):
    outer = grow(box)
    left, top, right, bottom = box
    sides = [
        (max(outer[0], 0), top, left, bottom),
        (left, max(outer[1], 0), right, top),
        (right, top, min(outer[2], picture.width), bottom),
        (left, bottom, right, min(outer[3], picture.height)),
    ]
    edges = list(box)
    for k, side in enumerate(sides):
        if side[0] < side[2] and side[1] < side[3] and not marks.crop(side).getbbox():
            edges[k] = side[k]
    canvas = Image.new("RGB", (outer[2] - outer[0], outer[3] - outer[1]))
    canvas.paste(picture.crop(edges), (edges[0] - outer[0], edges[1] - outer[1]))
    canvas.thumbnail((LONGEST_SIDE, LONGEST_SIDE), Image.LANCZOS)
    return canvas


def main(names):
    WALL.mkdir(exist_ok=True)
    chosen = json.loads((HERE / "wall.json").read_text())
    sizes_file = WALL / "sizes.json"
    sizes = json.loads(sizes_file.read_text()) if sizes_file.exists() else {}
    for path in sorted(VIDEO.glob("*.jpg")):
        name = path.stem
        if names and name not in names:
            continue
        choice = chosen.get(name, {})
        picture = (moment(name, choice["at"]) if "at" in choice else Image.open(path)).convert("RGB")
        marks = bright_parts(picture)
        if "area" in choice:
            box = tighten(marks, choice["area"])
        else:
            box = without_captions(marks, tighten(marks, left_half(marks)))
        result = cut(picture, marks, box)
        result.save(WALL / f"{name}.jpg", quality=86)
        sizes[name] = list(result.size)
    sizes_file.write_text(json.dumps(dict(sorted(sizes.items())), indent=0) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
