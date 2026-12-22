import numpy as np, soundfile as sf, subprocess, io
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=1467/24; N=int(D*SR); C=[0,65/24,102/24,154/24,246/24]; E=[0]
for q in (65,37,52,92,33,33,75,132,67,62,87,60,46,82,45,43,144,96,110,106): E.append(E[-1]+q/24)
S={i+1:E[i] for i in range(20)}
def ld(f):
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR),"-ac","2","-f","f32le","-"],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).astype(float).copy()
def put(b,x,t,db,pan=0):
    i=int(t*SR); x=x*10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)]); n=min(len(x),N-i); b[i:i+n]+=x[:n]
def filt(x,k,f): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
def fade(x,a,z):
    n=len(x); e=np.ones(n); i=int(a*SR); j=int(z*SR); e[:i]=np.linspace(0,1,i); e[n-j:]*=np.linspace(1,0,j); return x*e[:,None]
vo=np.zeros((N,2)); A=ld("../A.mp3"); B=ld("../B.mp3"); cut=int(4.13*SR); s0=int(.2*SR)
put(vo,A[s0:cut],0,0); put(vo,A[cut:],4.13-.2+.38,0); put(vo,B[s0:],C[3]+.12,0); 
AT=dict(c1=S[5]+.0,c2=S[7]+.0,c3=17.95,c4=21.9,c5=26.95,c6=35.35,c7=38.5,c8=40.3,c9=42.15,c10=45.0,c11=52.3)
for k,x in AT.items(): put(vo,ld(k+".mp3"),x,0)
vo=filt(vo,'highpass',75)
sfx=np.zeros((N,2)); L=C[3]
h=ld("../h.wav"); put(sfx,fade(h[:int(L*SR)],.05,.2),0,-24); w=ld("../w.wav"); put(sfx,fade(w[:int((C[4]-L+.35)*SR)],.25,.5),L-.15,-15)
p=filt(ld("../p.wav"),'highpass',300); put(sfx,fade(p[:int(1.45*SR)],.03,.1),.05,-23,-.2); put(sfx,fade(p[:int(.7*SR)],.05,.1),C[2]+1.5,-26,-.3)
put(sfx,ld("../d.wav"),C[1]-.3,-15,.15)
for i,t in enumerate((.42,.77,1.12)): put(sfx,ld(f"../fw{i+1}.wav"),C[1]+t+.05,-15,.1)
k=1; t=.35
while t<3.9: put(sfx,ld(f"../fc{(k-1)%4+1}.wav"),L+t,-19,0); k+=1; t+=np.pi/5.2

loop=lambda x,n:np.tile(x,(int(np.ceil(n/len(x))),1))[:n]
def bed(x,a,b,db,i=.2,o=.3): put(sfx,fade(loop(x,int((b-a)*SR)),i,o),a,db)
bed(h,S[5]-.1,S[7]+.1,-24); bed(h,S[11]-.1,S[17],-26); bed(h,S[19]-.1,D,-27,.5,1.2); bed(w,S[9]-.15,S[11]+.2,-17,.3,.4)
put(sfx,fade(p[:int(.9*SR)],.05,.1),S[5]+.1,-27,-.4); put(sfx,fade(p[:int(1.3*SR)],.05,.1),S[11]+.2,-26,.1)
car=ld("car.wav"); e=np.abs(car).max(1); pk=np.argmax(filt(e[:,None],'lowpass',4)[:,0])/SR; off=max(0,pk-1.45); put(sfx,fade(car[int(off*SR):],.4,.8),S[9],-16)
for i in range(5): put(sfx,ld(f"../fw{i%4+1}.wav"),S[11]+.1+i*.345,-22,.3-.12*i)
put(sfx,fade(ld("sit.wav")[:int(2.2*SR)],.01,.6),S[11]+2.0,-19,-.3); put(sfx,ld("cloth.wav"),S[13]+.7,-24); put(sfx,ld("cloth.wav"),S[14]+1.05,-23); put(sfx,ld("frame.wav"),S[14]+.05,-25)
# vinyl crackle under the record
rg=np.random.default_rng(8); cr=np.zeros((int(4.2*SR+6*SR),2)); 
for _ in range(330): i=rg.integers(0,len(cr)-60); cr[i:i+50]+=(rg.normal(size=(50,1))*np.exp(-np.arange(50)/9)[:,None])*rg.exponential(.09)
cr+=rg.normal(size=cr.shape)*.0025; put(sfx,fade(filt(filt(cr,'highpass',500),'lowpass',6500),.05,1.5),S[17],-9)
# original score
T=np.arange(N)/SR; mus=np.zeros((N,2)); hz=lambda m:440*2**((m-69)/12)
CH=dict(Dm=(38,50,57,60,65),Bb=(34,46,53,58,62),F=(41,48,53,57,60),C=(36,48,55,60,64),Gm=(31,43,50,58,62),A=(33,45,52,57,61),Am=(33,45,52,57,60),Bbj=(34,46,53,57,62),Fj=(41,48,53,57,64),D=(38,50,57,62,66))
PR=[(0,5.2,'Dm',1),(5.2,S[5],'Bb',1),(S[5],S[7],'F',1),(S[7],S[7]+3.1,'Bb',1.15),(S[7]+3.1,S[8]+2.6,'F',1.1),(S[8]+2.6,S[9],'Gm',.8),(S[9],S[10],'Dm',.8),(S[10],S[11],'A',.75),(S[11],S[12],'Dm',.7),(S[12],S[13],'Gm',.65),(S[13],S[14],'Am',.65),(S[14],S[14]+1.4,'A',.6),(S[14]+1.4,S[15],'Bb',.95),(S[15],S[16],'F',1),(S[16],S[17],'C',1),
 (S[17],S[17]+3,'Bbj',1),(S[17]+3,S[18],'C',1.15),(S[18],S[18]+2,'Dm',1.6),(S[18]+2,S[19],'Bb',1.6),(S[19],S[19]+2.3,'F',1.05),(S[19]+2.3,S[20],'C',.95),(S[20],S[20]+2.1,'Bbj',.95),(S[20]+2.1,D,'D',.8)]
