"""Original score (FluidR3 GM soundfont, MIT) + synthesised sound design + voice -> assets/audio/mix.wav"""
import json,os,subprocess,sys,numpy as np,soundfile as sf,mido
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
h=os.path.dirname(os.path.abspath(__file__));out=h+'/../assets/audio/';SR=48000;R=np.random.default_rng(7)
T=json.load(open(h+'/timing.json'));L={l['id']:l for l in T['lines']};D=T['duration'];N=int(D*SR)
s=lambda i:L[i]['start'];e=lambda i:L[i]['end']
import re
w=lambda i,x:next(t for k,(a,t) in enumerate(L[i]['words']) if (k==x if isinstance(x,int) else re.sub('[^a-z]','',a.lower())==x))
# ---------------- score ----------------
mid=mido.MidiFile(ticks_per_beat=480);ev=[]
PNO,STR,CEL,CLO,PAD=0,1,2,3,4
for c,p in((PNO,0),(STR,48),(CEL,8),(CLO,42),(PAD,89)):ev.append((0,mido.Message('program_change',channel=c,program=p)));ev.append((0,mido.Message('control_change',channel=c,control=91,value=[70,80,100,80,90][c])))
def n(c,t,p,d,v):
    t+=R.normal(0,.006) if c==PNO else 0
    ev.append((max(0,t),mido.Message('note_on',channel=c,note=p,velocity=int(np.clip(v+R.normal(0,2.5),1,127)))));ev.append((max(0,t)+d,mido.Message('note_off',channel=c,note=p)))
C={'Bm':[47,54,59,62,66],'G':[43,50,59,62,67],'D':[38,50,57,62,66],'A':[45,52,57,61,64],'Em':[40,52,55,59,64],'F#':[42,49,54,58,61],'A/C#':[49,52,57,61,64],'Gm':[43,50,58,62,67],'Dadd':[38,45,57,62,64,66]}
def arp(t0,t1,ch,bar,v=52,pat=(0,2,3,4,3,2,3,1),c=PNO,oct=0):
    i=0;t=t0;st=bar/len(pat)
    while t<t1-.05:
        k=C[ch[int((t-t0)/bar+1e-6)%len(ch)]];n(c,t,k[pat[i%len(pat)]]+oct,st*2.6,v+(8 if i%len(pat)==0 else 0));i+=1;t+=st
def pads(t0,t1,ch,bar,v=46,c=STR,up=0):
    t=t0;i=0
    while t<t1-.05:
        k=C[ch[i%len(ch)]];d=min(bar,t1-t)
        for p in k[1:]:n(c,t,p+up,d*1.02,v)
        if c==STR:n(c,t,k[0],d*1.02,v-4)
        t+=bar;i+=1
def mel(t0,notes,u,v=66,c=PNO):
    t=t0
    for p,b in notes:
        if p:n(c,t,p,b*u*1.15,v)
        t+=b*u
# hook: sparse, uneasy
for t,p,v in((.05,59,50),(.05,47,46),(1.2,66,48),(2.45,62,46),(2.45,43,44),(3.9,69,50),(4.9,66,46)):n(PNO,t,p,3,v)
arp(s('s04'),s('s07')-.3,['Bm','G','Em','F#'],1.85,44,(0,2,3,4,3,2));pads(s('s06'),s('s07')-.2,['Em','F#'],1.7,36)
arp(s('s07'),s('s10')-.1,['D','A/C#','Bm','G'],2.55,52);mel(s('s08'),[(78,1),(76,.5),(74,1.5),(69,1),(71,2)],.42,56)
# 6:06: time holds its breath
tz=w('s11','stops')
for i,p in enumerate((86,81,78,74)):n(CEL,s('s10')+.7+i*.16,p,2,48)
for k in range(9):
    b=tz+.1+k*2.05
    if b<s('s19')-.5:
        q=C[['D','G','Bm','G'][k%4]]
        for j,o in enumerate((4,2,3)):n(CEL,b+j*.34,q[o]+12,2.4,42-j*4)
        for p in q[1:4]:n(PAD,b,p+12,2.2,40)
