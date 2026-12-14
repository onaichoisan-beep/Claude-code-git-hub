import numpy as np, soundfile as sf, librosa, json, sys, os
SR=48000; BPM=105.0; BEAT=60/BPM; STEP=BEAT/4; BAR=BEAT*4; DUR=131.4; NB=int(np.ceil(DUR/BAR))+1
K=sys.argv[1]; OUT=sys.argv[2]
rng=np.random.default_rng(7)
L=int((NB*BAR+6)*SR); mixL={k:np.zeros((L,2)) for k in ['drums','bass','music','fx']}
def load(n):
    y,sr=sf.read(f"{K}/{n}.wav",always_2d=True)
    if sr!=SR: y=librosa.resample(y.T,orig_sr=sr,target_sr=SR).T
    if y.shape[1]==1: y=np.repeat(y,2,1)
    return y/ (np.abs(y).max()+1e-9)
smp={n:load(n) for n in ['kick_1','kick_2','kick_3','kick808','snare_1','snare_2','snare_3','clap_1','clap_2','ohat','braam','boom','riser','crash']+[f'hat_{i}' for i in range(1,9)]}
def put(bus,y,t,g=1.0,pan=0.0):
    i=int(t*SR); 
    if i<0: y=y[-i:]; i=0
    n=min(len(y),L-i); 
    if n<=0: return
    gl=g*np.sqrt(0.5*(1-pan))*1.414; gr=g*np.sqrt(0.5*(1+pan))*1.414
    mixL[bus][i:i+n,0]+=y[:n,0]*gl; mixL[bus][i:i+n,1]+=y[:n,1]*gr
def db(x): return 10**(x/20)
def midi(m): return 440*2**((m-69)/12)
# ---------- harmony: G minor  i - VI - III - VII ----------
prog=[('Gm',[55,58,62],43),('Eb',[55,58,63],39),('Bb',[53,58,62],46),('F',[53,57,60],41)]  # chord midi (voiced near G3), bass root midi
# arrangement per bar (0-based): sections
def sec(b):
    if b<16: return 'A'
    if b<32: return 'B'
    if b<36: return 'BRK'
    return 'C'
# ---------- synth voices ----------
def env_adsr(n,a,d,s,r,hold):
    e=np.zeros(n); A=int(a*SR); D=int(d*SR); H=int(hold*SR); R=int(r*SR)
    t=np.arange(n)
    e[:A]=np.linspace(0,1,A,endpoint=False) if A>0 else 0
    e[A:A+D]=np.linspace(1,s,max(1,len(e[A:A+D])))
    e[A+D:H]=s
    if H<n: e[H:H+R]=s*np.linspace(1,0,len(e[H:H+R])); e[H+R:]=0
    return e
def saw(f,n,ph=0):
    t=np.arange(n)/SR; x=np.zeros(n)
    for k in range(1,int(min(40,18000/f))):
        x+=np.sin(2*np.pi*k*f*t+ph*k)/k
    return x*0.6
def lp(x,fc):  # one-pole x2
    a=np.exp(-2*np.pi*fc/SR); y=x.copy()
    from scipy.signal import lfilter
    for _ in range(2): y=lfilter([1-a],[1,-a],y,axis=0)
    return y
from scipy.signal import butter,sosfilt
def bp(x,lo,hi,typ='band'):
    if typ=='low': sos=butter(4,hi,'low',fs=SR,output='sos')
    elif typ=='high': sos=butter(4,lo,'high',fs=SR,output='sos')
    else: sos=butter(2,[lo,hi],'band',fs=SR,output='sos')
    return sosfilt(sos,x,axis=0)
def b808(f0,f1,dur,glide_at=None):
    n=int((dur+0.25)*SR); t=np.arange(n)/SR
    f=np.full(n,f0)
    if f1 is not None and glide_at is not None:
        g0=int(glide_at*SR); g1=min(n,g0+int(0.09*SR)); f[g0:g1]=f0*(f1/f0)**np.linspace(0,1,g1-g0); f[g1:]=f1
    f=f*(1+0.9*np.exp(-t/0.012))  # pitch punch
    ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)
    e=np.exp(-t/max(0.25,dur*0.9))*np.clip((dur+0.2-t)/0.2,0,1)
    x=np.tanh(2.2*x)*e  # saturation for harmonics (phone speakers)
    x=np.stack([x,x],1); return x
