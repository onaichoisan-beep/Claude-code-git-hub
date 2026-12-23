#!/bin/bash
# patch.sh <ep> <t0-t1> [t0-t1...]   re-render only the chunks that cover these seconds, then join again
cd "$(dirname "$0")/.."; e=$1; shift; ./build.sh $e || exit 1; P=eps/$e/parts; export NODE_PATH=$(npm root -g)
N=$(python3 -c "import json;print(int(json.load(open('eps/$e/timing.json'))['duration']*30))")
C=$(python3 -c "
import sys;N=$N;s=set()
for a in sys.argv[1:]:
    x,y=[float(v)*30 for v in a.split('-')];s|={i for i in range(12) if N*i//12<y and N*(i+1)//12>x}
print(*sorted(s))" "$@"); echo "chunks: $C"
echo $C | tr ' ' '\n' | xargs -P${J:-4} -I{} bash -c 'i={};N='$N';node lib/render.mjs '$e' clip '$P'/p$(printf %02d $i).mp4 1080 30 $((N*i/12)) $((N*(i+1)/12)) > '$P'/$i.log 2>&1'
echo "unfinished chunks: $(grep -L done $P/*.log | wc -l)"; ./join.sh $e; echo ALLDONE