mel(s('s15')+.1,[(78,1),(81,2)],.4,50);mel(s('s18')+.2,[(74,.7),(78,.7),(81,.7),(86,2)],.42,48,CEL)
mel(s('s19'),[(66,1),(64,1),(62,2.5)],.45,50);n(PNO,s('s19'),43,3,44);n(PNO,s('s19')+1.2,45,2,40)
# falling in love
a=s('s20')-.1;arp(a,s('s24')-.5,['D','A/C#','Bm','G'],2.6,58);pads(a,s('s24')-.3,['D','A/C#','Bm','G'],2.6,44)
mel(a+.05,[(78,1.5),(76,.5),(74,1),(73,1),(74,1.5),(69,.5),(71,2),(78,1.5),(76,.5),(81,1),(79,1),(78,3)],.65,66)
# Mr. Bell
a=s('s24')-.15;pads(a,s('s31')-.2,['Bm','G','Em','F#'],3.6,34);arp(a,s('s27')-.1,['Bm','G','Em','F#'],3.6,42,(0,2,4,3,2,3))
mel(s('s27')+.2,[(62,2),(61,1),(59,3),(None,1),(66,1.5),(64,1.5),(62,2),(61,3),(59,2)],.72,58,CLO)
# the tag
a=s('s31');arp(a,s('s33')-.2,['Bm','Em'],2.5,44,(0,3,2,4,3,2));
for i,(p,t) in enumerate(((66,.1),(64,.7),(62,1.4),(57,2.1),(59,2.9))):n(PNO,s('s33')+t,p+0,3,48)
pads(s('s33'),s('s34')+.1,['G','D'],2.2,34)
a=s('s34');pads(a,s('s36'),['Em','G','Bm','F#'],1.68,48);arp(a,s('s36')-.2,['Em','G','Bm','F#'],1.68,52,(0,2,3,4,3,2));mel(s('s35'),[(74,1),(73,1),(71,1),(69,1),(66,2),(70,2)],.62,56,CLO)
# walking him to the line: build, then nothing
a=s('s36');x=s('s38')-.05;b=(x-a)/4
pads(a,x,['G','A','Bm','A'],b,50);arp(a,x,['G','A','Bm','A'],b,56,(0,2,3,4,3,4,3,2));mel(a,[(71,2),(73,2),(74,2),(76,2),(78,3)],b/3.2,54,STR)
n(STR,s('s38')-.05,74,1.0,30)
# "You're late." -> release
a=e('s39')-.02;u=(s('s41')-.3-a)/4*1.0
pads(a,s('s41')-.1,['D','A/C#','G','D'],(s('s41')-.1-a)/4,68);pads(a,s('s41')-.1,['D','A/C#','G','D'],(s('s41')-.1-a)/4,46,STR,12);arp(a,s('s41')-.2,['D','A/C#','G','D'],(s('s41')-.1-a)/4,74,(0,2,4,3));mel(a+.02,[(81,1.5),(78,.5),(76,1),(74,1),(79,1),(78,2)],.62,84)
# morning after
a=s('s41')+.2;arp(a,s('s43')-.2,['Bm','G','Em','F#'],2.5,42,(0,3,None or 2,4,3,2))
for i,p in enumerate((78,74,71,66)):n(CEL,s('s42')+.4+i*.5,p,2,40)
a=s('s43');arp(a,s('s44')-.3,['G','A','Bm','A/C#'],1.05,58,(0,2,3,4));pads(a+.9,s('s44')-.1,['A','Bm','D'],1.05,46);mel(a+1.4,[(74,1),(76,1),(78,1),(81,3)],.38,64)
# goodbye
a=s('s44')-.05;b=(s('s47')-.35-a)/6;pads(a,s('s47')-.35,['G','D','Em','Bm','G','A'],b,44);arp(a,s('s47')-.4,['G','D','Em','Bm','G','A'],b,50,(0,2,3,4,3,2));mel(s('s45')+.1,[(74,1.5),(73,.5),(74,1),(69,2),(None,.6),(71,1),(73,1),(74,1),(76,3)],.62,60,CLO)
# you've never seen her before
a=s('s47')-.1
for t,p,v in((0,62,48),(0,50,44),(.9,69,46),(1.8,66,46),(1.8,47,42),(2.9,74,48),(3.75,64,46),(3.75,43,42),(4.7,71,46),(5.6,78,50),(6.6,76,46),(6.6,45,42),(7.4,69,40)):n(PNO,a+t,p,3.2,v)
t=s('s51')+.02
for p in(62,66):n(PNO,t,p,2,46)
t=s('s52')-.02
for i,p in enumerate((38,50,57,62,66,69,74,78)):n(PNO,t+i*.045,p,4,62)
for p in(50,57,62,66,69):n(STR,t,p,3.4,50)
for i,p in enumerate((86,90,93)):n(CEL,t+.35+i*.17,p,3,46)
tr=mido.MidiTrack();mid.tracks.append(tr);last=0
for t,m in sorted(ev,key=lambda q:(q[0],q[1].type!='note_off')):
    k=int(t*960);tr.append(m.copy(time=k-last));last=k
