import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
import band,audio
# Original ballad in D, 75 bpm. The boy's tune is piano and vibraphone, the girl's answer is music box; they land on the same note at the end.
# Writes mix.wav (music + effects) and mix-sfx.wav (effects only, no word sounds: for adding a licensed song in the app).
q=.8;u=.4;TC,TB,TF,MG=17.6,20.8,22.4,25.45
PN,VB,MB,ST,CHO,HN,BS,TI,HP,DR,VC,LO=0,1,2,3,4,5,6,7,8,9,10,11
for c,p,r in((PN,0,85),(VB,11,95),(MB,10,105),(ST,48,95),(CHO,52,110),(HN,60,90),(BS,43,50),(TI,47,85),(HP,46,95),(DR,0,70),(VC,42,95),(LO,58,80)):prog(c,p,r)
def pad(c,t,d,x,v,c0=60):
    for p in voic(x,c0):n(c,t,p,d*.98,v)
def arp(c,t,d,x,v,c0=57):
    p=voic(x,c0);s=p+[p[0]+12]+p[::-1][:-1];k=0
    while k*u<d-.05:n(c,t+k*u,s[k%len(s)],u*1.7,v+(7 if k==0 else -3));k+=1
# world 1: dusk
for i,x in enumerate(['D','Bm','G']):
    t=i*4*u*1.0*1.0 if 0 else i*1.6;d=1.6;arp(PN,t,d,x,58);n(BS,t,bass(x,38),d*.95,52);pad(ST,t,d,x,40+i*4)
arp(PN,4.8,.8,'A',62);pad(ST,4.8,1.0,'As4',56);n(BS,4.8,45,.8,56)
mel(VB,0,5.6,'f#5:2 a5:1 d6:3 c#6:1 b5:1 a5:3 f#5:1 g5:2',u,76,loop=False);mel(PN,0,5.6,'f#5:2 a5:1 d6:3 c#6:1 b5:1 a5:3 f#5:1 g5:2',u,60,loop=False)
# launch
for i in range(12):
    for p in(57+i,64+i,69+i):n(ST,5.6+i*.1,p,.12,56+i*5)
n(TI,5.6,45,1.1,70);pad(CHO,5.9,.95,'A',78,66)
# world 2: snow
n(DR,6.8,49,2,60)
for t,x,d in((6.8,'Bm',1.6),(8.4,'G',1.2),(9.6,'D',1.6),(11.2,'Em',1.2),(12.4,'As4',1.2)):
    arp(HP,t,d,x,52,62);pad(ST,t,d,x,46 if t<11 else 56);pad(CHO,t,d,x,34 if t<9.5 else 48,64);n(BS,t,bass(x,38),d*.95,50)
