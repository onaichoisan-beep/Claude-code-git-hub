import sys,os,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NF=[65,37,52,101]; W,H=1080,1920
CAP=[(.07,1.42,"What if you wrote a song",0),(1.42,2.72,"for someone you’d lost…",1),(3.0,4.1,"And they walked in…",0),(4.5,6.1,"and you didn’t recognize them?",1),(6.58,8.42,"In June 1975,",0),(8.46,10.3,"a band was at Abbey Road.",0)]
def cap(txt,it):
    f=ImageFont.truetype(D+'/fonts/Gelasio'+('-Italic' if it else '')+'.ttf',60); f.set_variation_by_axes([460])
    im=Image.new('RGBA',(W,H)); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); w=d.textlength(txt,font=f); assert w<W-160,(txt,w)
    d.text((W/2,1385),txt,font=f,fill=255,anchor='mm'); sh=m.filter(ImageFilter.GaussianBlur(26)).point(lambda v:min(255,int(v*2.6))); s2=m.filter(ImageFilter.GaussianBlur(4))
    a=np.maximum(np.asarray(sh)*.62,np.asarray(s2)*.8)/255; t=np.asarray(m)/255; return a[...,None],t[...,None]
caps=[(a,b,*cap(t,i)) for a,b,t,i in CAP]
yy,xx=np.mgrid[0:H,0:W]; vig=1-.30*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2)*2-.18,0,1)[...,None]
rng=np.random.default_rng(3); grain=[np.asarray(Image.fromarray((rng.normal(size=(H//2+40,W//2+40))*32+128).clip(0,255).astype('uint8')).resize((W+80,H+80),Image.BICUBIC)).astype(np.float32)/32-4 for _ in range(5)]
def frame(n,i,g):
    p=f'{D}/film/fr{n}/{i:04d}.png'; im=Image.open(p).convert('RGB'); t=(sum(NF[:n-1])+i)/24
    b=im.resize((180,320)); ba=np.clip(np.asarray(b).astype(np.float32)-165,0,90)*1.5; ba=Image.fromarray(ba.astype('uint8')).filter(ImageFilter.GaussianBlur(7)).resize((W,H),Image.BICUBIC)
    x=np.asarray(im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,45,2))).astype(np.float32); x=255-(255-x)*(255-np.asarray(ba)*.55)/255
    x=x*vig; k=grain[g%5]; ox,oy=(g*37)%80,(g*53)%80; x+=k[oy:oy+H,ox:ox+W,None]*1.9
    for a,b,s,tx in caps:
        o=min(1,(t-a)/.14,(b-t)/.12)
        if o>0: x=x*(1-s*o); x=x*(1-tx*o)+np.array([250,244,232],np.float32)*tx*o
    tt=t; e=min(1,(sum(NF)/24-t)/.3); x*=max(0,e); return x.clip(0,255).astype('uint8')
if sys.argv[1]=='test':
    fs=[frame(int(a),int(b),3) for a,b in (q.split(':') for q in sys.argv[2:])]; Image.fromarray(np.concatenate(fs,1)).resize((540*len(fs),960)).save(D+'/film/ft.jpg',quality=92)
else:
    from concurrent.futures import ThreadPoolExecutor
    pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -i {D}/vo/mix.wav -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 -c:a aac -b:a 256k -movflags +faststart {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
    L=[(n+1,i) for n,c in enumerate(NF) for i in range(c)]
    with ThreadPoolExecutor(4) as ex:
        for x in ex.map(lambda q:frame(q[1][0],q[1][1],q[0]),enumerate(L)): pr.stdin.write(x.tobytes())
    pr.stdin.close(); pr.wait()