mid.save('/tmp/score.mid')
subprocess.run(['fluidsynth','-ni','-g','0.7','-r',str(SR),'-F','/tmp/score.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','/tmp/score.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
mus,_=sf.read('/tmp/score.wav');mus=mus[:N];mus=np.pad(mus,((0,N-len(mus)),(0,0)))
# hard rest before "You're late."
g=np.ones(N);i0,i1,i2=[int(q*SR) for q in(s('s39')-.45,s('s39')-.1,e('s39')-.06)];g[i0:i1]=np.linspace(1,.05,i1-i0);g[i1:i2]=.05;mus*=g[:,None]
# ---------------- sound design ----------------
fx=np.zeros((N+SR*4,2))
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def put(t,x,g=1,pan=0):
    i=int(max(0,t)*SR);x=x[:len(fx)-i];fx[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;fx[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
tt=lambda d:np.arange(int(d*SR))/SR
def plink(f=1100,d=.22):x=tt(d);return np.sin(2*np.pi*np.cumsum(f*(1+.9*(1-np.exp(-x*28))))/SR)*np.exp(-x*22)
def chime(f,d=1.8):x=tt(d);return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(2.5+2*k))*a for k,(r,a) in enumerate(((1,1),(2.76,.4),(5.4,.18))))*np.minimum(1,x*400)
def splash(d=.55):x=tt(d);y=bp(R.normal(size=len(x)),500,5200)*np.exp(-x*9)*np.minimum(1,x*300);y+=lp(R.normal(size=len(x)),350)*np.exp(-x*22)*3;
def splash(d=.6):
    x=tt(d);y=bp(R.normal(size=len(x)),500,5200)*np.exp(-x*9)*np.minimum(1,x*300)+lp(R.normal(size=len(x)),300)*np.exp(-x*22)*3
    for _ in range(12):q=plink(R.uniform(500,1600),.12)*.25;i=int(R.uniform(.05,.4)*SR);y[i:i+len(q)]+=q[:len(y)-i]
    return y
def whoosh(d=.6,lo=400,hi=2600):
    x=tt(d);nz=R.normal(size=len(x));u=np.sin(np.pi*x/d)**2;return (bp(nz,lo,hi)*u+bp(nz,hi,hi*2)*u**3*.5)
def step(d=.12,f=110):x=tt(d);return np.sin(2*np.pi*f*x)*np.exp(-x*45)+bp(R.normal(size=len(x)),300,2200)*np.exp(-x*60)*.6
def clack():x=tt(.09);a=bp(R.normal(size=len(x)),1200,6000)*np.exp(-x*90);b=np.zeros(int(.13*SR));b[:len(a)]+=a;i=int(.04*SR);b[i:i+len(a)]+=a[:len(b)-i]*1.3;return b+np.sin(2*np.pi*240*tt(.13))*np.exp(-tt(.13)*50)*.5
def paper(d=.45):x=tt(d);m=np.interp(x,np.linspace(0,d,16),R.uniform(0,1,16)**2);return hp(R.normal(size=len(x)),2500)*m*np.sin(np.pi*x/d)
def bird(b=3200):
    y=np.zeros(int(.7*SR));
    for k in range(R.integers(2,5)):
        x=tt(.09);f=b*(1+.25*np.sin(2*np.pi*(9+R.uniform(0,5))*x+R.uniform(0,6)));q=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/.09)**2;i=int(k*.13*SR);y[i:i+len(q)]+=q
    return y
# rain bed: loud outside in the rain, muffled indoors, gone when time stops
nz=R.normal(size=(N,2));bed=bp(nz[:,0],350,7000,1);bed2=bp(nz[:,1],350,7000,1);low=lp(R.normal(size=N),500)*.8
tick=np.zeros(N);idx=R.integers(0,N-400,int(D*85));k=np.exp(-np.arange(300)/45)*np.sin(np.arange(300)*.5)
for i in idx:tick[i:i+300]+=k*R.uniform(.2,1)
rain=np.stack([bed*.55+low+tick*.55,(bed2*.55+low)*.62+tick*.28],1)
FZ=[(w('s11','stops'),s('s19')),(s('s20')-.7,w('s23','never')),(s('s28'),e('s30')+.1),(s('s35')-.4,e('s35')+.3),(s('s36')-.2,w('s40','rain'))]
IN=[(s('s06')-.1,s('s07')-.15,.12),(s('s19')-.1,s('s20')-.1,0),(s('s41')-.15,s('s43')-.15,.0),(s('s44')-.15,s('s46')-.18,.22),(s('s46')-.18,s('s47')-.3,.10),(s('s47')-.3,D+1,.16)]
DRY=[(s('s02')-.06,s('s03')-.06,.5),(w('s09','but')-.05,s('s10')-.2,1.25),(s('s09')-.1,w('s09','but')-.05,1.25),(s('s24')-.1,s('s28')-.1,.5),(s('s31')-.1,s('s34')-.1,.5)]
lev=np.ones(N)*.8
def seg(a,b,v):lev[int(max(0,a)*SR):int(min(D,b)*SR)]=v
for a,b,v in DRY+IN:seg(a,b,v)
for a,b in FZ:seg(a,b,0)
kern=np.hanning(int(.09*SR));kern/=kern.sum();lev=fftconvolve(lev,kern,'same')
fx[:N]+=rain*lev[:,None]*.055
for a,_ in FZ[:1]+FZ[1:2]+FZ[4:]:   # the stop: an in-suck and glass
    x=tt(.5);put(a-.42,hp(R.normal(size=len(x)),1500)*(x/.5)**3,.16);[put(a+.02+i*.05,chime(f,2.2),.035,(-1)**i*.5) for i,f in enumerate((1568,2093,2637,3136))]
x=tt(.9);put(w('s40','rain')-.15,lp(R.normal(size=len(x)),1800)*np.sin(np.pi*x/.9)**.5*np.exp(-x*2),.30)
for a,b,m in((s('s31')-.1,s('s34')-.2,.02),(s('s46')-.1,s('s47')-.3,.016),(s('s19')-.1,s('s20')-.1,.016)):   # crickets
    x=tt(b-a);put(a,np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*22*x)>0)*(np.sin(2*np.pi*1.4*x)>.1)*np.minimum(1,np.minimum(x,(b-a)-x)*4),m,.4)
