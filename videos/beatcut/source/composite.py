# composite4.py plan_v4.json captions.txt mix.wav out.mp4   (env END=sec, START=sec for tests)
import json,subprocess,sys,math,os,re,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.environ.get('WORK','.'); FPS=50; OW,OH=1080,1920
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
EXTRA=[7.4286]   # A-roll stretches restored after v6: keep every later segment's zoom unchanged
for i,(a,b) in enumerate(aseg):
    t0=a/FPS; imp=any(abs(t0-k)<0.05 for k in IMPACT)
    ie=i-sum(1 for a2,_ in aseg[:i] if any(abs(a2/FPS-e)<0.05 for e in EXTRA))
    if any(abs(t0-e)<0.05 for e in EXTRA): zs,ze=1.24,1.08
    elif imp: zs,ze=1.0,1.24
    elif ie%2==0: zs,ze=1.0,1.18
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
# ---------------- captions (reference style: fixed layout, words wipe in left->right at final spot) ----------------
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
    groups[i]=[g,min(nxt,g[-1][1]+1.2),None]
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
MAXW=940
def layout(words,CY):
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
            pos.append((w,st,x,y+h)); x+=ww
        y+=h
    return pos,total
# --- face-aware placement: never over a detected face ---
FACES=json.load(open(os.environ.get('FACES',f'{S}/edit/faces_v9.json')))
def faces_in(t0,t1):
    out=[]
    for i in range(max(0,int(t0*10)-1),min(int(t1*10)+2,len(FACES))):
        for x,y,w,h,sc in FACES[i]: out.append((x-30,y-0.3*h-20,x+w+30,y+h+30,3.0))
    return out
# products held up in the card shots: captions must not sit on them
PRODUCTS=[(1.714,3.429,[(270,1030,615,1560)]),
          (5.143,7.429,[(190,1075,710,1465)]),
          (10.286,12.0,[(100,1020,975,1610),(730,840,915,1045)]),
          (8.286,10.286,[(560,640,960,1180)]),
          (18.857,20.571,[(380,800,1010,1350)]),
          (27.429,29.714,[(40,560,1040,780)]),
          (29.714,32.0,[(40,420,1040,660)]),
          (41.143,43.429,[(40,1380,1040,1700)]),
          (16.571,18.857,[(60,560,1020,1620)]),
          (32.0,33.143,[(330,120,850,1470)])]
def products_in(t0,t1):
    return [(x0,y0,x1,y1,1.0) for a,b,bx in PRODUCTS if t0<b and t1>a for x0,y0,x1,y1 in bx]
def block_rect(words,cy,s):
    pos,hgt=layout(words,cy); xs=[];xe=[]
    for w,st,x,base in pos:
        im,asc,desc=sprite(w,st); xs.append(x); xe.append(x+im.width-40)
    x0,x1=min(xs),max(xe)
    return (540+(x0-540)*s-10, cy-(hgt/2+10)*s, 540+(x1-540)*s+10, cy+(hgt/2+28)*s)
def overlap(r,obs):
    return sum(wt*max(0,min(r[2],o[2])-max(r[0],o[0]))*max(0,min(r[3],o[3])-max(r[1],o[1])) for *o,wt in [(*q[:4],q[4]) for q in obs])
CANDS=[1215]+sorted(range(560,1561,10),key=lambda c:abs(c-1215))
for g in groups:
    words,end,_=g; t0=words[0][1]; obs=faces_in(t0,end)+products_in(t0,end)
    lo,hi=(330,1590) if t0<31.0 else (200,1640)
    best=None
    for s_ in (1.0,0.88,0.76):
        for cy in CANDS:
            r=block_rect(words,cy,s_)
            if r[1]<lo or r[3]>hi: continue
            if overlap(r,obs)==0: best=(cy,s_); break
        if best: break
    if best is None:
        best=min(((cy,0.76) for cy in CANDS if lo<=block_rect(words,cy,0.76)[1] and block_rect(words,cy,0.76)[3]<=hi),key=lambda c:overlap(block_rect(words,c[0],0.76),obs))
    g[2]=best
