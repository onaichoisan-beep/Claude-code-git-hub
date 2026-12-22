"""Shared audio: GM score writer (FluidR3 soundfont), synthesised sound effects, voice mix. Used by eps/*/score.py"""
import json,os,re,subprocess,sys,numpy as np,soundfile as sf,mido
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
EP=os.path.dirname(os.path.abspath(sys.argv[0]));SR=48000;R=np.random.default_rng(7);TAG=os.path.basename(EP)
T=json.load(open(EP+'/timing.json'));L={l['id']:l for l in T['lines']};D=T['duration'];N=int(D*SR)
s=lambda i:L[i]['start'];e=lambda i:L[i]['end']
w=lambda i,x:next(t for k,(a,t) in enumerate(L[i]['words']) if (k==x if isinstance(x,int) else re.sub('[^a-z0-9]','',a.lower())==x))
ev=[]
def prog(c,p,r=70):
    """channel, GM program, reverb"""
    ev.append((0,mido.Message('program_change',channel=c,program=p)));ev.append((0,mido.Message('control_change',channel=c,control=91,value=r)))
def n(c,t,p,d,v,hum=.005):
    t+=R.normal(0,hum)
    ev.append((max(0,t),mido.Message('note_on',channel=c,note=int(p),velocity=int(np.clip(v+R.normal(0,2.5),1,127)))));ev.append((max(0,t)+d,mido.Message('note_off',channel=c,note=int(p))))
def seq(c,t,notes,u,v=66,leg=1.0):
    for p,b in notes:
        if p:
            for q in (p if isinstance(p,(list,tuple)) else (p,)):n(c,t,q,b*u*leg,v)
        t+=b*u
    return t
def render_score():
    mid=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mid.tracks.append(tr);last=0
    for t,m in sorted(ev,key=lambda q:(q[0],q[1].type!='program_change',q[1].type!='note_off')):
        k=int(t*960);tr.append(m.copy(time=k-last));last=k
    a,b=f'/tmp/{TAG}.mid',f'/tmp/{TAG}-score.wav';mid.save(a)
    subprocess.run(['fluidsynth','-ni','-g','0.7','-r',str(SR),'-F',b,'/usr/share/sounds/sf2/FluidR3_GM.sf2',a],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    m,_=sf.read(b);m=m[:N];return np.pad(m,((0,N-len(m)),(0,0)))
fx=np.zeros((N+SR*8,2))
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def put(t,x,g=1,pan=0):
    i=int(max(0,t)*SR);x=x[:len(fx)-i];fx[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;fx[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
tt=lambda d:np.arange(int(d*SR))/SR
def plink(f=1100,d=.22):x=tt(d);return np.sin(2*np.pi*np.cumsum(f*(1+.9*(1-np.exp(-x*28))))/SR)*np.exp(-x*22)
def chime(f,d=1.8):x=tt(d);return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(2.5+2*k))*a for k,(r,a) in enumerate(((1,1),(2.76,.4),(5.4,.18))))*np.minimum(1,x*400)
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

def noise(d):return R.normal(size=int(d*SR))
def _x(d):return np.arange(len(noise(d)))/SR
def boom(d=1.6,f=52,r=3.2):x=_x(d);return np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-x*22)))/SR)*np.exp(-x*r)*1.2+lp(noise(d),420)*np.exp(-x*r*1.4)*3+bp(noise(d),600,3500)*np.exp(-x*16)*.8
def shot(d=.28):x=_x(d);return bp(noise(d),250,5500)*np.exp(-x*34)*1.4+np.sin(2*np.pi*95*x)*np.exp(-x*36)*1.1
def clang(f=520,d=.9):x=_x(d);return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(5+3*k))*a for k,(r,a) in enumerate(((1,1),(1.51,.7),(2.32,.6),(3.17,.45),(4.6,.3))))*.5+bp(noise(d),1500,7000)*np.exp(-x*60)
def creak(d=1.0,f=120):x=_x(d);g=f*(1+.35*np.sin(2*np.pi*1.3*x+1));p=np.cumsum(g)/SR;y=(p%1<.12).astype(float)-.12;return bp(y,300,2600)*np.sin(np.pi*x/d)*2
def thunk(f=150):x=_x(.2);return np.sin(2*np.pi*f*x)*np.exp(-x*30)+bp(noise(.2),200,1800)*np.exp(-x*45)
def ring(d=3,f=3150):x=_x(d);return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*1.005*x))*np.minimum(1,x*6)*np.clip((d-x)/d*1.4,0,1)**2
def rumble(d,lo=30,hi=160):return bp(noise(d),lo,hi)*3
def fade(y,a=.1,b=.2):
    y=y.copy();i,j=int(a*SR),int(b*SR);y[:i]*=np.linspace(0,1,i);y[-j:]*=np.linspace(1,0,j);return y
def gate(mus,spans):
    """spans (t0,t1,level): music dips, with short ramps"""
    g=np.ones(N)
    for a,b,l in spans:g[int(max(0,a)*SR):int(min(b,D)*SR)]=l
    k=np.hanning(int(.06*SR));return mus*fftconvolve(g,k/k.sum(),'same')[:,None]
def finish(mus,music=.05,tail=.5,fxd=3.6):
    global fx
    fx=fx[:N];pre=f'/tmp/{TAG}-pre.wav'
    vo,sr=sf.read(EP+'/vo.wav');vo=resample_poly(vo,2,1)[:N];vo=np.pad(vo,(0,N-len(vo)));vo=hp(vo,75)
    env=np.sqrt(np.maximum(fftconvolve(vo**2,np.hanning(4800)/2400,'same'),1e-10));gr=np.minimum(1,(.14/np.maximum(env,1e-4))**.35);vo=vo*np.minimum(gr,1)*1.0
    ir=R.normal(size=(int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR*11)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(vo,ir[:,c])[:N] for c in(0,1)],1)
    sp=(env>.012).astype(float);duck=1-.42*fftconvolve(sp,np.hanning(int(.35*SR))/np.hanning(int(.35*SR)).sum(),'same').clip(0,1)
    rms=lambda x:np.sqrt(np.mean(x**2));mus=mus*music/rms(mus)
    mix=vo[:,None]*1.0+wet*.045+mus*duck[:,None]*1.0+fx*duck[:,None]**fxd
    f=int(tail*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
    sf.write(pre,mix*.7,SR)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',pre,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):])
    gain=-14-float(j['input_i']);pass
    subprocess.run(['ffmpeg','-v','error','-y','-i',pre,'-af',f'volume={gain}dB,alimiter=limit=0.82:attack=3:release=60:level=false','-ar',str(SR),EP+'/mix.wav'],check=True)
    v=lambda q:round(20*np.log10(q),1);print(EP,'gain',gain,'VO',v(rms(vo[np.abs(env)>.012])),'music',v(rms(mus*duck[:,None])),'fx',v(rms(fx)))
