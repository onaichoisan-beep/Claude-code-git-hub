# composite.py plan.json segdir mix.wav out.mp4
import json,subprocess,sys,math,numpy as np,cv2,os
S='/tmp/claude-0/s/363329874315/scratchpad'; FPS=50; OW,OH=1080,1920
plan=sorted(json.load(open(sys.argv[1])),key=lambda x:x['start']); SEG=sys.argv[2]; MIX=sys.argv[3]; OUT=sys.argv[4]
END=float(os.environ.get('END','131.4')); NF=round(END*FPS)
AW,AH=1620,2880
AROLL=f"{S}/aroll/A roll/roughcut.mp4"
# card geometry
CW,CH,CR=1080,1350,56; TR0,TR1=30.9,31.5
CARD_WIN=(367.5,595.5,1215.0,1518.75)   # x,y,w,h in A coords (4:5)
ANCH=(1166.0,1080.0)                    # face anchor in A coords
ZT={0:(1.0,1.10),3.429:(1.10,1.0),12.0:(1.0,1.08),14.286:(1.0,1.15),20.571:(1.12,1.0),32.0:(1.0,1.15),40.0:(1.12,1.0),
 43.429:(1.0,1.10),45.714:(1.0,1.18),53.714:(1.15,1.0),61.143:(1.0,1.28),68.571:(1.15,1.0),73.143:(1.0,1.12),80.571:(1.12,1.0),
 85.714:(1.0,1.10),95.143:(1.12,1.0),97.714:(1.0,1.10),101.714:(1.10,1.0),105.143:(1.0,1.18),113.143:(1.12,1.0),117.143:(1.0,1.10),
 119.429:(1.0,1.22),123.429:(1.12,1.0),125.714:(1.0,1.10),129.714:(1.12,1.0)}
# frame ownership
owner=[None]*NF
for k,p in enumerate(plan):
    for f in range(round(p['start']*FPS),min(round(p['end']*FPS),NF)): owner[f]=k
aseg=[]; f=0
while f<NF:
    if owner[f] is None:
        g=f
        while g<NF and owner[g] is None: g+=1
        aseg.append((f,g)); f=g
    else: f+=1
def zoom_at(f):
    for a,b in aseg:
        if a<=f<b:
            t0=a/FPS; key=min(ZT,key=lambda k:abs(k-t0))
            if abs(key-t0)>0.05: print('no zoom key for',t0); z0,z1=1.0,1.06
            else: z0,z1=ZT[key]
            dur=(b-a)/FPS
            if dur<1.3: z1=z0+max(-0.07,min(0.07,z1-z0))
            p=(f-a)/max(b-a-1,1); e=0.5-0.5*math.cos(math.pi*p)
            return z0+(z1-z0)*e
def ease(x): x=min(max(x,0),1); return 0.5-0.5*math.cos(math.pi*x)
def card_p(t): return ease((t-TR0)/(TR1-TR0))
def mask(w,h,r):
    if r<0.5: return None
    m=np.zeros((h*4,w*4),np.uint8); R=int(r*4)
    cv2.rectangle(m,(R,0),(w*4-R,h*4),255,-1); cv2.rectangle(m,(0,R),(w*4,h*4-R),255,-1)
    for cx,cy in ((R,R),(w*4-R,R),(R,h*4-R),(w*4-R,h*4-R)): cv2.circle(m,(cx,cy),R,255,-1)
    return (cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255)[...,None]
MASK0=mask(CW,CH,CR)
def warp(src,x,y,w,h,ow,oh):
    iw,ih=int(math.ceil(w)),int(math.ceil(h))
    M=np.float32([[1,0,-x],[0,1,-y]])
    c=cv2.warpAffine(src,M,(iw,ih),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.resize(c,(ow,oh),interpolation=cv2.INTER_AREA)
def a_frame(img,f):
    z=zoom_at(f); t=f/FPS; ax,ay=ANCH
    if t<TR0:
        x0,y0,w0,h0=CARD_WIN; ow,oh=CW,CH
    else:
        x0,y0,w0,h0=0,0,AW,AH; ow,oh=OW,OH
    w,h=w0/z,h0/z; x=ax-(ax-x0)/z; y=ay-(ay-y0)/z
    return warp(img,x,y,w,h,ow,oh)
def place(content,t):
    """content: card-sized (1350) or full (1920) frame; returns full 1080x1920 with card framing applied"""
    p=card_p(t)
    if p>=1:
        return content if content.shape[0]==OH else cv2.resize(content,(OW,OH))
    ch=int(round(CH+(OH-CH)*p)); r=CR*(1-p)
    if content.shape[0]!=ch:
        H=content.shape[0]
        if H>=ch: y=(H-ch)//2; content=content[y:y+ch]
        else: content=cv2.resize(content,(OW,ch))
    out=np.zeros((OH,OW,3),np.uint8); y0=(OH-ch)//2
    m=MASK0 if ch==CH else mask(OW,ch,r)
    out[y0:y0+ch]=content if m is None else (content.astype(np.float32)*m).astype(np.uint8)
    return out
A=subprocess.Popen(['ffmpeg','-v','error','-i',AROLL,'-vf',f'scale={AW}:{AH}:flags=lanczos,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=AW*AH*3*2)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-','-i',MIX,
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
    '-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
bproc=None; bk=None
for f in range(NF):
    raw=A.stdout.read(AW*AH*3)
    if len(raw)<AW*AH*3: print('A short at',f); break
    k=owner[f]; t=f/FPS
    if k is None:
        fr=a_frame(np.frombuffer(raw,np.uint8).reshape(AH,AW,3),f)
    else:
        if bk!=k:
            if bproc: bproc.stdout.close(); bproc.wait()
            h=1350 if plan[k].get('card') else 1920
            bproc=subprocess.Popen(['ffmpeg','-v','error','-i',f'{SEG}/{k:03d}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); bk=k; bh=h
        b=bproc.stdout.read(OW*bh*3)
        if len(b)<OW*bh*3: print('B short',k,f); b=last
        last=b; fr=np.frombuffer(b,np.uint8).reshape(bh,OW,3)
    enc.stdin.write(np.ascontiguousarray(place(fr,t)).tobytes())
    if f%500==0: print('frame',f,flush=True)
enc.stdin.close(); enc.wait(); A.kill(); print('done',OUT)
