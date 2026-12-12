import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import butter,sosfilt
SR=48000
subprocess.run(['ffmpeg','-v','error','-y','-i','aroll/rough.mp4','-vn','-ac','2','-ar',str(SR),
 '-af','highpass=f=70,afftdn=nr=12:nf=-30,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,equalizer=f=3000:t=q:w=1.2:g=2.5,loudnorm=I=-15:TP=-2:LRA=9',
 'audio/voice_proc.wav'],check=True)
v,_=sf.read('audio/voice_proc.wav'); N=len(v)
W=json.load(open('spec/aroll_words_edit.json'))
plan=json.load(open('render/plan.json'))
ev=[]
for b in plan:
    f=b['design'].get('frame') or {}
    if f.get('m') in ('stripes','paper') and not (b['beat']==1): ev.append(W[f['at']]['s'])
ev=sorted(ev); keep=[]
for t in ev:
    if not keep or t-keep[-1]>=4.0: keep.append(t)
rng=np.random.default_rng(7)
def whoosh(dur=0.42,peak=0.30):
    n=int(dur*SR); x=rng.standard_normal(n)
    # warm band: 180-1800 Hz, rising then falling envelope, peak at `peak` s
    out=np.zeros(n); seg=8
    for i in range(seg):
        a,b2=i*n//seg,(i+1)*n//seg; fc=250+1100*np.sin(np.pi*min(1,(a/n)/(peak/dur)*0.5))
        sos=butter(2,[max(120,fc*0.5),min(1800,fc*1.6)],btype='band',fs=SR,output='sos'); out[a:b2]=sosfilt(sos,x)[a:b2]
    t=np.arange(n)/SR; env=np.where(t<peak,(t/peak)**2,np.exp(-(t-peak)/0.08))
    y=out*env; return y/np.max(np.abs(y))
sfx=np.zeros(N)
for t in keep:
    w=whoosh(); s=int((t-0.30)*SR)  # peak lands on the frame change
    s=max(0,s); e=min(N,s+len(w)); sfx[s:e]+=w[:e-s]
vr=np.sqrt(np.mean(v[np.abs(v).max(1)>0.02]**2)) if v.ndim>1 else 0.1
sfx*=vr*10**(-20/20)/max(1e-9,np.sqrt(np.mean(sfx[sfx!=0]**2)))   # ~20 dB under voice RMS
mix=v+np.stack([sfx,sfx],1)
sf.write('audio/mix_pre.wav',mix,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),'audio/mix.wav'],check=True)
print('sfx at',[round(t,2) for t in keep])
