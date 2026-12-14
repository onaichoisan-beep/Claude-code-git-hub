# composite4.py plan_v4.json captions.txt mix.wav out.mp4   (env END=sec, START=sec for tests)
import json,subprocess,sys,math,os,re,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/tmp/claude-0/s/363329874315/scratchpad'; FPS=50; OW,OH=1080,1920
plan=sorted(json.load(open(sys.argv[1])),key=lambda x:x['start']); CAP=sys.argv[2]; MIX=sys.argv[3]; OUT=sys.argv[4]
END=float(os.environ.get('END','131.4')); START=float(os.environ.get('START','0')); NF=round(END*FPS); F0=round(START*FPS)
AW,AH=1620,2880; AROLL=f"{S}/aroll/A roll/roughcut.mp4"
# ---------------- card geometry (matches reference: side margins, 4:5.2, rounded) ----------------
CW,CH,CR=1020,1320,70; TR0,TR1=30.9,31.5
ANCH=(1166.0,1080.0)                                    # his face in A coords
CARD_WIN=(367.5,595.5,1215.0,1215.0*CH/CW)
def ease(x): x=min(max(x,0.0),1.0); return 0.5-0.5*math.cos(math.pi*x)
def card_p(t): return ease((t-TR0)/(TR1-TR0))
# ---------------- frame ownership ----------------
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
# ---------------- A-roll zoom: quick eased move into each on-camera stretch, slow drift, bumps on key words --------
IMPACT={61.143:1.0,45.714:1.0,119.429:1.0,105.143:1.0,125.714:1.0,32.0:1.0,14.286:1.0}
BUMPS=[(33.24,0.06),(47.88,0.08),(64.56,0.12),(107.08,0.06),(120.34,0.10),(127.52,0.05),(129.92,0.06),(16.9,0.05)]
segz={}
for i,(a,b) in enumerate(aseg):
    t0=a/FPS; imp=any(abs(t0-k)<0.05 for k in IMPACT)
    if imp: zs,ze=1.0,1.24
    elif i%2==0: zs,ze=1.0,1.18
    else: zs,ze=1.24,1.05
    segz[a]=(zs,ze)
def zoom_at(f):
    for a,b in aseg:
        if a<=f<b:
            zs,ze=segz[a]; t=(f-a)/FPS; T=(b-a)/FPS; tau=0.5
            Fq=(1-math.exp(-t/tau))/(1-math.exp(-max(T,0.3)/tau))
            drift=0.012*t*(1 if ze>zs else -1)
            z=zs+(ze-zs)*min(Fq,1)+drift
            for tb,amp in BUMPS:
                if a/FPS<=tb<b/FPS: z+=amp*ease((f/FPS-tb+0.05)/0.45)
            return max(z,1.0)
    return 1.0
# outro A cuts to dissolve (frame indices from cut detection)
DISS=[round(c*FPS) for c in (127.06,128.08,129.08)]; DLEN=11
# ---------------- B-roll grading: pull every shot toward the A-roll's exposure/saturation ----------------
TY,TS=132.0,84.0
def grade_lut(Y,Sa):
    tgt=Y+(TY-Y)*0.65
    g=math.log(max(tgt,1)/255)/math.log(max(min(Y,250),1)/255); g=min(max(g,0.7),1.7)
    x=np.arange(256)/255.0; y=x**g
    k=0.86; hi=y>k; y[hi]=k+(1-k)*(1-np.exp(-(y[hi]-k)/(1-k)*1.2))/(1-math.exp(-1.2))*0.93   # soft highlight knee
    sat=(Sa+(TS-Sa)*0.6)/max(Sa,1); sat=min(max(sat,0.72),1.25)
    return np.clip(y*255,0,255).astype(np.uint8),sat
GR={k:grade_lut(*p['stats'][:2]) for k,p in enumerate(plan)}
def grade(fr,k):
    lut,sat=GR[k]
    ycc=cv2.cvtColor(fr,cv2.COLOR_RGB2YCrCb)
    ycc[...,0]=cv2.LUT(ycc[...,0],lut)
    if abs(sat-1)>0.02:
        c=ycc[...,1:].astype(np.float32)-128; ycc[...,1:]=np.clip(c*sat+128,0,255).astype(np.uint8)
    return cv2.cvtColor(ycc,cv2.COLOR_YCrCb2RGB)