if os.environ.get('CAPDBG'):
    for g in groups:
        if g[0][0][1]<13.5 or 37<g[0][0][1]<44: print('CAP',' '.join(w for w,_,_ in g[0]),g[0][0][1],g[2])

# ---------------- hero captions (client reference: gradient punch words, glow, staggered ladder, pop-in) ----------------
HF={'big':ImageFont.truetype(FD+'Poppins-ExtraBoldItalic.ttf',168),'s':ImageFont.truetype(FD+'Poppins-BoldItalic.ttf',72)}
GRAD={'orange':((255,214,90),(255,118,38)),'lime':((244,255,130),(150,238,40)),'blue':((120,198,255),(38,104,255)),
      'red':((255,128,96),(226,28,52)),'gold':((255,238,150),(255,176,36)),'green':((140,255,130),(28,206,92))}
# (end, lines); each word: (text, time, style)
HEROES=[
 (31.36,[[('Amazon',29.80,'orange'),('par',30.16,'s')],[('launch',30.54,'lime')],[('kar',30.88,'s'),('diya',31.12,'s')]]),
 (34.84,[[('business',33.24,'blue')],[('IDEAS',33.66,'lime')],[('hi',34.12,'s'),('nahi',34.48,'s'),('deta',34.68,'s')]]),
 (57.64,[[('ideas',56.58,'s')],[('NAHI',56.84,'red')],[('hote',57.32,'s')]]),
 (60.96,[[('but',59.32,'s'),('they',59.48,'s')],[("don't",59.68,'green'),('know',60.06,'s')],[('how',60.16,'s'),('to',60.38,'s')],[('START',60.62,'gold')]]),
 (63.02,[[('SOLVE',62.12,'lime')],[('karne',62.36,'s'),('ke',62.70,'s'),('liye',62.94,'s')]]),
 (79.28,[[('90',77.52,'gold'),('DAYS',77.90,'gold')],[('tak',78.28,'s'),('kaam',78.54,'orange')],[('karunga',78.74,'s')]]),
 (113.22,[[('SERIOUS',112.24,'red')],[('ho',112.62,'s')]]),
 (121.26,[[('APPLY',120.34,'lime')],[('karein',120.70,'s')]]),
 (122.96,[[('get',122.16,'s'),('it',122.46,'s')],[('sorted',122.60,'lime')]]),
 # v9: more punch moments
 (4.28,[[('UMM',3.52,'gold')],[('Lifestyle',3.92,'orange')]]),
 (13.5,[[('mere',11.44,'s'),('khud',12.04,'s'),('ke',12.34,'s')],[('BRAND',12.56,'gold')],[('ke',12.74,'s'),('products',13.02,'s'),('hai',13.20,'s')]]),
 (23.4,[[('main',22.58,'s')],[('CHINA',22.74,'red')],[('gaya',23.16,'s')]]),
 (73.12,[[('guided',71.54,'green')],[('mentorship',71.80,'gold')],[('karni',72.36,'s'),('hai',72.94,'s')]]),
 (83.34,[[('aapko',81.98,'s')],[('ROAD',82.36,'orange'),('MAP',82.60,'orange')],[('denge',82.84,'s')]]),
 (100.98,[[('business',99.80,'blue')],[('IDEA',100.16,'lime')],[('hai',100.58,'s')]]),
 (116.46,[[('product',114.74,'gold')],[('LAUNCH',114.98,'orange')],[('karna',115.30,'s'),('chahte',115.70,'s'),('ho',116.12,'s')]]),
 (118.36,[[('online',116.46,'blue')],[('BUSINESS',116.84,'lime')],[('karna',117.24,'s'),('chahte',117.70,'s'),('ho',118.06,'s')]]),
]
HSPANS=[(min(w[1] for l in L for w in l)-0.02,e) for e,L in HEROES]
# a hero ends no later than the next normal caption starts
_st=sorted(g[0][0][1] for g in groups if not any(a<=g[0][0][1]<b for a,b in HSPANS))
for i,(e,L) in enumerate(HEROES):
    t0=min(w[1] for l in L for w in l); nx=[x for x in _st if t0+0.05<x]
    if nx and nx[0]-0.08<e: HEROES[i]=(nx[0]-0.08,L)
    if os.environ.get('CAPDBG'): print('HEROEND',t0,e,HEROES[i][0])
