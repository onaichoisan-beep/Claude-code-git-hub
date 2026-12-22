import numpy as np, soundfile as sf, subprocess, io
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=10.625; N=int(D*SR); C=[0,65/24,102/24,154/24,D]
def ld(f):
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR),"-ac","2","-f","f32le","-"],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).astype(float).copy()
def put(b,x,t,db,pan=0):
    i=int(t*SR); x=x*10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)]); n=min(len(x),N-i); b[i:i+n]+=x[:n]
def filt(x,k,f): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
def fade(x,a,z):
    n=len(x); e=np.ones(n); i=int(a*SR); j=int(z*SR); e[:i]=np.linspace(0,1,i); e[n-j:]*=np.linspace(1,0,j); return x*e[:,None]
vo=np.zeros((N,2)); A=ld("A.mp3"); B=ld("B.mp3"); cut=int(4.13*SR); s0=int(.2*SR)
put(vo,A[s0:cut],0,0); put(vo,A[cut:],4.13-.2+.38,0); put(vo,B[s0:],C[3]+.12,0); vo=filt(vo,'highpass',75)
sfx=np.zeros((N,2)); L=C[3]
h=ld("h.wav"); put(sfx,fade(h[:int(L*SR)],.05,.2),0,-24); w=ld("w.wav"); put(sfx,fade(w[:int((D-L+.15)*SR)],.25,.6),L-.15,-15)
p=filt(ld("p.wav"),'highpass',300); put(sfx,fade(p[:int(1.45*SR)],.03,.1),.05,-23,-.2); put(sfx,fade(p[:int(.7*SR)],.05,.1),C[2]+1.5,-26,-.3)
put(sfx,ld("d.wav"),C[1]-.3,-15,.15)
for i,t in enumerate((.42,.77,1.12)): put(sfx,ld(f"fw{i+1}.wav"),C[1]+t+.05,-15,.1)
k=1; t=.35
while t<3.9: put(sfx,ld(f"fc{(k-1)%4+1}.wav"),L+t,-19,0); k+=1; t+=np.pi/5.2
# original score: slow felt-piano notes over a warm pad, Dm feel
T=np.arange(N)/SR; mus=np.zeros((N,2)); hz=lambda m:440*2**((m-69)/12)
for c0,c1,ch in((0,5.3,(38,50,57,60,65)),(5.0,D,(34,46,53,58,62))):
    e=np.clip((T-c0)/1.4,0,1)*np.clip((c1+.6-T)/1.2,0,1)
    for m in ch:
        for det,pn in((-.04,0),(.05,1)):
            x=sum(np.sin(2*np.pi*hz(m+det)*q*T+q)/q**2.2 for q in(1,2,3)); mus[:,pn]+=x*e*.05*(1+.12*np.sin(T*.9+m))
def note(m,t,v):
    d=np.arange(int(3.2*SR))/SR; f=hz(m); x=sum(np.sin(2*np.pi*f*q*np.sqrt(1+.0004*q*q)*d)*np.exp(-d*(1.1+.55*q))/q**1.7 for q in range(1,8)); x*=np.clip(d/.008,0,1)*v; put(mus,np.stack([x,x],1),t,-13,(m-67)/30)
for m,t,v in((69,.1,.8),(72,.95,.6),(77,1.85,.75),(76,2.75,.9),(69,3.6,.5),(65,4.35,.7),(67,5.2,.55),(74,L+.02,1),(70,L+.9,.6),(77,L+1.75,.7),(74,L+2.65,.6),(69,L+3.3,.5)): note(m,t,v)
rng=np.random.default_rng(1); ir=rng.normal(size=(int(2.4*SR),2))*np.exp(-np.arange(int(2.4*SR))/SR*2.6)[:,None]; ir=filt(ir,'lowpass',3200); ir/=np.sqrt((ir**2).sum(0))
mus+=.55*np.stack([fftconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1); mus=filt(mus,'lowpass',5200)
rms=lambda x:np.sqrt((x**2).mean()); vo*=10**(-19/20)/rms(vo[np.abs(vo).max(1)>.02]); mus*=10**(-31/20)/rms(mus)
env=filt(np.abs(vo).max(1)[:,None],'lowpass',3)[:,0]; mus*=(1-.35*np.clip(env/.06,0,1))[:,None]*1.0
m=vo+sfx+mus; m[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]; print("peak",np.abs(m).max()); sf.write("mix_raw.wav",m,SR,subtype="FLOAT")
for n,x in(("vo",vo),("sfx",sfx),("mus",mus)): print(n,round(20*np.log10(rms(x)),1),[round(20*np.log10(rms(x[i*SR:(i+1)*SR])+1e-6)) for i in range(10)])
