#!/bin/bash
# join.sh <episode>   chunks + mix.wav -> out/
cd "$(dirname "$0")"; e=$1
ffmpeg -v error -y -f concat -i eps/$e/parts/l.txt -i eps/$e/mix.wav -map 0:v -map 1:a -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest -c:v libx264 -preset medium -crf 20 -maxrate 12M -bufsize 20M out/$e.mp4
ffmpeg -v error -y -i out/$e.mp4 -c:v libx264 -preset medium -crf 27 -maxrate 3M -bufsize 6M -c:a aac -b:a 128k -movflags +faststart out/$e-small.mp4
ls -l out/$e*.mp4