DROPPED=[g for g in groups if any(a<=g[0][0][1]<b for a,b in HSPANS)]
groups=[g for g in groups if not any(a<=g[0][0][1]<b for a,b in HSPANS)]
for g in groups:
    for a,b in HSPANS:
        if g[0][0][1]<a<g[1]: g[1]=a
if os.environ.get('CAPDBG'):
    for g in DROPPED: print('DROP',' '.join(w for w,_,_ in g[0]),g[0][0][1],g[1])
HSPR={}
def hero_sprite(txt,st):
    key=(txt,st)
    if key in HSPR: return HSPR[key]
    f=HF['big'] if st!='s' else HF['s']; tr=(-0.035 if st!='s' else -0.02)*f.size
    ws=[f.getlength(c) for c in txt]; W=int(sum(ws)+tr*(len(txt)-1))+120; asc,desc=f.getmetrics(); H=asc+desc+120
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); x=60
    for c,cw in zip(txt,ws): d.text((x,60),c,font=f,fill=255); x+=cw+tr
    A=np.asarray(m,np.float32)/255
    if st=='s': col=np.ones((H,W,3),np.float32)*255; glow=None
    else:
        c0,c1=[np.array(c,np.float32) for c in GRAD[st]]; ys,ye=60+asc*0.18,60+asc+desc*0.3
        k=np.clip((np.arange(H)-ys)/(ye-ys),0,1)[:,None,None]; col=np.broadcast_to(c0*(1-k)+c1*k,(H,W,3)).copy()
        glow=(c0+c1)/2
    sh=cv2.GaussianBlur(A,(0,0),10 if st!='s' else 6); sh=np.roll(sh,6,axis=0)*0.6
    rgb=np.zeros((H,W,3),np.float32); al=sh.copy()            # dark shadow first
    if glow is not None:
        g=cv2.GaussianBlur(A,(0,0),20)*0.75
        rgb=rgb*(1-g[...,None])+glow*g[...,None]; al=al+g*(1-al)
    rgb=rgb*(1-A[...,None])+col*A[...,None]; al=A+al*(1-A)
    HSPR[key]=(rgb,al,asc,W-120); return HSPR[key]
OFFS=[-60,55,-25,60]
def hero_layout(L,cy):
    rows=[]
    for i,line in enumerate(L):
        big=any(st!='s' for _,_,st in line); h=HF['big'].size*0.84 if big else HF['s'].size*1.0
        wsum=sum(hero_sprite(t,st)[3] for t,_,st in line)+22*(len(line)-1)
        rows.append((line,h,wsum,OFFS[i%4]))
    tot=sum(r[1] for r in rows); y=cy-tot/2; out=[]
    for line,h,wsum,off in rows:
        x=min(max(OW/2+off-wsum/2,50),OW-50-wsum)
        for t,tm,st in line:
            rgb,al,asc,w=hero_sprite(t,st); out.append((t,tm,st,x,y+h)); x+=w+22
        y+=h
    return out,tot