mel(MB,7.2,13.5,'d6:1 c#6:1 b5:2 d6:1 g5:3 a5:2 d6:1 f#6:3 e6:1 g6:2',u,82,loop=False)
mel(VC,10.4,13.6,'d4:2 b3:2 e4:2 d4:2',u,70,loop=False)
# space: almost nothing, then dread
n(PN,13.9,38,3,52);n(PN,14.4,78,1.4,60);n(PN,15.2,81,1.4,62);n(PN,16.0,86,1.5,66);n(MB,16.0,90,1.5,70)
pad(ST,14.4,1.6,'Bm',34,66);pad(ST,16.0,1.6,'Gm6',50,64)
for i in range(16):n(TI,16.0+i*.1,38,.1,34+i*5)
for i in range(8):
    for p in(50,57,62,65):n(ST,16.8+i*.1,p+(i//2),.11,50+i*7)
# contact
for p in(26,38,45,50,51):n(LO,TC,p,1.5,118);n(HN,TC,p+12,1.5,112)
n(DR,TC,49,3,122);n(DR,TC,57,3,112);n(DR,TC,36,.6,126);n(TI,TC,38,2,124);pad(CHO,TC,1.5,'Dm',104,66)
for i in range(4):
    t=TC+.8*i
    for p in(38,50,(56,55,57,58)[i]):n(LO,t+.02,p,.5,96+i*6)
    n(DR,t,36,.4,108);n(DR,t+.4,41,.4,84+i*8);n(DR,t+.6,43,.3,88+i*8);n(TI,t,38+(i==3)*7,.6,104)
    for k in range(8):n(ST,t+k*.1,(62,65,69,74,70,65,62,70)[k]+i,.11,72+i*10)
pad(CHO,19.2,1.55,'Bb',96,66);pad(HN,19.2,1.55,'Bb',86,54)
for i in range(8):n(DR,20.0+i*.1,38,.08,54+i*9)
# blast: the tune, everyone
for t,x,d in((20.8,'D',.8),(21.6,'G',.4),(22.0,'A',.4)):
    pad(ST,t,d,x,116);pad(ST,t,d,x,108,74);pad(CHO,t,d,x,120,66);pad(CHO,t,d,x,108,74);pad(HN,t,d,x,112,57);n(LO,t,bass(x,26),d,118);n(BS,t,bass(x,38),d,112);n(TI,t,bass(x,38),d,120);n(DR,t,36,.4,122)
n(DR,TB,49,2.5,126);n(DR,TB,57,2.5,120);mel(ST,TB,22.4,'f#5:1 a5:.5 d6:1.5 c#6:.5 b5:.5',u,118,loop=False,tr=12);mel(HN,TB,22.4,'f#4:1 a4:.5 d5:1.5 c#5:.5 b4:.5',u,112,loop=False)
# ring: two small lights
t=TF+.15;n(PN,t,38,3,58);n(PN,t,50,3,50);pad(ST,t,1.45,'D',44,66);pad(ST,24.0,.8,'G',42,66);pad(ST,24.8,.65,'A',46,66);pad(ST,MG,1.6,'D',52,66);pad(CHO,MG,1.6,'D',50,66)
mel(VB,22.8,25.4,'f#5:2 a5:1 d6:1 b5:1 c#6:1.6',u,80,leg=1.2,loop=False);mel(MB,23.0,25.4,'d7:1.5 b6:1 a6:1 g6:1 e6:1.5',u,78,leg=1.2,loop=False)
for c,p,v in((VB,74,96),(MB,86,96),(PN,62,70),(PN,38,62),(HP,74,70)):n(c,MG,p,1.7,v)
mus=render_score();x=np.arange(N)/SR
R=audio.R;fx=audio.fx
wfx=np.zeros_like(fx)
def putw(t,y,g=1,pan=0):
    i=int(max(0,t)*SR);wfx[i:i+len(y),0]+=y*g*np.sqrt((1-pan)/2)*1.2;wfx[i:i+len(y),1]+=y*g*np.sqrt((1+pan)/2)*1.2
def sweep(d,f0,f1,p=2):w=tt(d);f=f0*(f1/f0)**((w/d)**p);return bp(noise(d),80,7000)*0+np.sin(2*np.pi*np.cumsum(f)/SR)*(w/d)**1.5
def sub(d,f0,f1,k=2.2):w=tt(d);return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-w*k))/SR)*np.exp(-w*(3/d))
def rush(d,peak=.8,lo=150,hi=4500):w=tt(d);e=np.where(w<d*peak,(w/(d*peak))**2.4,np.clip((d-w)/(d*(1-peak)),0,1)**1.5);nz=noise(d);k=np.clip(w/(d*peak),0,1);return (bp(nz,lo,hi*.35)*(1-k*.6)+bp(nz,hi*.3,hi)*k*1.2)*e
def wind(d,lo=180,hi=900):w=tt(d);return fade(bp(noise(d),lo,hi)*(.6+.4*np.sin(2*np.pi*.35*w)),.4,.4)
def lap():return fade(bp(noise(.9),250,1600)*np.sin(np.pi*tt(.9)/.9)**2,.1,.3)
def clink(f=2600):return chime(f,.35)*.6
# harbour
for i in range(4):put(.12+i*.374,step(.14,150-10*(i%2)),.42,-.15)
for i in range(5):put(.1+i*1.15,lap(),.11,R.uniform(-.7,.7))
for i in range(3):put(.4+i*1.9,bird(2500+i*300)*.6,.05,.6-.5*i)
put(.3,clink(),.06,-.3);put(1.1,clink(2400),.05,-.3);put(1.95,step(.12,130),.25);put(2.3,step(.12,120),.25);put(3.45,clink(2200),.09,.2)
for a,g in((0,.12),(3.5,.1)):put(a,rumble(2.5,28,80)[:int(2.5*SR)],g*.5)
for t in(4.5,5.1):put(t,chime(1318,1.1),.13,.25)
# launch and dive
put(5.35,rush(1.65,.88),.62);put(5.45,sweep(1.4,60,330),.16);put(6.72,boom(1.2,52,2.6),.4);put(6.85,rush(1.5,.35,120,3000),.5);put(7.9,whoosh(.5,300,1800),.25)
put(6.9,wind(6.8,220,1100),.13)
for i in range(6):put(7.35+i*.383,fade(bp(noise(.2),700,4200)*np.exp(-tt(.2)*16),.01,.08),.2,.1*(-1)**i)
put(7.9,clink(3100),.05);put(9.4,whoosh(1.5,200,1200),.2);put(11.25,clink(2900),.09,.2)
for t in(12.25,12.85):put(t,chime(988,1.2),.13,-.25)
put(13.15,rush(1.2,.7,120,2600),.4);put(13.9,rumble(3.7,24,70)*np.linspace(.2,1,int(3.7*SR)),.2)
# contact, grind
put(16.4,sweep(1.2,40,150),.16);put(TC-.9,rush(.9,.98,100,3000),.35)
put(TC,boom(3,34,1.3),1.0);put(TC,sub(2.6,90,24),.8);put(TC+.02,clang(72,2.4),.5);put(TC,rumble(3.25,22,140),.55)
for i in range(26):
    t=TC+.15+3.0*(i/26)**.8;k=(i/26);put(t,shot(.25)*.6+thunk(R.uniform(60,120))[:int(.25*SR)] if 0 else fade(bp(noise(.35),90,2400)*np.exp(-tt(.35)*R.uniform(9,20)),.002,.1),.35+.4*k,R.uniform(-.8,.8))