def pad(chord,dur):
    n=int((dur+0.6)*SR); y=np.zeros((n,2))
    for m in chord+[chord[0]-12]:
        for det,pan in [(-0.08,-0.6),(0.0,0),(0.08,0.6)]:
            s=saw(midi(m+det),n,ph=rng.random()*6)
            y[:,0]+=s*np.sqrt(0.5*(1-pan)); y[:,1]+=s*np.sqrt(0.5*(1+pan))
    y=lp(y,1100)*env_adsr(n,0.25,0.3,0.8,0.6,dur)[:,None]
    return y*0.18
def stab(chord,dur=0.22):
    n=int((dur+0.3)*SR); y=np.zeros((n,2)); t=np.arange(n)/SR
    for m in chord+[chord[0]+12]:
        for det,pan in [(-0.12,-0.5),(0.12,0.5)]:
            s=saw(midi(m+12+det),n)
            y[:,0]+=s*np.sqrt(0.5*(1-pan)); y[:,1]+=s*np.sqrt(0.5*(1+pan))
    # filter env: bright attack
    bright=bp(y,0,4200,'low'); dark=bp(y,0,900,'low'); fe=np.exp(-t/0.06)[:,None]
    y=bright*fe+dark*(1-fe)
    return y*env_adsr(n,0.004,0.12,0.5,0.15,dur)[:,None]*0.22
def pluck(m,dur=0.5):
    n=int(dur*SR); t=np.arange(n)/SR; f=midi(m)
    x=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.08)+0.15*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.04)
    x*=np.exp(-t/0.22)*np.clip(t/0.003,0,1)
    return np.stack([x,x],1)*0.28
# ---------- patterns (16 steps): house / tech-house groove ----------
def sub_thump(dur=0.35):
    n=int(dur*SR); t=np.arange(n)/SR; f=48*(1+2.5*np.exp(-t/0.02)); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.16)
    return np.stack([x,x],1)
def rbass(f,dur):
    n=int((dur+0.02)*SR); t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*2*f*t)+0.25*saw(f*2,n)
    x=np.tanh(1.8*x)*np.exp(-t/0.11)*np.clip((dur-t)/0.01,0,1)*np.clip(t/0.002,0,1)
    x=lp(np.stack([x,x],1),900)
    return x