for a,b in((s('s41')-.1,s('s42')-.2),(s('s47')-.3,s('s50')-.3),(s('s52')+.7,D-.7)):
    t=a+.05
    while t<b:put(t,bird(R.uniform(2600,4200)),.045,R.uniform(.1,.8));t+=R.uniform(.5,1.1)
a=s('s07')-.15
for k in range(4):
    t=a+.88*.95-.25+k*.95
    if t<s('s08')-.1:put(t,splash(),.34,-.3)
put(w('s08','one')-.05+.38,splash(),.42,-.1);put(s('s05')+.12,step(),.4,.3);put(s('s05')+.42,step(),.5,.25)
for k in range(5):put(w('s06','everyone')-.05+k*.17,whoosh(.3,1200,5000),.05,R.uniform(-.5,.5))
put(w('s06',7),whoosh(.7,500,2500),.12)
put(w('s10',4)-.03,clack(),.55);put(w('s23','never'),clack(),.3)
put(s('s12')+.3,chime(2349,1.6),.05,.3);put(w('s18','flicked')-.02+.12,plink(1500),.3,-.3);put(w('s18','flicked')+.15,chime(2093,1.5),.05);put(w('s18','landed')-.15+.27,plink(950,.3),.42,.3)
for i,f in enumerate((1175,1319,1480,1760,2349)):put(s('s21')+.15+i*.17,chime(f,1.5),.045,-.3+i*.12)
put(s('s22')+.42,whoosh(.65),.22);put(s('s22')+1.1,step(.1,160),.25,-.3)
for k in range(4):put(s('s24')-.05+k*.6,step(.12,85),.28,.4)
put(s('s25')+2.9,whoosh(.4,300,1500),.12,.2);put(s('s25')+3.15,step(.15,140),.4,.1)
put(s('s32')-.1,paper(),.10);put(s('s33')-.15,paper(.3),.08)
for k in range(5):put(s('s35')+.1+k*.42,step(.12,90),.2)
put(w('s35','and'),whoosh(1.1,200,1200),.16)
for k in range(5):put(s('s36')+k*.52,step(.12,90),.24,.3-.1*k)
put(w('s40','over')-.1,step(.16,75),.6);put(s('s42')-.1,paper(.5),.10);put(w('s42','in')-.1,paper(.35),.08)
put(w('s43','the')+.62,whoosh(1.7,500,2200),.15);put(w('s43',14),paper(.3),.10,-.3)
t=s('s46')
while t<e('s46')-.2:x=tt(R.uniform(.09,.2));put(t,bp(R.normal(size=len(x)),1800,5200)*np.sin(np.pi*x/x[-1]),.05,.1);t+=R.uniform(.16,.34)
put(s('s47')-.3,paper(.4),.10);put(s('s50')-.35,paper(.35),.09);put(s('s52')-.25,paper(.35),.09)
fx=fx[:N]
# ---------------- mix ----------------
vo,sr=sf.read(h+'/../assets/vo/vo.wav');vo=resample_poly(vo,2,1)[:N];vo=np.pad(vo,(0,N-len(vo)));vo=hp(vo,75)
env=np.sqrt(np.maximum(fftconvolve(vo**2,np.hanning(4800)/2400,'same'),1e-10));gr=np.minimum(1,(.14/np.maximum(env,1e-4))**.35);vo=vo*np.minimum(gr,1)*1.0
ir=R.normal(size=(int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR*11)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(vo,ir[:,c])[:N] for c in(0,1)],1)
sp=(env>.012).astype(float);duck=1-.42*fftconvolve(sp,np.hanning(int(.35*SR))/np.hanning(int(.35*SR)).sum(),'same').clip(0,1)
rms=lambda x:np.sqrt(np.mean(x**2));mus*=.05/rms(mus)
mix=vo[:,None]*1.0+wet*.045+mus*duck[:,None]*1.0+fx*(duck[:,None]*.5+.5)
f=int(.6*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
sf.write('/tmp/pre.wav',mix*.7,SR)
r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex('{'):])
gain=-14-float(j['input_i']);os.makedirs(out,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/pre.wav','-af',f'volume={gain}dB,alimiter=limit=0.82:attack=3:release=60:level=false','-ar',str(SR),out+'mix.wav'],check=True)
v=lambda q:round(20*np.log10(q),1);print('gain',gain,'VO',v(rms(vo[np.abs(env)>.012])),'music',v(rms(mus*duck[:,None])),'rain/fx',v(rms(fx)))
