import sys,glob
from PIL import Image
ims=[Image.open(f) for e in sys.argv[2:] for f in sorted(glob.glob(sorted(glob.glob(f'/tmp/sheet-{e}-*'),key=lambda p:__import__('os').path.getmtime(p))[-1]+'/sheet*.png'))]
rows=[]
W=2400;H=sum(i.height for i in ims);o=Image.new('RGB',(W,H));y=0
for i in ims:o.paste(i,(0,y));y+=i.height
k=min(1,2200/max(o.size));o.resize((int(W*k),int(H*k))).save(sys.argv[1])
