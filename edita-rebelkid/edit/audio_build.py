import subprocess,json,numpy as np,soundfile as sf,random
SR=48000
subprocess.run(['ffmpeg','-v','error','-y','-i','aroll/rough_edit.mp4','-vn','-ac','2','-ar',str(SR),
 '-af','highpass=f=70,afftdn=nr=12:nf=-30,acompressor=threshold=-22dB:ratio=3:attack=8:release=120,equalizer=f=3000:t=q:w=1:g=2.5,loudnorm=I=-15:TP=-2:LRA=7',
 'audio/voice_proc.wav'],check=True)
v,_=sf.read('audio/voice_proc.wav'); mix=v.copy()
def load(n,semi=0.0):
    x,sr=sf.read('audio/sfx/%s.wav'%n,always_2d=True)
    if x.shape[1]==1:x=np.repeat(x,2,1)
    if sr!=SR or semi:
        r=sr*2**(semi/12)
        idx=np.arange(0,len(x),r/SR); x=np.stack([np.interp(idx,np.arange(len(x)),x[:,c]) for c in range(2)],1)
    # warm it: gentle lowpass via one-pole
    y=np.zeros_like(x);a=0.55
    for c in range(2):
        acc=0.0
        for i in range(len(x)): acc=a*acc+(1-a)*x[i,c]; y[i,c]=acc
    return y/(np.abs(y).max()+1e-9)
MAP={'card':('whoosh',-6,-17),'leak':('whoosh',-3,-16),'bw':('shutter',-1,-19),'pop':('pop',-1,-18),'tap':('tap',0,-17)}
EV=json.load(open('edit/events.json'));random.seed(7);log=[]
vpk=np.abs(v).max()
for e in EV:
    n,off,db=MAP[e['t']];x=load(n,random.uniform(-0.7,0.7))
    s=int((e['f']+off)/30*SR); g=vpk*10**(db/20)*2.2
    end=min(len(mix),s+len(x)); mix[s:end]+=x[:end-s]*g; log.append((e['f'],e['t'],n))
sf.write('audio/mix_pre.wav',mix,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=7','-ar',str(SR),'audio/mix.wav'],check=True)
print('sfx',len(log),log)