for hi,(e,L) in enumerate(HEROES):
    t0=min(w[1] for l in L for w in l); obs=faces_in(t0,e-0.15)+products_in(t0,e-0.15)
    lo,hi_=(330,1590) if t0<31.0 else (200,1660)
    best=None
    for sc in (1.0,0.88,0.76,0.64):
        for cy in CANDS:
            pos,tot=hero_layout(L,cy)
            x0=min(p[3] for p in pos); x1=max(p[3]+hero_sprite(p[0],p[2])[3] for p in pos)
            r=(540+(x0-540)*sc-10,cy-(tot/2+20)*sc,540+(x1-540)*sc+10,cy+(tot/2+30)*sc)
            if r[1]<lo or r[3]>hi_: continue
            if overlap(r,obs)==0: best=(cy,sc); break
        if best: break
    HEROES[hi]=(e,L,best or (1215,0.76))
    if os.environ.get('CAPDBG'): print('HERO',t0,HEROES[hi][2])
def hero_at(t):
    for e,L,(cy,sc) in HEROES:
        t0=min(w[1] for l in L for w in l)
        if not (t0-0.02<=t<e+0.08): continue
        fade=1.0 if t<e else 1-(t-e)/0.08
        pos,_=hero_layout(L,cy)
        canvas=np.zeros((OH,OW,3),np.float32); A=np.zeros((OH,OW),np.float32); any_=False
        for txt,tm,st,x,base in pos:
            if t<tm-0.02: continue
            p=min(1.0,(t-(tm-0.02))/0.14); k=1+0.22*(1-eo(p)); a=min(1.0,(t-(tm-0.02))/0.06)
            rgb,al,asc,w=hero_sprite(txt,st)
            S_=k*sc; cx=x+w/2; cyw=base-asc*0.45
            gx=540+(cx-540)*sc; gy=cy+(cyw-cy)*sc
            M=np.float32([[S_,0,gx-S_*(60+w/2)],[0,S_,gy-S_*(60+asc*0.55)]])
            r2=cv2.warpAffine(rgb,M,(OW,OH),flags=cv2.INTER_LINEAR); a2=cv2.warpAffine(al,M,(OW,OH),flags=cv2.INTER_LINEAR)*a*fade
            canvas=canvas*(1-a2[...,None])+r2*a2[...,None]; A=a2+A*(1-a2); any_=True
        if any_: return canvas,A
    return None
WIPE=0.10; FADE=0.08
CAPCACHE={}
def render_state(gi,nvis,wipe):
    words,end,(CY,SC)=groups[gi]
    pos,_=layout(words,CY); L=Image.new('L',(OW,OH),0)
    for j,(w,st,x,base) in enumerate(pos[:nvis]):
        im,asc,desc=sprite(w,st)
        if j==nvis-1 and wipe<1:
            a=np.asarray(im,np.float32); W=a.shape[1]; edge=20+(W-20)*wipe
            ramp=np.clip((edge-np.arange(W))/14.0,0,1)[None,:]
            im=Image.fromarray((a*ramp).astype(np.uint8))
        L.paste(im,(int(x-20),int(base-asc-20)),im)
    if SC!=1.0:
        M=np.float32([[SC,0,(1-SC)*OW/2],[0,SC,(1-SC)*CY]])
        L=Image.fromarray(cv2.warpAffine(np.asarray(L),M,(OW,OH),flags=cv2.INTER_AREA))
    a=np.asarray(L,np.float32)/255
    sh=np.clip(np.asarray(L.filter(ImageFilter.GaussianBlur(18)),np.float32)/255*0.75+np.asarray(L.filter(ImageFilter.GaussianBlur(4)),np.float32)/255*0.35,0,0.8)
    sh=np.roll(sh,5,axis=0)
    ys,xs=np.nonzero(np.maximum(a,sh)>0.003)
    if len(ys)==0: return None
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    return (y0,y1,x0,x1,a[y0:y1,x0:x1,None],sh[y0:y1,x0:x1,None])
def captions_at(t):
    out=[]
    for gi,(words,end,CY) in enumerate(groups):
        if words[0][1]-0.02<=t<end+FADE:
            fade=1.0 if t<end else 1-(t-end)/FADE
            vis=[w for w in words if w[1]-0.02<=t]
            if not vis: continue
            wipe=min(1.0,(t-(vis[-1][1]-0.02))/WIPE)
            key=(gi,len(vis),round(wipe,2))
            if key not in CAPCACHE:
                if len(CAPCACHE)>300: CAPCACHE.clear()
                CAPCACHE[key]=render_state(gi,len(vis),wipe)
            if CAPCACHE[key] is not None: out.append((CAPCACHE[key],fade))
    return out
