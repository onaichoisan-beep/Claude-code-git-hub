# v2 sound: v1 voice chain + earshot SFX family placed on the edit's events, thinned per the skill's rules.
import numpy as np, soundfile as sf, subprocess, json, sys
from scipy.signal import resample_poly, butter, sosfilt
SR=48000; FPS=30; K=sys.argv[1] if len(sys.argv)>1 else '/home/user/proj/sfx/kit'
v,_=sf.read('audio/voice_proc.wav'); N=len(v)
W=json.load(open('spec/aroll_words_edit.json')); plan=json.load(open('render/plan.json'))
def load(n):
    x,sr=sf.read(f'{K}/{n}.wav'); x=x.mean(1) if x.ndim>1 else x
    if sr!=SR: x=resample_poly(x,SR,sr)
    return x
rng=np.random.default_rng(11)
def pitch(x,semi):  # tape-style +-semitone shift
    r=2**(semi/12); n=int(len(x)/r); return np.interp(np.arange(n)*r,np.arange(len(x)),x)
lp=butter(4,6500,'low',fs=SR,output='sos')    # keep it warm: nothing above ~6.5 kHz
markers=[]; pops=[]
for b in plan:
    d=b['design']; f=d.get('frame') or {}
    if f.get('m') in('stripes','paper') and f.get('at',0)>0:
        markers.append((W[f['at']]['s'],'whoosh' if f['m']=='stripes' else 'paper'))
    for pg in d.get('pages',[]):
        t=W[pg['at']]['s']; ks=[k['s'] for L in pg['L'] for k in L['k']]; x=pg.get('x_',{})
        if 'star' in x: pops.append((t,0,'star'))
        elif 'chunky' in ks or 'serif' in ks: pops.append((t,1,'accent page'))
        else: pops.append((t,2,'page'))
    if 'arrow' in d: pops.append((W[d['arrow'].get('at',0)]['s'] if isinstance(d['arrow'],dict) else 0,0,'arrow'))
# arrow in plan sits on page x_ or design; add measured time explicitly if missing
if not any(p[2]=='arrow' for p in pops): pops.append((W[95]['s'],0,'arrow'))
pops=[p for p in pops if p[0]>0]
kept=[]
def ok(t):
    if t<5.0: return False                                   # first 5 s stays clear
    for m,_ in markers:
        if -25/FPS<=t-m<=30/FPS: return False                # no pop -25..+30 f around a marker
    return all(abs(t-k[0])>=max(18/FPS,1.2) for k in kept)    # >=18 f (and >=1.2 s for taste) between pops
for p in sorted(pops,key=lambda p:(p[1],p[0])):
    if p[1]==2: continue                                     # plain sans pages get no sound
    if ok(p[0]): kept.append(p)
kept.sort()
out=np.zeros(N); log=[]
def place(x,t,lead,gain_db,name,why):
    s=int(round((t-lead)*SR)); x=sosfilt(lp,x); x=x/np.max(np.abs(x))*10**(gain_db/20)
    if s<0: x=x[-s:]; s=0
    e=min(N,s+len(x)); out[s:e]+=x[:e-s]; log.append((round(t,3),int(round(t*FPS)),name,why,gain_db))
vr=np.sqrt(np.mean(v[np.abs(v).max(1)>0.02]**2))
ref=20*np.log10(vr)  # voice RMS in dBFS
i=0
for t,kind in markers:
    i+=1
    if kind=='whoosh': place(load(f'whoosh_{i%3+1}'),t,0.0,ref-12,'whoosh','stripes frame shrink starts')
    else:
        x=load(f'paper_{i%3+1}'); x=x[int(0.21*SR):]; x[:96]*=np.linspace(0,1,96)   # trim so the slide peaks ~30 ms after the cut
        place(x,t,0.0,ref-11,'paper slide','notebook-paper frame enters')
for j,(t,pr,why) in enumerate(kept):
    semi=rng.uniform(-0.7,0.7)
    if pr==0: place(pitch(load(f'pop_{j%4+1}'),semi),t,0.0,ref-8,'soft thump',why)
    else:     place(pitch(load(f'tick_{j%4+1}'),semi),t,0.0,ref-15,'soft tick',why)
mix=v+np.stack([out,out],1)
sf.write('audio/mix_pre_v2.wav',mix,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/mix_pre_v2.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),'audio/mix_v2.wav'],check=True)
json.dump(log,open('sfx/cues_v2.json','w'),indent=0)
for l in sorted(log): print(l)
