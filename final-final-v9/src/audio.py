"""Mouth shapes from the voice + full sound mix -> assets/mix.wav"""
import numpy as np,subprocess,json,os,sys
SR=48000;D=10.0;N=int(SR*D);R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');P=R+'/../pixel-apocalypse-ep'
def load(f,af='anull'):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;return np.frombuffer(b,'f4').copy()
def trim(x,th=.012):
    i=np.where(abs(x)>th)[0];return x[max(0,i[0]-480):i[-1]+2400]
mix=np.zeros((N,2));duck=np.ones(N)
def put(x,t,g=1,pan=0,peak=True):
    if peak:x=x/max(1e-6,abs(x).max())
    i=int(t*SR);x=x[:max(0,N-i)];mix[i:i+len(x),0]+=x*g*min(1,1-pan);mix[i:i+len(x),1]+=x*g*min(1,1+pan)
rng=np.random.default_rng(1);T=np.arange(N)/SR
def lp(x,f):
    X=np.fft.rfft(x);F=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(F/f)**4),len(x))
def fade(x,a,b):
    e=np.ones(len(x));a=int(a*SR);b=int(b*SR);e[:a]=np.linspace(0,1,a);e[-b:]*=np.linspace(1,0,b);return x*e
# voices
ROOM='highpass=f=70,equalizer=f=140:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,aecho=0.9:0.35:31|53:0.18|0.10'
v1=trim(load(R+'/assets/vo/perfect.mp3',ROOM));v2=trim(load(R+'/assets/vo/change.mp3',ROOM))
print('vo lengths',len(v1)/SR,len(v2)/SR);T1,T2=2.95,5.05
put(v1,T1,.62,.12);put(v2,T2,.68)
h=SR//24;env=[0]*int(D*24)
e=np.array([np.sqrt((v2[i*h:(i+1)*h]**2).mean()) for i in range(len(v2)//h)]);e/=e.max();print('env',np.round(e,2).tolist())
for i,x in enumerate(e):
    f=int(T2*24)+i
    if f<len(env):env[f]=0 if x<.10 else 1 if x<.42 else 2
for f in range(0,len(env)-1,2):env[f+1]=env[f]=max(env[f],env[f+1])
json.dump(env,open(R+'/assets/vo/mouth.json','w'))
# room: drone, mains hum, tension
dr=sum(np.sin(2*np.pi*f*T+p)*a for f,a,p in[(43.65,1,0),(43.95,.8,1),(65.4,.45,2),(87.3,.3,0),(103.8,.16,1)])
put(fade(dr*(.65+.35*np.sin(2*np.pi*T/2.7)),1.2,.2),0,.15)
put(fade(lp(rng.normal(size=N),420),.4,.2),0,.045)
buz=np.sign(np.sin(2*np.pi*100*T))*.5+np.sin(2*np.pi*200*T);put(lp(buz,1500)*np.where(((T>.12)&(T<.17))|((T>.3)&(T<8.55)&~((T>1.55)&(T<1.6))),1,0),0,.022)
put(load(P+'3/assets/sfx/tube_on.wav'),.12,.30);
for t,g in((.62,.20),(1.95,.16),(3.35,.10),(4.65,.14),(6.0,.08)):put(load(P+'3/assets/sfx/creak.wav','volume=1')[:int(1.2*SR)],t,g,.3*(-1)**int(t))
def tick(f=2600):
    n=int(.05*SR);x=np.arange(n)/SR;return np.sin(2*np.pi*f*x)*np.exp(-x*170)+.5*rng.normal(size=n)*np.exp(-x*500)
for i in range(1,8):put(tick(2600 if i%2 else 2150),i+.0,.05,.45)
# turn: hope chord cut short, finger hit, dread
n=int(1.35*SR);x=np.arange(n)/SR;ch=sum(np.sin(2*np.pi*f*x)*a for f,a in((349.2,1),(440,.8),(523.3,.6),(698.5,.25)));put(ch*np.minimum(1,x/.5)*np.minimum(1,(1.35-x)/.03),3.4,.085)
put(load(P+'1/assets/sfx/impact-bass-2.mp3'),4.7,.34);put(load(P+'5/assets/sfx/subboom.wav'),4.7,.28)
hb=load(P+'5/assets/sfx/heartbeat_rise.wav');put(hb[-int(1.6*SR):],7.0,.42)
n=int(1.1*SR);x=np.arange(n)/SR;ring=(np.sin(2*np.pi*3150*x)+.6*np.sin(2*np.pi*3172*x))*(x/1.1)**1.5;put(ring,7.45,.055)
r=load(P+'1/assets/sfx/riser.mp3');k=int(np.argmax(abs(r)));put(r[max(0,k-int(1.05*SR)):k],7.5,.20)
# keys: select, backspace, 1, 0
ky=load(P+'3/assets/sfx/typing.mp3');pk=int(np.argmax(abs(ky)));key=ky[max(0,pk-400):pk+int(.10*SR)];key=key*np.exp(-np.arange(len(key))/SR*18)
for t,g in((8.89,.30),(9.17,.42),(9.27,.38),(9.41,.52)):put(key,t,g)
put(load(P+'5/assets/sfx/impact-bass-1.mp3')[:int(.6*SR)],9.75,.7)
mix[int(9.62*SR):int(9.74*SR)]*=.25
mix=np.tanh(mix*1.25);mix[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000',R+'/assets/mix.wav'],input=mix.astype('f4').tobytes(),check=True)