# B zoom (videos only; stills already have a push-in baked)
def b_zoom(k,f):
    p=plan[k]; img=p['src'].lower().endswith(('.png','.jpg','.jpeg','.heic'))
    if img: return 1.0
    a=round(p['start']*FPS); b=round(p['end']*FPS); u=(f-a)/max(b-a-1,1)
    return 1.0+0.07*u if k%2==0 else 1.07-0.07*u
# ---------------- film burns (procedural light leak, screen-blended) ----------------
BURNS=[61.143,82.286,121.143]
rng=np.random.default_rng(7)
BLOBS={c:[(rng.uniform(-0.3,1.3),rng.uniform(0.1,0.9),rng.uniform(-1.6,1.6),rng.uniform(0.18,0.42),c2) for c2 in
        [(255,96,18),(255,160,52),(235,40,18),(255,226,170),(255,120,30)]] for c in BURNS}
yy,xx=np.mgrid[0:480,0:270]; xx=xx/270.0; yy=yy/480.0
def burn_layer(t):
    for c in BURNS:
        d=t-c
        if -0.34<=d<=0.7:
            env=ease((d+0.34)/0.34) if d<0 else math.exp(-d/0.26)
            env*=0.92+0.08*math.sin(d*61)
            L=np.zeros((480,270,3),np.float32)
            for x0,y0,vx,r,col in BLOBS[c]:
                cx=x0+vx*(d+0.34)*0.6; g=np.exp(-(((xx-cx)/r)**2+((yy-y0)/(r*1.6))**2))
                L+=g[...,None]*np.array(col,np.float32)/255
            L=np.clip(L*env*1.15,0,1)
            return cv2.resize(L,(OW,OH),interpolation=cv2.INTER_CUBIC)
    return None
# ---------------- captions ----------------
FD=f"{S}/fonts/"
FN={'n':ImageFont.truetype(FD+'Poppins-Bold.ttf',86),'b':ImageFont.truetype(FD+'Poppins-ExtraBold.ttf',132),'i':ImageFont.truetype(FD+'Poppins-ExtraBoldItalic.ttf',128)}
TRACK={'n':-0.045,'b':-0.05,'i':-0.04}
groups=[]
for line in open(CAP):
    for g in line.split('|'):
        ws=[]
        for tok in g.split():
            st='n'
            if tok[0]=='^': st='b'; tok=tok[1:]
            elif tok[0]=='*': st='i'; tok=tok[1:]
            w,t=tok.rsplit('@',1); ws.append((w,float(t),st))
        if ws: groups.append(ws)
for i,g in enumerate(groups):
    nxt=groups[i+1][0][1] if i+1<len(groups) else 131.4
    groups[i]=(g,min(nxt,g[-1][1]+1.2))
def word_sprite(w,st):
    f=FN[st]; tr=TRACK[st]*f.size
    widths=[f.getlength(ch) for ch in w]; W=int(sum(widths)+tr*(len(w)-1))+40
    asc,desc=f.getmetrics(); H=asc+desc+40
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); x=20
    for ch,cw in zip(w,widths): d.text((x,20),ch,font=f,fill=255); x+=cw+tr
    return im,asc,desc
SPR={}
def sprite(w,st):
    if (w,st) not in SPR: SPR[(w,st)]=word_sprite(w,st)
    return SPR[(w,st)]