# ---------------- motion graphics (glass panels, top band, above faces) ----------------
GOLD=(245,194,107); SS=2
WEB=[(124.3,129.5)]   # website only as the closing CTA
FG={'cap':ImageFont.truetype(FD+'Poppins-SemiBold.ttf',26*SS),'row':ImageFont.truetype(FD+'Poppins-SemiBold.ttf',38*SS),
    'rowb':ImageFont.truetype(FD+'Poppins-Bold.ttf',40*SS),'big':ImageFont.truetype(FD+'Poppins-ExtraBold.ttf',92*SS),
    'lab':ImageFont.truetype(FD+'Poppins-SemiBold.ttf',24*SS),'btn':ImageFont.truetype(FD+'Poppins-Bold.ttf',38*SS),'web':ImageFont.truetype(FD+'Poppins-SemiBold.ttf',34*SS)}
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def spaced(d,xy,text,font,fill,track=0.12,anchor='l'):
    x,y=xy; ws=[font.getlength(c) for c in text]; tot=sum(ws)+track*font.size*(len(text)-1)
    if anchor=='m': x-=tot/2
    for c,w in zip(text,ws): d.text((x,y),c,font=font,fill=fill); x+=w+track*font.size
    return tot
def panel(d,box,alpha,pm):
    x0,y0,x1,y1=[v*SS for v in box]; r=30*SS
    pm.rounded_rectangle((x0,y0,x1,y1),r,fill=int(255*alpha))
    d.rounded_rectangle((x0,y0,x1,y1),r,outline=(255,255,255,int(48*alpha)),width=2*SS)
def tick(d,cx,cy,r,col,a,kind):
    cx*=SS;cy*=SS;r*=SS
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col+(int(255*a),))
    k=r*0.45; w=int(4*SS)
    if kind=='x': d.line((cx-k,cy-k,cx+k,cy+k),fill=(20,20,20,int(255*a)),width=w); d.line((cx-k,cy+k,cx+k,cy-k),fill=(20,20,20,int(255*a)),width=w)
    else: d.line((cx-k*1.1,cy,cx-k*0.2,cy+k*0.8,cx+k*1.2,cy-k*0.9),fill=(20,20,20,int(255*a)),width=w,joint='curve')
