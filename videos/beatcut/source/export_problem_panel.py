# Export the "THE PROBLEM" panel (E3) alone, transparent, for use as a CapCut overlay.
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
FD=sys.argv[1]; OUT=sys.argv[2]; STILLS=sys.argv[3]
OW,OH,FPS=1080,1920,50; GOLD=(245,194,107); SS=2
FG={'cap':ImageFont.truetype(FD+'/Poppins-SemiBold.ttf',26*SS),'row':ImageFont.truetype(FD+'/Poppins-SemiBold.ttf',38*SS)}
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

A0,A1=51.45,61.0   # times in the reel
ROWS=[('No access',51.78),('No ideas',56.58),("Don't know how to start",59.68)]
def frame(t,show=None):
    fg=Image.new('RGBA',(OW*SS,OH*SS),(0,0,0,0)); pmI=Image.new('L',(OW*SS,OH*SS),0)
    d=ImageDraw.Draw(fg); pm=ImageDraw.Draw(pmI)
    a=life(t,A0,A1) if show is None else 1.0
    if a<=0: return np.zeros((OH,OW,4),np.uint8)
    y0=200+(1-a)*16
    if show in (None,'panel'): panel(d,(230,y0,850,y0+196),a,pm)
    if show in (None,'panel'): spaced(d,(262*SS,(y0+18)*SS),'THE PROBLEM',FG['cap'],GOLD+(int(255*a),),0.18)
    for i,(txt,ts) in enumerate(ROWS):
        if show not in (None,i): continue
        r=eo((t-ts)/0.3)*a if show is None else 1.0
        if r<=0: continue
        yy=y0+64+i*44+(1-r)*10
        tick(d,280,yy+20,15,(255,110,90),r,'x')
        d.text((310*SS,(yy-2)*SS),txt,font=FG['row'],fill=(255,255,255,int(255*r)))
    fg=np.asarray(fg.resize((OW,OH),Image.LANCZOS),np.float32)/255
    pmk=np.asarray(pmI.resize((OW,OH),Image.LANCZOS),np.float32)/255*0.55   # dark glass fill (the reel also blurs behind it)
    al=fg[...,3]+pmk*(1-fg[...,3]); rgb=fg[...,:3]*fg[...,3:4]/np.maximum(al[...,None],1e-4)
    return np.dstack([rgb*255,al*255]).clip(0,255).astype(np.uint8)
for name,sh in (('panel_with_heading','panel'),('row1_no_access',0),('row2_no_ideas',1),('row3_dont_know_how_to_start',2)):
    Image.fromarray(frame(A0+1,sh),'RGBA').save(f'{STILLS}/{name}.png')
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
    '-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-alpha_bits','16',OUT],stdin=subprocess.PIPE)
for f in range(round(A0*FPS),round(A1*FPS)):
    enc.stdin.write(frame(f/FPS).tobytes())
enc.stdin.close(); enc.wait(); print('done')