kick_times=[]
BASS_STEPS=[1,2,3,5,6,7,9,10,11,13,14,15]
for b in range(NB):
    t0=b*BAR; s=sec(b); name,ch,root=prog[b%4]
    # kick: four on the floor (no kick in breakdown first half)
    if not (s=='BRK' and b<34):
        for st in (0,4,8,12):
            put('drums',smp[f'kick_{rng.integers(1,4)}'],t0+st*STEP,db(3)); put('drums',sub_thump(),t0+st*STEP,db(-1)); kick_times.append(t0+st*STEP)
    if s!='BRK' or b>=34:
        for st in (4,12):
            put('drums',smp[f'clap_{rng.integers(1,3)}'],t0+st*STEP+0.003,db(-2),pan=0.05)
            if s in ('B','C'): put('drums',smp[f'snare_{rng.integers(1,4)}'],t0+st*STEP,db(-5))
    # off-beat open hat + 16th closed hats
    for st in (2,6,10,14):
        put('drums',smp['ohat'][:int(0.22*SR)]*np.linspace(1,0,int(0.22*SR))[:,None],t0+st*STEP,db(-17),pan=-0.15)
    for st in range(16):
        if st%4==2: continue
        g=db(-24 if st%2==1 else -21)*(0.8+0.4*rng.random())
        put('drums',smp[f'hat_{rng.integers(1,9)}'][:int(0.08*SR)],t0+st*STEP,g,pan=0.25)
    if b%8==0: put('fx',smp['crash'],t0,db(-15 if b>0 else -13),pan=-0.1)
    if b%4==3 and s!='BRK':   # small fill: claps on last beat
        for k in (13,14,15): put('drums',smp['clap_2'],t0+k*STEP,db(-9+(k-13)*2))
    # rolling bass between kicks
    f=midi(root-12)
    if f<45: f*=2
    if s!='BRK':
        for st in BASS_STEPS:
            ff=f*2 if (st in (7,15) and b%2==1) else f
            put('bass',rbass(ff,STEP*0.9),t0+st*STEP,db(-1 if st%4==2 else -4))
    else:
        put('bass',b808(f,None,BAR*0.98),t0,db(-8))
    # pads (sustained chords) every section
    put('music',pad(ch,BAR),t0,db(-1 if s!='A' else -3))
    # off-beat chord stabs (house) in B and C + brass punch on bar start
    if s in ('B','C'):
        for st in (2,6,10,14) if s=='C' else (2,10):
            put('music',stab(ch,0.12),t0+st*STEP,db(-8))
        if b%2==0: put('music',stab(ch,0.3),t0,db(-5))
    # pluck motif (sparse), A & C
    if s in ('A','C') and b%2==0:
        motif=[(0,79),(3,77),(6,74),(8,72),(11,74)] if (b//2)%2==0 else [(0,79),(3,82),(6,81),(8,79),(12,74)]
        for st,m in motif: put('music',pluck(m),t0+st*STEP,db(-10),pan=0.3)
    if b in (0,16,36): put('fx',smp['braam'],t0,db(-7)); put('fx',smp['boom'],t0,db(-9))
    if b in (15,35): put('fx',smp['riser'],t0+BAR-3.28,db(-9))
# sidechain pump on music + bass
pump=np.ones(L)
for kt in kick_times:
    i=int(kt*SR); n=int(0.28*SR); seg=1-0.55*np.exp(-np.arange(n)/SR/0.07)
    pump[i:i+n]=np.minimum(pump[i:i+n],seg[:len(pump[i:i+n])])
mixL['music']*=pump[:,None]; mixL['bass']*=(0.4+0.6*pump)[:,None]
# stop before drops: duck everything except fx in last beat before bars 16 and 36
for b in (16,36):
    a=int((b*BAR-BEAT*0.5)*SR); z=int(b*BAR*SR)
    for k in ('drums','bass','music'): mixL[k][a:z]*=np.linspace(1,0.05,z-a)[:,None]
# ---------- bus processing ----------
def comp(x,thr_db,ratio,att=0.005,rel=0.12):
    e=np.abs(x).max(1); a1=np.exp(-1/(att*SR)); r1=np.exp(-1/(rel*SR))
    from scipy.signal import lfilter
    env=lfilter([1-r1],[1,-r1],e)  # smooth
    lvl=20*np.log10(env+1e-9); gr=np.minimum(0,(thr_db-lvl)*(1-1/ratio))
    return x*db(gr)[:,None]
n=int(DUR*SR)
for k in mixL: mixL[k]=mixL[k][:n]
mixL['music']=bp(mixL['music'],90,0,'high'); mixL['drums']=bp(mixL['drums'],0,9000,'low')
st=0
mix=mixL['drums']*db(-2)+mixL['bass']*db(-1)+mixL['music']*db(3)+mixL['fx']*db(-3)
mix=comp(mix,-14,3)
mix=np.tanh(mix/np.abs(mix).max()*1.6)/np.tanh(1.6)
fo=int(0.5*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]
mix=mix/np.abs(mix).max()*0.89
sf.write(OUT,mix.astype(np.float32),SR,subtype='PCM_24')
for k in mixL: sf.write(OUT.replace('.wav',f'_{k}.wav'),(mixL[k]/max(1e-9,np.abs(mixL[k]).max())*0.8).astype(np.float32),SR,subtype='PCM_24')
print('bars',NB,'bar',BAR)