for c0,c1,n,g in PR:
    i0,i1=int(max(0,c0-.3)*SR),int(min(D,c1+.8)*SR); tt=T[i0:i1]; e=np.clip((tt-c0+.3)/.9,0,1)*np.clip((c1+.8-tt)/1.1,0,1)*g
    for m in CH[n]:
        for det,pn in((-.04,0),(.05,1)): mus[i0:i1,pn]+=sum(np.sin(2*np.pi*hz(m+det)*q*tt+q)/q**2.2 for q in(1,2,3))*e*.05*(1+.12*np.sin(tt*.9+m))
def note(m,t,v):
    d=np.arange(int(3.2*SR))/SR; f=hz(m); x=sum(np.sin(2*np.pi*f*q*np.sqrt(1+.0004*q*q)*d)*np.exp(-d*(1.1+.55*q))/q**1.7 for q in range(1,8)); x*=np.clip(d/.008,0,1)*v; put(mus,np.stack([x,x],1),t,-13,(m-67)/30)
for m,t,v in((69,.1,.8),(72,.95,.6),(77,1.85,.75),(76,2.75,.9),(69,3.6,.5),(65,4.35,.7),(67,5.2,.55),(74,L+.02,1),(70,L+.9,.6),(77,L+1.75,.7),(74,L+2.65,.6)): note(m,t,v)
def mel(t0,st,ns,v):
    for i,m in enumerate(ns):
        if m: note(m,t0+i*st,v*(1 if i%4==0 else .72))
mel(S[5],.69,(72,69,77,72),.65); mel(S[7],.39,(70,74,77,81,79,77,74,77),.75); mel(S[7]+3.12,.39,(69,72,77,79,77,72),.65); mel(S[8]+2.6,.75,(74,70,67),.5)
mel(S[9],.93,(69,65,62),.5); mel(S[10],.86,(64,61,57),.55); mel(S[11],1.2,(62,69,65),.45); mel(S[12],.83,(67,70,62),.45); mel(S[13],.95,(64,69),.4)
mel(S[14]+1.4,.5,(77,74,70,74),.7); mel(S[15],.94,(81,77),.85); mel(S[16],.6,(79,76,72),.7)
mel(S[17],.5,(77,74,81,77,74,72),.6); mel(S[17]+3,.375,(76,79,72,76,79,84,79,76),.75)
mel(S[18],.25,(81,77,74,69,77,74,69,74),1.0); mel(S[18]+2,.25,(82,77,74,70,81,77,74,70),1.0)
for m,t0 in((50,S[18]),(46,S[18]+2),(41,S[19])): note(m,t0,1.3)
mel(S[19],.575,(72,77,81,77),.6); mel(S[19]+2.3,.575,(79,76,72,67),.5); mel(S[20],.7,(77,74,69),.5); note(66,S[20]+2.15,.5); note(74,S[20]+2.6,.4)
rng=np.random.default_rng(1); ir=rng.normal(size=(int(2.4*SR),2))*np.exp(-np.arange(int(2.4*SR))/SR*2.6)[:,None]; ir=filt(ir,'lowpass',3200); ir/=np.sqrt((ir**2).sum(0))
mus+=.55*np.stack([fftconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1); mus=filt(mus,'lowpass',5200)
rms=lambda x:np.sqrt((x**2).mean()); vo*=10**(-19/20)/rms(vo[np.abs(vo).max(1)>.02]); mus*=10**(-31/20)/rms(mus)
env=filt(np.abs(vo).max(1)[:,None],'lowpass',3)[:,0]; sw=np.interp(T,[0,S[7],S[8]+2.4,S[9],S[17],S[17]+4,S[18],S[19]-.3,S[19]+.4,S[20],S[20]+.8,D],[1,1.25,1.2,1,1.1,1.7,2.6,2.6,1.25,1.5,1.9,1.5]); mus*=((1-.35*np.clip(env/.06,0,1))*sw)[:,None]
m=vo+sfx+mus; m[-int(1.3*SR):]*=np.linspace(1,0,int(1.3*SR))[:,None]; print("peak",np.abs(m).max()); sf.write("mix_raw.wav",m,SR,subtype="FLOAT")
for n,x in(("vo",vo),("sfx",sfx),("mus",mus)): print(n,round(20*np.log10(rms(x)),1),[round(20*np.log10(rms(x[i*SR:(i+1)*SR])+1e-6)) for i in range(0,61,3)])