def life(t,a,b,fi=0.35,fo=0.25): return eo((t-a)/fi)*(1-eo((t-(b-fo))/fo)) if a<=t<b else 0.0
def mg_draw(t):
    """returns (fg RGBA np, panel-mask np, y0) for the top band or None"""
    BH=520; fg=Image.new('RGBA',(OW*SS,BH*SS),(0,0,0,0)); pmI=Image.new('L',(OW*SS,BH*SS),0)
    d=ImageDraw.Draw(fg); pm=ImageDraw.Draw(pmI); used=False
    # E1 brand tag above the card
    a=life(t,0.4,13.3)
    if a>0:
        used=True; dy=(1-a)*16
        txt='UMM LIFESTYLE  ·  MY OWN BRAND'; tw=sum(FG['cap'].getlength(c) for c in txt)/SS+0.16*26*(len(txt)-1)
        bx0=540-tw/2-34; bx1=540+tw/2+34; y0=188+dy
        panel(d,(bx0,y0,bx1,y0+62),a,pm)
        d.ellipse(((bx0+18)*SS,(y0+26)*SS,(bx0+28)*SS,(y0+36)*SS),fill=GOLD+(int(255*a),))
        spaced(d,(540*SS+8*SS,(y0+15)*SS),txt,FG['cap'],(255,255,255,int(255*a)),0.16,'m')
    # E2 journey tracker above the card
    a=life(t,22.45,30.85)
    if a>0:
        used=True; steps=[('China',22.74),('Supplier',23.42),('Factory',24.34),('Making',25.42),('Branding',26.84),('Amazon',29.80)]
        x0,x1,y=120,960,206; n=len(steps); xs=[x0+(x1-x0)*i/(n-1) for i in range(n)]
        d.line((x0*SS,y*SS,x1*SS,y*SS),fill=(255,255,255,int(70*a)),width=3*SS)
        for i,(lab,ts) in enumerate(steps):
            on=eo((t-ts)/0.3)
            if i>0:
                pt=steps[i-1][1]; prog=eo((t-pt)/max(ts-pt,0.2))*1.0 if t>pt else 0
                prog=min(prog, 1.0); xa=xs[i-1]; xb=xa+(xs[i]-xa)*min(1,max(0,(t-pt)/max(ts-pt,0.2)))
                if t>pt: d.line((xa*SS,y*SS,xb*SS,y*SS),fill=GOLD+(int(255*a),),width=4*SS)
            r=9+5*on
            d.ellipse(((xs[i]-r)*SS,(y-r)*SS,(xs[i]+r)*SS,(y+r)*SS),fill=(GOLD if on>0.5 else (60,60,60))+(int(255*a),),outline=(255,255,255,int(200*a)),width=2*SS)
            col=(255,255,255,int((110+145*on)*a))
            spaced(d,(xs[i]*SS,(y+20)*SS),lab,FG['lab'],col,0.02,'m')
    # E3 the problem
    a=life(t,51.45,61.0)
    if a>0:
        used=True; rows=[('No access',51.78),('No ideas',56.58),("Don't know how to start",59.68)]
        y0=200+(1-a)*16; panel(d,(230,y0,850,y0+196),a,pm)
        spaced(d,(262*SS,(y0+18)*SS),'THE PROBLEM',FG['cap'],GOLD+(int(255*a),),0.18)
        for i,(txt,ts) in enumerate(rows):
            r=eo((t-ts)/0.3)*a
            if r<=0: continue
            yy=y0+64+i*44+(1-r)*10
            tick(d,280,yy+20,15,(255,110,90),r,'x')
            d.text((310*SS,(yy-2)*SS),txt,font=FG['row'],fill=(255,255,255,int(255*r)))
    # E4 90-day counter
    a=life(t,64.45,66.45,0.25,0.2)
    if a>0:
        used=True; y0=196+(1-a)*14; panel(d,(250,y0,830,y0+176),a,pm)
        v=int(round(90*eo((t-64.56)/0.6))) if t>64.56 else 0
        d.text((282*SS,(y0+12)*SS),f'{v}',font=FG['big'],fill=GOLD+(int(255*a),))
        d.text((440*SS,(y0+40)*SS),'DAYS',font=FG['rowb'],fill=(255,255,255,int(255*a)))
        d.text((440*SS,(y0+92)*SS),'Mentorship program',font=FG['row'],fill=(255,255,255,int(200*a)))
    # E5 two ways to work together
    a=life(t,67.55,75.4)
    if a>0:
        used=True; y0=200+(1-a)*16; panel(d,(170,y0,910,y0+186),a,pm)
        spaced(d,(202*SS,(y0+18)*SS),'2 WAYS TO WORK WITH ME',FG['cap'],GOLD+(int(255*a),),0.18)
        for i,(num,txt,ts) in enumerate([('01','One-off consultation',67.76),('02','Guided mentorship · 90 days',71.54)]):
            r=eo((t-ts)/0.3)*a
            if r<=0: continue
            yy=y0+66+i*52+(1-r)*10
            d.text((202*SS,yy*SS),num,font=FG['rowb'],fill=GOLD+(int(255*r),))
            d.text((268*SS,(yy+2)*SS),txt,font=FG['row'],fill=(255,255,255,int(255*r)))
    # E6 what you get (rolling checklist, last 2 visible)
    a=life(t,79.3,99.0)
    if a>0:
        used=True; items=[('Fortnightly / weekly consults',79.54),('Road map',82.36),('Supplier connect',83.68),('Marketing',86.04),('Budgeting & pricing',87.34),('Doorstep delivery',90.76),('Product launch',93.98),('Your own brand',96.06)]
        y0=200+(1-a)*16; panel(d,(196,y0,884,y0+176),a,pm)
        got=[it for it in items if t>=it[1]]; n=len(got)
        spaced(d,(228*SS,(y0+18)*SS),'WHAT YOU GET',FG['cap'],GOLD+(int(255*a),),0.18)
        d.text((852*SS,(y0+18)*SS),f'{n}/8',font=FG['cap'],fill=(255,255,255,int(200*a)),anchor='ra')
        if n:
            sc=eo((t-got[-1][1])/0.35); show=got[-3:][::-1]
            for r,(txt,ts) in enumerate(show):
                if n==1: yy=y0+64+(1-sc)*24; al=sc
                else:
                    yy=[y0+112,y0+64,y0+16][r]+(1-sc)*48; al=[sc,1,1-sc][r]
                al*=a
                if al<=0.01: continue
                tick(d,246,yy+20,15,GOLD,al,'v')
                d.text((276*SS,(yy-2)*SS),txt,font=FG['row'],fill=(255,255,255,int(255*al)))
    # E7 3-month journey bar
    a=life(t,103.4,106.9)
    if a>0:
        used=True; y0=206+(1-a)*14; panel(d,(230,y0,850,y0+136),a,pm)
        spaced(d,(262*SS,(y0+18)*SS),'3 MONTHS · TOGETHER',FG['cap'],GOLD+(int(255*a),),0.18)
        bx0,bx1,by=262,818,y0+86
        d.rounded_rectangle((bx0*SS,(by-7)*SS,bx1*SS,(by+7)*SS),7*SS,fill=(255,255,255,int(50*a)))
        p=eo((t-103.68)/(106.28-103.68))
        if p>0: d.rounded_rectangle((bx0*SS,(by-7)*SS,(bx0+(bx1-bx0)*p)*SS,(by+7)*SS),7*SS,fill=GOLD+(int(255*a),))
        for i,lab in enumerate(['M1','M2','M3']):
            xm=bx0+(bx1-bx0)*(i+1)/3; on=p>=(i+1)/3-0.01
            spaced(d,((xm-(34 if i==2 else 14))*SS,(by+14)*SS),lab,FG['lab'],(255,255,255,int((255 if on else 120)*a)),0.02)
    # E8 CTA button
    a=life(t,119.3,121.15,0.3,0.2)
    if a>0:
        used=True; y0=214+(1-a)*14; pulse=1+0.04*math.sin(max(0,t-120.34)*14)*math.exp(-max(0,t-120.34)*3) if t>120.34 else 1
        w=640*pulse; h=96*pulse; x0=540-w/2; yy=y0+(96-h)/2
        d.rounded_rectangle((x0*SS,yy*SS,(x0+w)*SS,(yy+h)*SS),48*SS,fill=GOLD+(int(255*a),))
        tw=spaced(d,(520*SS,(yy+h/2-27)*SS),'Apply for 90 days',FG['btn'],(20,20,20,int(255*a)),0.0,'m')/SS
        ax=520+tw/2+22; ay=yy+h/2; c=(20,20,20,int(255*a))
        d.line((ax*SS,ay*SS,(ax+30)*SS,ay*SS),fill=c,width=5*SS); d.line(((ax+18)*SS,(ay-12)*SS,(ax+31)*SS,ay*SS,(ax+18)*SS,(ay+12)*SS),fill=c,width=5*SS,joint='curve')
    # E9 sign-off
    a=life(t,129.6,131.45,0.35,0.01)
    if a>0:
        used=True; y0=214+(1-a)*14; txt='90-DAY MENTORSHIP PROGRAM'
        tw=sum(FG['cap'].getlength(c) for c in txt)/SS+0.16*26*(len(txt)-1)
        panel(d,(540-tw/2-36,y0,540+tw/2+36,y0+62),a,pm)
        spaced(d,(540*SS,(y0+15)*SS),txt,FG['cap'],(255,255,255,int(255*a)),0.16,'m')
    # website: drops in from above the frame, settles with a small overshoot, lifts back out
    for a0,b0 in WEB:
        if a0<=t<b0:
            used=True; d_in=(t-a0)/0.55; d_out=(t-(b0-0.35))/0.35
            def oback(x): x=min(max(x,0),1); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
            ty=(172 if t<31 else 214); y0=-110+(ty+110)*oback(d_in)
            if d_out>0: y0=ty-(ty+110)*eo(d_out)
            al=min(1,max(0,(t-a0)/0.2)); al*=1-max(0,min(1,d_out))
            f1=FG['web']; t1='Visit '; t2='mithoonmahajan.com'
            w1=f1.getlength(t1)/SS; w2=f1.getlength(t2)/SS; W_=56+w1+w2+40; x0=540-W_/2
            panel(d,(x0,y0,x0+W_,y0+70),al,pm)
            gx,gy=x0+34,y0+35
            d.ellipse(((gx-15)*SS,(gy-15)*SS,(gx+15)*SS,(gy+15)*SS),outline=GOLD+(int(255*al),),width=3*SS)
            d.ellipse(((gx-7)*SS,(gy-15)*SS,(gx+7)*SS,(gy+15)*SS),outline=GOLD+(int(255*al),),width=2*SS)
            d.line(((gx-15)*SS,gy*SS,(gx+15)*SS,gy*SS),fill=GOLD+(int(255*al),),width=2*SS)
            d.text(((x0+60)*SS,(y0+14)*SS),t1,font=f1,fill=(255,255,255,int(255*al)))
            d.text(((x0+60+w1)*SS,(y0+14)*SS),t2,font=f1,fill=(140,178,255,int(255*al)))
    if not used: return None
    fgs=fg.resize((OW,BH),Image.LANCZOS); pms=pmI.resize((OW,BH),Image.LANCZOS)
    return np.asarray(fgs,np.float32)/255, np.asarray(pms,np.float32)[...,None]/255, 0
