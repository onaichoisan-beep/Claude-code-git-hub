#!/bin/bash
# render.sh <episode>   12 chunks, 4 at a time, joined with eps/<ep>/mix.wav -> out/<ep>.mp4 + out/<ep>-small.mp4
cd "$(dirname "$0")"; e=$1; ./build.sh $e || exit 1; P=eps/$e/parts; mkdir -p $P out; export NODE_PATH=$(npm root -g)
N=$(python3 -c "import json;print(int(json.load(open('eps/$e/timing.json'))['duration']*30))")
seq 0 11 | xargs -P${J:-4} -I{} bash -c 'i={};N='$N';node lib/render.mjs '$e' clip '$P'/p$(printf %02d $i).mp4 1080 30 $((N*i/12)) $((N*(i+1)/12)) > '$P'/$i.log 2>&1'
echo "unfinished chunks: $(grep -L done $P/*.log | wc -l)"; grep -h ERR $P/*.log | sort | uniq -c | head
for i in $(seq -w 0 11); do echo "file p$i.mp4"; done > $P/l.txt; ./join.sh $e; echo ALLDONE
