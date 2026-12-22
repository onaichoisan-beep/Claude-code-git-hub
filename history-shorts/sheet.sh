#!/bin/bash
# sheet.sh <episode> [fractions]   contact sheets of every shot -> a fresh folder, printed at the end
cd "$(dirname "$0")"; ./build.sh $1 || exit 1; O=$(mktemp -d /tmp/sheet-$1-XXXX); export Q=${2:-.15,.5,.9} NODE_PATH=$(npm root -g)
for k in 0 1 2 3; do timeout 115 node lib/render.mjs $1 still $O ${WD:-360} mid $k 4 & done; wait
python3 - $O $(echo $Q | tr ',' '\n' | wc -l) <<'P'
from PIL import Image,ImageDraw
import glob,sys
O,n=sys.argv[1],int(sys.argv[2]);f=sorted(glob.glob(O+'/*.jpg'));W,H=300,533;c=8*n
for s in range(0,len(f),c):
    k=f[s:s+c];im=Image.new('RGB',(W*8,H*n))
    for i,p in enumerate(k):
        a=Image.open(p).resize((W-4,H-4));ImageDraw.Draw(a).text((6,6),p.split('/')[-1][:-4],fill='red');im.paste(a,((i//n)*W,(i%n)*H))
    im.save(f'{O}/sheet{s//c}.png')
print(len(f),'frames',O)
P
