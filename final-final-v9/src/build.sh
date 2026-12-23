#!/usr/bin/env bash
# Full build. Usage: src/build.sh WORKDIR THREE_DIR   (THREE_DIR = node_modules/three)
set -e; cd "$(dirname "$0")/.."; W=$1; rm -rf $W/raw $W/paint
[ -d assets/mesh ] || python3 src/sculpt.py
python3 src/audio.py >/dev/null
for i in 0 1 2; do node src/capture.cjs $W/raw $((i*80)) $((i*80+80)) 1 $2 & done; wait
[ $(ls $W/raw | wc -l) = 240 ]; python3 src/paint.py $W/raw $W/paint
ffmpeg -v error -y -framerate 24 -i $W/paint/%04d.png -i assets/mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -t 10 renders/final-final-v9-test.mp4