def apply_mg(out,t):
    r=mg_draw(t)
    if r is None: return out
    fg,pm,y0=r; H=fg.shape[0]
    reg=out[y0:y0+H].astype(np.float32)
    if pm.max()>0:
        bl=cv2.GaussianBlur(reg,(0,0),16)*0.5
        reg=reg*(1-pm)+bl*pm
    al=fg[...,3:4]; reg=reg*(1-al)+fg[...,:3]*255*al
    out[y0:y0+H]=reg.astype(np.uint8); return out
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
    out=apply_mg(out,t)
    for (y0,y1,x0,x1,a,sh),fd in captions_at(t):
        reg=out[y0:y1,x0:x1].astype(np.float32)
        reg=reg*(1-sh*fd); reg=reg*(1-a*fd)+255*a*fd; out[y0:y1,x0:x1]=reg.astype(np.uint8)
    hz=hero_at(t)
    if hz is not None:
        hc,ha=hz; ys,xs=np.nonzero(ha>0.003)
        if len(ys):
            y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            reg=out[y0:y1,x0:x1].astype(np.float32); aa=ha[y0:y1,x0:x1,None]
            out[y0:y1,x0:x1]=(reg*(1-aa)+hc[y0:y1,x0:x1]*aa).astype(np.uint8)
    enc.stdin.write(np.ascontiguousarray(out).tobytes())
    if f%500==0: print('frame',f,flush=True)
enc.stdin.close(); enc.wait(); A.kill(); print('done',OUT)