CY=1215; MAXW=960
def layout(words):
    lines=[]; cur=[]; cls=None; curw=0
    for w,t,st in words:
        im,asc,desc=sprite(w,st); c='n' if st=='n' else 'B'; ww=im.width-40; sp=FN[st].size*0.2
        if cur and (c!=cls or curw+sp+ww>MAXW): lines.append((cls,cur)); cur=[]; curw=0
        cur.append((w,st,ww)); curw+=(sp if len(cur)>1 else 0)+ww; cls=c
    if cur: lines.append((cls,cur))
    hs=[(FN['b'].size*0.80 if c=='B' else FN['n'].size*0.86) for c,_ in lines]
    total=sum(hs); y=CY-total/2; pos=[]
    for (c,ws),h in zip(lines,hs):
        sizes=[FN[st].size for _,st,_ in ws]; sp=[s*0.2 for s in sizes]
        lw=sum(ww for *_,ww in ws)+sum(sp[1:]); x=OW/2-lw/2
        for j,(w,st,ww) in enumerate(ws):
            if j: x+=sp[j]
            pos.append((w,st,x,y+h)); x+=ww      # baseline at y+h
        y+=h
    return pos
SHADOW=None
def draw_caption(canvas_a,words,anim):
    """returns RGBA float overlay (H,W,4) region dict"""
    pos=layout(words); L=Image.new('L',(OW,OH),0)
    for j,(w,st,x,base) in enumerate(pos):
        im,asc,desc=sprite(w,st)
        if j==len(pos)-1 and anim<1:
            s=0.82+0.18*anim; im2=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.BICUBIC)
            im2=im2.point(lambda v:int(v*anim))
            cx=x-20+im.width/2; cy=base-asc-20+im.height/2+(1-anim)*14
            L.paste(im2,(int(cx-im2.width/2),int(cy-im2.height/2)),im2)
        else:
            L.paste(im,(int(x-20),int(base-asc-20)),im)
    return L
CAPCACHE={}
def caption_at(t):
    for g,end in groups:
        if g[0][1]-0.02<=t<end:
            vis=[w for w in g if w[1]-0.02<=t]
            if not vis: return None
            anim=min(1.0,(t-(vis[-1][1]-0.02))/0.12); anim=1-(1-anim)**3
            key=(id(g),len(vis),round(anim,2))
            if key not in CAPCACHE:
                if len(CAPCACHE)>400: CAPCACHE.clear()
                L=draw_caption(None,vis,anim)
                a=np.asarray(L,np.float32)/255
                sh=np.clip(np.asarray(L.filter(ImageFilter.GaussianBlur(18)),np.float32)/255*0.75+np.asarray(L.filter(ImageFilter.GaussianBlur(4)),np.float32)/255*0.35,0,0.8)
                sh=np.roll(sh,5,axis=0)
                ys,xs=np.nonzero(np.maximum(a,sh)>0.003)
                if len(ys)==0: CAPCACHE[key]=None
                else:
                    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
                    CAPCACHE[key]=(y0,y1,x0,x1,a[y0:y1,x0:x1,None],sh[y0:y1,x0:x1,None])
            return CAPCACHE[key]
    return None
# ---------------- geometry helpers ----------------
def mask(w,h,r):
    if r<0.5: return None
    m=np.zeros((h*4,w*4),np.uint8); R=int(r*4)
    cv2.rectangle(m,(R,0),(w*4-R,h*4),255,-1); cv2.rectangle(m,(0,R),(w*4,h*4-R),255,-1)
    for cx,cy in ((R,R),(w*4-R,R),(R,h*4-R),(w*4-R,h*4-R)): cv2.circle(m,(cx,cy),R,255,-1)
    return (cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255)[...,None]
