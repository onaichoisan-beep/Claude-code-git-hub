"""Paint pass: raw 3D frames -> brushed, graded frames with subtitles.  paint.py rawDir outDir"""
import cv2,numpy as np,sys,os,glob
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); raw,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); W,H=1920,1080
SUBS=[(2.9,4.35,"It's perfect."),(5.0,5.84,"Just one\u2026"),(5.84,7.40,"small change.")]
FONT=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',50)
def noise(seed,sx,sy,ang):
    r=np.random.default_rng(seed).normal(size=(H//2+200,W//2+200)).astype('f4')
    r=cv2.GaussianBlur(r,(0,0),sigmaX=sx,sigmaY=sy); h,w=r.shape
    r=cv2.warpAffine(r,cv2.getRotationMatrix2D((w/2,h/2),ang,1),(w,h),borderMode=cv2.BORDER_REFLECT)[100:-100,100:-100]
    return cv2.resize(r/r.std(),(W,H),interpolation=cv2.INTER_CUBIC)
def kuwahara(im,r):
    g=im.mean(2); k=r+1; best=None
    m=cv2.blur(im,(k,k),borderType=cv2.BORDER_REFLECT); mg=cv2.blur(g,(k,k)); v=cv2.blur(g*g,(k,k))-mg*mg
    num=0;den=0; o=k//2+1
    for dx,dy in((-o,-o),(o,-o),(-o,o),(o,o),(0,-o-1),(0,o+1),(-o-1,0),(o+1,0)):
        M=np.float32([[1,0,dx],[0,1,dy]]); f=lambda a:cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
        w=1/(f(v)+3e-5)**4; num=num+f(m)*w[...,None]; den=den+w
    return num/den[...,None]
yy,xx=np.mgrid[0:H,0:W].astype('f4'); VIG=1-.42*np.clip((((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.68))**2),0,1.4)[...,None]
def go(p):
    n=int(os.path.basename(p)[:4]); t=n/24; q=n//2; screen=t>=8.55
    im=cv2.imread(p).astype('f4')/255
    b=noise(100+q%6,9,1.3,32); b2=noise(200+q%6,6,1.1,-48)          # brush direction, re-dabbed on twos
    lum=im.mean(2,keepdims=True); wide=t<2.5; a=.3 if screen else .55 if wide else .5
    im=im*(1+a*(.10*b+.06*b2)[...,None])+a*.010*b[...,None]
    wx,wy=noise(300+q%6,5,5,0),noise(400+q%6,5,5,0); wa=.6 if screen else .9 if wide else 2.0
    im=cv2.remap(im.astype('f4'),xx+wa*wx,yy+wa*wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    im=np.clip(im,0,1); r=2 if screen else 3 if wide else 7; k=kuwahara(im,r); k=k*.8+im*.2 if (screen or wide) else kuwahara(k.astype('f4'),3)*.88+im*.12
    k=np.clip(k+.35*(k-cv2.GaussianBlur(k,(0,0),2.2)),0,1)
    glow=cv2.GaussianBlur(np.clip(k-.72,0,1),(0,0),26); k=k+glow*.9
    l=k.mean(2,keepdims=True); k=k+(np.array([.040,.044,.028],'f4')*(1-l)**4)       # green-black shadows (BGR)
    k=l+(k-l)*.90; k*=VIG
    k*=1+.022*noise(500+q%6,.8,.8,0)[...,None]
    if t>9.75: k*=0
    im8=(np.clip(k,0,1)*255).astype('u1')
    for a0,a1,s in SUBS:
        if a0<=t<a1:
            pi=Image.fromarray(im8[...,::-1]); d=ImageDraw.Draw(pi); d.text((W/2,968),s,font=FONT,fill=(244,190,62),anchor='mm',stroke_width=3,stroke_fill=(12,12,8)); im8=np.array(pi)[...,::-1]
    cv2.imwrite(f'{out}/{n:04d}.png',im8)
if __name__=='__main__':
    with Pool(4) as P: P.map(go,sorted(glob.glob(raw+'/*.png')),chunksize=4)
