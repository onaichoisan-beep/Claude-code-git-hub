# v4 sound (v3 levels, 6 cues >=5 s apart): v1 voice chain + earshot SFX family placed on the edit's events, thinned per the skill's rules.
import numpy as np, soundfile as sf, subprocess, json, sys
from scipy.signal import resample_poly, butter, sosfilt
SR=48000; FPS=30; K='/home/user/proj/sfx/kit'; M='/home/user/proj/sfx/magic'
v,_=sf.read('audio/voice_proc.wav'); N=len(v)
W=json.load(open('spec/aroll_words_edit.json')); plan=json.load(open('render/plan.json'))
def load(n,d=None):
    x,sr=sf.read(f'{d or K}/{n}.wav'); x=x.mean(1) if x.ndim>1 else x
    if sr!=SR: x=resample_poly(x,SR,sr)
    return x
rng=np.random.default_rng(11)
def pitch(x,semi):  # tape-style +-semitone shift
    r=2**(semi/12); n=int(len(x)/r); return np.interp(np.arange(n)*r,np.arange(len(x)),x)
lp=butter(4,6500,'low',fs=SR,output='sos')    # keep it warm: nothing above ~6.5 kHz
lpm=butter(4,9000,'low',fs=SR,output='sos')    # magic layers keep a little air, nothing above 9 kHz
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
def place(x,t,lead,gain_db,name,why,f=None):
    s=int(round((t-lead)*SR)); x=sosfilt(f if f is not None else lp,x); x=x/np.max(np.abs(x))*10**(gain_db/20)
    if s<0: x=x[-s:]; s=0
    e=min(N,s+len(x)); out[s:e]+=x[:e-s]; log.append((round(t,3),int(round(t*FPS)),name,why,gain_db))
vr=np.sqrt(np.mean(v[np.abs(v).max(1)>0.02]**2))
ref=20*np.log10(vr)  # voice RMS in dBFS
# v4: only the moments that matter, at least 5 s apart (user note on v3).
# brand star first, then the frame-style changes and the other stars, greedy by importance.
cands=[(W[83]['s'],'star','"Venus" star (brand)'),
       (W[15]['s'],'paper','first notebook-paper frame'),
       (W[37]['s'],'star','"Diwali" star'),
       (W[103]['s'],'paper','paper frame, offer beat'),
       (W[123]['s'],'star','"Diwali" star, second'),
       (W[145]['s'],'paper','paper frame, ending'),
       (W[66]['s'],'stripes','stripes frame shrink'),
       (W[117]['s'],'stripes','stripes frame shrink'),
       (W[88]['s'],'paper','paper frame')]
cues=[]
for c in cands:
    if all(abs(c[0]-k[0])>=5.0 for k in cues): cues.append(c)
cues.sort(); assert all(b2[0]-a2[0]>=5.0 for a2,b2 in zip(cues,cues[1:]))
for j,(t,kind,why) in enumerate(cues):
    semi=rng.uniform(-0.7,0.7)
    if kind=='star':
        place(pitch(load(f'pop_{j%4+1}'),semi),t,0.0,ref+9,'soft thump',why)
        place(pitch(load(f'magicpoof_{j%2+1}',M),semi),t,0.0,ref+5,'magic poof',why,lpm)
    else:
        place(load(f'glow_{j%2+1}',M),t,0.0,ref+5,'magic shimmer',why,lpm)
        if kind=='stripes': place(load(f'whoosh_{j%3+1}'),t,0.0,ref+8,'whoosh',why)
        else:
            x=load(f'paper_{j%3+1}'); x=x[int(0.21*SR):]; x[:96]*=np.linspace(0,1,96)
            place(x,t,0.0,ref+11,'paper slide',why)
mix=v+np.stack([out,out],1)
sf.write('audio/mix_pre_v4.wav',mix,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/mix_pre_v4.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),'audio/mix_v4.wav'],check=True)
json.dump(log,open('sfx/cues_v4.json','w'),indent=0)
for l in sorted(log): print(l)
