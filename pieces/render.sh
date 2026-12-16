#!/bin/sh
set -e
cd "$(dirname "$0")"
mkdir -p video
render() {
  manimgx render "$1.py" "$2" -o "video/$1.mp4" -r 1920x1080 --fps 30 --crf 26
  ffmpeg -loglevel error -y -i "video/$1.mp4" -update 1 -pix_fmt yuvj420p -q:v 3 "video/$1.jpg"
}
for piece in euclid:Euclid clock:Clock crt:ChineseRemainder cantor:Cantor pascal:Pascal hasse:Hasse; do
  file=${piece%%:*}
  if [ -z "$1" ] || [ "$1" = "$file" ]; then render "$file" "${piece##*:}"; fi
done
for path in *.py; do
  file=${path%.py}
  if grep -q "^class Room(Piece)" "$path" && { [ -z "$1" ] || [ "$1" = "$file" ]; }; then render "$file" Room; fi
done
rm -f video/*.png video/*.srt
uv run python wall.py $1
uv run python views.py $1