MASK0=mask(CW,CH,CR)
def warp(src,x,y,w,h,ow,oh):
    sx=ow/w; sy=oh/h
    if sx<0.95:   # downscale: crop at 1:1 then area-resize
        M=np.float32([[1,0,-x],[0,1,-y]]); c=cv2.warpAffine(src,M,(int(math.ceil(w)),int(math.ceil(h))),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        return cv2.resize(c,(ow,oh),interpolation=cv2.INTER_AREA)
    M=np.float32([[sx,0,-x*sx],[0,sy,-y*sy]])
    return cv2.warpAffine(src,M,(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def a_frame(img,f):
    z=zoom_at(f); t=f/FPS; ax,ay=ANCH
    if t<TR0: x0,y0,w0,h0=CARD_WIN; ow,oh=CW,CH
    else: x0,y0,w0,h0=0,0,AW,AH; ow,oh=OW,OH
    w,h=w0/z,h0/z; x=ax-(ax-x0)/z; y=ay-(ay-y0)/z
    return warp(img,x,y,w,h,ow,oh)
def b_frame(fr,k,f):
    t=f/FPS; z=b_zoom(k,f); H,W=fr.shape[:2]
    p=card_p(t)
    if p<=0:   # card: crop to card aspect
        tw=W; th=W*CH/CW
        if th>H: th=H; tw=H*CW/CH
        tw/=z; th/=z
        return warp(fr,(W-tw)/2,(H-th)/2,tw,th,CW,CH)
    if z>1.001 or (W,H)!=(OW,OH):
        w,h=W/z,H/z; return warp(fr,(W-w)/2,(H-h)/2,w,h,OW,OH)
    return fr
def place(content,t):
    p=card_p(t)
    if p>=1: return content
    cw=int(round(CW+(OW-CW)*p)); ch=int(round(CH+(OH-CH)*p)); r=CR*(1-p)
    if content.shape[:2]!=(ch,cw):
        H,W=content.shape[:2]
        if H>=ch and W>=cw: y=(H-ch)//2; x=(W-cw)//2; content=content[y:y+ch,x:x+cw]
        else: content=cv2.resize(content,(cw,ch),interpolation=cv2.INTER_AREA)
    out=np.zeros((OH,OW,3),np.uint8); y0=(OH-ch)//2; x0=(OW-cw)//2
    m=MASK0 if (cw,ch)==(CW,CH) else mask(cw,ch,r)
    out[y0:y0+ch,x0:x0+cw]=content if m is None else (content.astype(np.float32)*m).astype(np.uint8)
    return out
# ---------------- main loop ----------------
A=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{F0/FPS:.4f}','-i',AROLL,'-vf',f'scale={AW}:{AH}:flags=lanczos,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=AW*AH*3*2)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-','-ss',f'{F0/FPS:.4f}','-i',MIX,
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
    '-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
bproc=None; bk=None; held=None; last=None
for f in range(F0,NF):
    raw=A.stdout.read(AW*AH*3)
    if len(raw)<AW*AH*3: print('A short at',f); break
    k=owner[f]; t=f/FPS
    if k is None:
        fr=a_frame(np.frombuffer(raw,np.uint8).reshape(AH,AW,3),f)
        for c in DISS:
            if c<=f<c+DLEN and held is not None:
                al=ease((f-c)/DLEN); fr=(fr.astype(np.float32)*al+held.astype(np.float32)*(1-al)).astype(np.uint8)
        if f+1 in DISS: held=fr.copy()
    else:
        if bk!=k:
            if bproc: bproc.stdout.close(); bproc.wait()
            info=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',plan[k]['seg']],capture_output=True,text=True).stdout.strip().split(',')
            bw,bh=int(info[0]),int(info[1])
            a0=round(plan[k]['start']*FPS)
            bproc=subprocess.Popen(['ffmpeg','-v','error','-i',plan[k]['seg'],'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); bk=k
            for _ in range(max(0,f-a0)): bproc.stdout.read(bw*bh*3)
        b=bproc.stdout.read(bw*bh*3)
        if len(b)<bw*bh*3: print('B short',k,f); b=last
        last=b; fr=b_frame(grade(np.frombuffer(b,np.uint8).reshape(bh,bw,3),k),k,f)
    out=place(fr,t)
    L=burn_layer(t)
    if L is not None:
        o=out.astype(np.float32)/255; out=((1-(1-o)*(1-L))*255).astype(np.uint8)
    c=caption_at(t)
    if c is not None:
        y0,y1,x0,x1,a,sh=c; reg=out[y0:y1,x0:x1].astype(np.float32)
        reg=reg*(1-sh); reg=reg*(1-a)+255*a; out[y0:y1,x0:x1]=reg.astype(np.uint8)
    enc.stdin.write(np.ascontiguousarray(out).tobytes())
    if f%500==0: print('frame',f,flush=True)
enc.stdin.close(); enc.wait(); A.kill(); print('done',OUT)