for t in(18.3,19.1,19.7,20.2):put(t,creak(.7,42),.3,R.uniform(-.5,.5));put(t+.1,boom(.9,46,4),.4,R.uniform(-.4,.4))
put(19.8,rush(1.0,.98,100,5000),.55);put(19.9,sweep(.9,50,400),.2)
# blast, pulled back in, ring
put(TB,boom(3,30,1.1),1.25);put(TB,sub(2.4,110,22),.95);put(TB,fade(bp(noise(1.7),200,6000)*np.exp(-tt(1.7)*2.2),.002,.4),.75);put(TB+.03,clang(58,2),.4)
put(21.45,rush(.95,.985,150,6500),.75);put(21.5,sweep(.9,45,520),.22);put(TF,sub(2.2,70,26,3),.75);put(TF,chime(294,2.5),.2);put(TF+.02,fade(hp(noise(1.6),5000)*np.exp(-tt(1.6)*3),.01,.5),.16)
for i in range(26):put(TF+.15+i*.085+R.uniform(0,.05),chime(R.choice([1175,1480,1760,2349,2960]),.6),.022,R.uniform(-.9,.9))
put(MG,chime(1175,1.7),.2);put(MG,chime(587,1.7),.16);put(MG-.35,whoosh(.4,1500,5000),.05)
# words building from blocks
def ticks(t,d,m,g=.05):
    for i in range(m):putw(t+d*i/m+R.uniform(0,.02),plink(R.uniform(900,2100),.05),g*R.uniform(.5,1),R.uniform(-.5,.5))
for t,m in((.45,12),(2.35,14),(3.95,16),(8.35,12),(10.75,8),(11.15,14),(11.95,8),(14.75,8),(15.15,12),(16.0,10)):ticks(t,.38,m);putw(t+.36,thunk(170),.12)
for t in(2.15,3.65,5.75,9.65,13.1):ticks(t,.35,14,.03)
fx=fx[:N]*.62*np.interp(x,[0,6.5,6.7,TC-.05,TC,TF+.6,TF+1.5],[1,1,.8,.8,.42,.42,.8])[:,None];wfx=wfx[:N]*.62
hole=np.interp(x,[TF-.09,TF-.07,TF-.01,TF],[1,.02,.02,1])[:,None]
rms=lambda y:np.sqrt(np.mean(y**2));env=np.interp(x,[0,5.6,6.7,7.2,13.4,14,16.8,TC,TB-.02,TB,TF-.1,TF+.1,D],[3.3,3.3,1.9,3.1,3.0,4.6,2.0,1.15,1.15,1.35,1.35,3.0,3.4])[:,None]
mus=mus*(.062/rms(mus))*env
def out(m,name,I):
    m=m.copy()*hole;f=int(.5*SR);m[-f:]*=np.linspace(1,0,f)[:,None];p=f'/tmp/wl-{name}';sf.write(p,m*.5,SR)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):])
    g=I-float(j['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.79:attack=3:release=70:level=0,aresample={SR}','-ar',str(SR),f'{EP}/{name}'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{EP}/{name}','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(name,re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1],re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
out(mus+fx+wfx,'mix.wav',-14);out(fx,'mix-sfx.wav',-18)
sg=[0,2.4,5.6,6.8,9.6,13.6,16,17.6,20.8,22.4,25.4,27.2]
for a,b in zip(sg,sg[1:]):
    i,j=int(a*SR),int(b*SR);print(a,'music %.1f fx %.1f words %.1f'%tuple(20*np.log10(rms(v[i:j])+1e-6) for v in(mus,fx,wfx)))
