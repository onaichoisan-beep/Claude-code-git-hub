#!/bin/bash
# ./lib/peek.sh <ep> t1,t2,... : a quick strip of stills at the given times -> /tmp/peek-<ep>.png
cd "$(dirname "$0")/.."; ./build.sh $1 >/dev/null; export NODE_PATH=$(npm root -g); D=$(mktemp -d)
IFS=, read -ra A <<< "$2"; H=$(( (${#A[@]}+1)/2 )); a=$(IFS=,;echo "${A[*]:0:$H}"); b=$(IFS=,;echo "${A[*]:$H}")
node lib/render.mjs $1 still $D 360 $a >/dev/null & [ -n "$b" ] && node lib/render.mjs $1 still $D 360 $b >/dev/null & wait
python3 - $D $1 <<'P'
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));n=min(8,len(f));c=Image.new('RGB',(300*n,533*((len(f)+n-1)//n)))
for i,x in enumerate(f):c.paste(Image.open(x).resize((300,533)),(i%n*300,i//n*533))
c.save(f'/tmp/peek-{sys.argv[2]}.png');print(len(f),'stills')
P
