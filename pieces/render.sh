#!/bin/sh
set -e
cd "$(dirname "$0")"
mkdir -p video
for piece in euclid:Euclid clock:Clock crt:ChineseRemainder cantor:Cantor pascal:Pascal hasse:Hasse; do
  file=${piece%%:*}
  scene=${piece##*:}
  if [ -n "$1" ] && [ "$1" != "$file" ]; then continue; fi
  manimgx render "$file.py" "$scene" -o "video/$file.mp4" -r 1920x1080 --fps 30 --crf 26
  end=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "video/$file.mp4")
  ffmpeg -loglevel error -y -ss "$(echo "$end - 0.2" | bc)" -i "video/$file.mp4" -frames:v 1 -pix_fmt yuvj420p -q:v 3 "video/$file.jpg"
done
rm -f video/*.png video/*.srt
