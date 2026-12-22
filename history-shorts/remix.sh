#!/bin/bash
# remix.sh <ep>  new mix.wav under the already rendered picture
cd "$(dirname "$0")"; e=$1; python3 eps/$e/score.py
for v in "" -small; do b=$([ -z "$v" ] && echo 192k || echo 128k); ffmpeg -v error -y -i out/$e$v.mp4 -i eps/$e/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a $b -movflags +faststart -shortest out/.$e$v.mp4 && mv out/.$e$v.mp4 out/$e$v.mp4; done
