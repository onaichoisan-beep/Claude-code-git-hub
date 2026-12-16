# Lay earshot SFX on the reel: transitions + motion-graphic moments. Writes sfx track and full mix.
import json,sys,numpy as np,soundfile as sf
K='./sfx/kit/'; SR=48000
man={s['file'] if 'file' in s else None:s for s in []}
mix,sr=sf.read('./mix9.wav'); assert sr==SR
N=len(mix); trk=np.zeros((N,2))
PEAK={'swish':-13,'whoosh':-10,'card':-9,'rise':-11,'slide':-15,'tick':-16,'pop':-13,'knock':-13,'count':-17,'hit':-9,'shine':-14,'fastwhoosh':-12,'popsoft':-12,'bubble':-13}
PK={}  # peak time per file
cnt={}
def load(name):
    d,_=sf.read(K+name+'.wav'); d=d if d.ndim==2 else np.stack([d,d],1)
    pk=np.argmax(np.abs(d).max(1))/SR; return d,pk
def take(role,base):
    files={'popsoft':8,'bubble':6,'swish':6,'whoosh':4,'card':0,'rise':3,'slide':6,'tick':10,'pop':6,'knock':3,'count':0,'hit':2,'shine':2,'fastwhoosh':3}
    n=files.get(base,files[role]) if base!=role else files[role]; n=4 if base=='whoosh' else n; 
    if n==0: return base
    i=cnt.get(base,0); cnt[base]=i+1; return f'{base}_{i%n+1}'
cues=[]
def add(t,role,base=None,db=0,align='peak'):
    cues.append((t,role,base or role,db,align))
# ---- transitions ----
AB=[1.7143,5.1429,8.2857,13.1429,16.5714,32.0,21.7143,34.8571,41.1429,44.5714,49.1429,56.0,66.2857,70.8571,75.4286,82.2857,87.4286,96.5714,99.4286,102.8571,108.5714,114.2857,118.2857,121.1429,124.5714]
BURNS=[61.143,82.286,121.143]; IMPACT=[14.286,33.143,45.714,105.143,119.429,125.714]
for t in AB:
    if any(abs(t-b)<0.05 for b in BURNS): continue
    add(t,'swish')
for t in IMPACT: add(t,'whoosh')
for b in BURNS: add(b,'rise'); add(b,'whoosh',db=-2)
add(31.2,'card','whoosh')
# ---- motion graphics ----
for t in [0.55,22.6,51.6,64.6,67.7,79.45,103.55,129.75]: add(t,'slide')
for t in [22.74,23.42,24.34,25.42,26.84,29.80]: add(t,'popsoft')
for t in [51.78,56.58,59.68]: add(t,'knock')
add(64.56,'pop'); add(64.60,'count',align='start')
for t in [67.76,71.54]: add(t,'bubble')
for t in [79.54,82.36,83.68,86.04,87.34,90.76,93.98,96.06]: add(t,'popsoft'); add(t+0.01,'tick',db=-4)
for t in [104.01,104.48]: add(t,'tick')
add(106.28,'pop')
add(119.42,'shine'); add(120.34,'hit')
add(129.8,'shine',db=-2)
# ---- v8: hero caption punch words ----
for t in [3.52,3.92,12.56,22.74,71.54,71.80,82.36,100.16,114.98,116.84,29.80,30.54,33.24,33.66,56.84,60.62,62.12,77.52,78.54,112.24,122.60]: add(t+0.03,'pop',db=-1)
# ---- v8: website pill drops from the top, settles, lifts out ----
for a0,b0 in [(124.3,129.5)]:
    add(a0+0.32,'fastwhoosh',db=-2); add(a0+0.42,'popsoft'); add(b0-0.15,'swish',db=-5)
# ---- v8: end card (starts 131.4) ----
E=131.4
add(E,'rise',db=-1); add(E+0.04,'hit',db=-2)
for dt in [0.40,0.60]: add(E+dt,'slide',db=-2)
add(E+1.00,'pop'); add(E+1.30,'popsoft')
for i in range(5): add(E+1.70+0.12*i,'bubble',db=-3)
add(E+2.45,'hit',db=-4); add(E+2.50,'shine',db=-3)
add(E+2.80,'tick',db=-2)
# ---- v9: UMM Growth logo sting after the end card (xfade at 135.8, logo forms at ~136.53) ----
add(135.9,'whoosh',db=-3); add(136.53,'hit',db=-2); add(136.56,'shine',db=-4)
# a soft pop as each panel lands, and on the brand tag / sign-off
for t in [0.62,51.68,64.66,67.62,79.38,103.62,129.85]: add(t,'bubble',db=-2)
log=[]
for t,role,base,db,align in sorted(cues):
    f=take(role,base); d,pk=load(f)
    g=10**((PEAK[role]+db)/20)/max(1e-9,np.abs(d).max()); d=d*g
    st=int(round((t-(pk if align=='peak' else 0))*SR)); st=max(st,0); e=min(N,st+len(d))
    trk[st:e]+=d[:e-st]
    a,b=max(0,int((t-0.5)*SR)),min(N,int((t+0.5)*SR))
    rel=20*np.log10(np.sqrt((d**2).mean())+1e-12)-20*np.log10(np.sqrt((mix[a:b]**2).mean())+1e-12)
    log.append(f'{t:7.2f} {role:6s} {f:14s} rms vs mix {rel:+5.1f} dB')
print('\n'.join(log)); print(len(cues),'cues')
out=mix+trk; pk=np.abs(out).max(); print('peak before limiter',20*np.log10(pk))
sf.write(sys.argv[1],trk.astype(np.float32),SR,subtype='FLOAT'); sf.write(sys.argv[2],out.astype(np.float32),SR,subtype='FLOAT')
