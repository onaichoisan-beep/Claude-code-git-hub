"""Second-season score helper on top of audio.py: chord names, short melody notation, backing patterns, extra effects."""
from audio import *
import audio as _A
NT={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'M7':(0,4,7,11),'d':(0,3,6),'d7':(0,3,6,9),'s4':(0,5,7),'s2':(0,2,7),'6':(0,4,7,9),'m6':(0,3,7,9),'5':(0,7,12),'+':(0,4,8),'9':(0,4,10,14)}
def ch(x):
    m=re.match(r'([A-G])([#b]?)(.*)',x);r=(NT[m[1].lower()]+{'#':1,'b':-1,'':0}[m[2]])%12;return r,[r+i for i in Q[m[3]]]
def voic(x,c=60):
    """close voicing with every note nearest to c"""
    r,p=ch(x);return sorted({(q-c+6)%12+c-6 for q in p})
def bass(x,lo=36):r,_=ch(x);return lo+(r-lo)%12
def pit(x):
    m=re.match(r'([a-g])([#b]?)(\d)',x);return 12*(int(m[3])+1)+NT[m[1]]+{'#':1,'b':-1,'':0}[m[2]]
def mel(c,a,b,txt,u,v=78,leg=.92,tr=0,loop=True):
    """'c5:2 e5 r g5:.5' - pitch:length in units of u; r = rest; repeats until b"""
    t=a;k=[x.split(':') for x in txt.split() if x!='|'];i=0
    while t<b-.06 and (loop or i<len(k)):
        x=k[i%len(k)];l=(float(x[1]) if len(x)>1 else 1)*u
        if x[0]!='r':n(c,t,pit(x[0])+tr,min(l*leg,b-t),v+(5 if i%4==0 else 0))
        t+=l;i+=1
    return t
def back(a,b,chs,u,st,B=None,C=None,v=62,per=8,c0=60,dr=None,DRv=0,lo=36):
    """backing from a to b. u = eighth note, per = eighths a chord. B bass channel, C chord channel, dr = drum pattern name"""
    chs=chs.split();i=0;t=a
    while t<b-.05:
        x=chs[(i//per)%len(chs)];k=i%per;p=voic(x,c0);r=bass(x,lo);l=lambda q:min(q*u,b-t)
        def cc(L,dv=0):
            if C is not None:
                for q in p:n(C,t,q,l(L),v+dv)
        def bb(q,L,dv=6):
            if B is not None:n(B,t,q,l(L),v+dv)
        if st=='oom':
            if k%4==0:bb(r if k%8==0 else r+7 if r<43 else r-5,1.7)
            if k%4==2:cc(.8,-8)
        elif st=='waltz':
            if k%6==0:bb(r,1.8)
            elif k%2==0:cc(.9,-10)
        elif st=='arp':
            q=(p+[p[0]+12]+p[::-1][:-1]);
            if C is not None:n(C,t,q[k%len(q)],l(1.6),v+(6 if k==0 else -4))
            if k==0:bb(r,per*.95,0)
        elif st=='ost':
            if B is not None:n(B,t,r+(0,0,12,0,0,7,12,0)[k%8],l(.75),v+(12 if k%4==0 else 0))
            if k==0:cc(per*.95,-14)
        elif st=='pad':
            if k==0:cc(per*1.0,0);bb(r,per*1.0,0)
        elif st=='stab':
            if k in(0,3,6):cc(.7,4)
            if k in(0,3,6,7):bb(r,.8,8)
        elif st=='walk':
            if k%2==0:bb(r+(0,p[1]-p[0] if p[1]-p[0]<6 else 4,7,9)[(k//2)%4],1.6)
            if k in(3,6):cc(.5,-8)
        elif st=='march':
            if k%4==0:bb(r if k%8==0 else r+7 if r<43 else r-5,1.4,10)
            if k%2==1:cc(.6,-10)
        elif st=='rock':
            bb(r,.8,6 if k%2 else 14)
            if k in(0,3,4):cc(.9,0)
        elif st=='tick':
            if k%2==0:bb(r,.5,0)
        elif st=='hab':
            if k in(0,3,4,6):bb(r if k in(0,4) else r+7 if r<43 else r-5,1.2)
            if k in(2,6,7):cc(.7,-8)
        if dr:
            K={'oom':(36,42,38,42,36,42,38,42),'brush':(40,0,42,0,40,0,42,42),'rock':(36,42,38,42,36,36,38,42),'march':(36,0,38,38,36,0,38,40),'snr':(38,40,38,38,38,40,38,40),'tom':(41,0,41,43,0,41,45,0),'tick':(37,0,42,0,37,0,42,0),'four':(36,42,36,46,36,42,36,46),'shake':(70,70,69,70,70,69,70,70),'slow':(36,0,0,0,38,0,0,0),'clap':(36,0,39,0,36,36,39,0)}[dr][k%8]
            if K:n(9,t,K,.08,(DRv or v)+(8 if k%4==0 else -6))
        t+=u;i+=1
def hit(t,chs,cs,L=.4,v=92,cr=True,c0=60):
    p=voic(chs,c0);r=bass(chs)
    for c in cs:
        for q in p:n(c,t,q,L,v)
    n(cs[-1],t,r,L,v+6)
    if cr:n(9,t,49,1.2,v-4);n(9,t,36,.2,v)
def roll(a,b,k=38,v0=30,v1=88,st=.055):
    t=a
    while t<b:n(9,t,k,.05,v0+(v1-v0)*((t-a)/max(.01,b-a))**1.5);t+=st
# ---- effects ----
S=_A.R
def crowd(d,g=1,hi=2600):
    x=tt(d);y=bp(noise(d),450,hi)*(.6+.4*np.sin(2*np.pi*1.7*x));y=y+sum(bp(noise(d),f,f*1.18)*(.5+.5*np.sin(2*np.pi*(.7+k*.37)*x+k*2))*1.4 for k,f in enumerate((620,840,1150,1500)));return fade(y,min(.12,d/4),min(.4,d/3))*g
def gasp(d=.7):x=tt(d);return fade(bp(noise(d),700,3200)*np.sin(np.pi*np.minimum(1,x/d*1.3))**2,.02,.2)
def laugh(d=1.4):x=tt(d);return fade(bp(noise(d),500,1800)*(.5+.5*np.sin(2*np.pi*5.4*x))**2+bp(noise(d),800,2600)*(.5+.5*np.sin(2*np.pi*6.3*x+1))**2,.08,.4)
def eng(d,f=34,f1=None):x=tt(d);q=np.linspace(f,f1 or f,len(x))*(1+.05*np.sin(2*np.pi*3*x));p=np.cumsum(q)/SR;return fade(lp((p%1<.22)*1.-.22,700)*(1+.4*np.sin(2*np.pi*f/4*x)),.08,.15)
def plane(d,f=78,f1=None):x=tt(d);p=np.cumsum(np.linspace(f,f1 or f,len(x)))/SR;return fade(lp((p%1)*2-1,900)*.5+lp((p*1.013%1)*2-1,900)*.5+bp(noise(d),200,900)*.6,.2,.3)
def jet(d,g0=1,g1=1):x=tt(d);return fade((bp(noise(d),150,900)*1.2+np.sin(2*np.pi*2100*x)*.03+bp(noise(d),900,3800)*.5)*np.linspace(g0,g1,len(x)),.15,.25)
def wind(d,f=500):x=tt(d);a=bp(noise(d),f*.5,f*1.5)*(.55+.45*np.sin(2*np.pi*.6*x+1));return fade(a+bp(noise(d),f*1.6,f*3)*(.3+.3*np.sin(2*np.pi*.43*x)),.2,.3)
def waves(d,r=.35):x=tt(d);return fade(bp(noise(d),200,1400)*(.35+.65*np.clip(np.sin(2*np.pi*r*x),0,1)**1.5),.2,.3)
def rainy(d):return fade(bp(noise(d),1200,7000)*.7+bp(noise(d),300,900)*.3,.15,.25)
def fires(d):
    y=lp(noise(d),500)*.8
    for _ in range(int(d*22)):i=int(S.uniform(0,max(.01,d-.05))*SR);q=bp(noise(.03),1500,7000)*np.exp(-tt(.03)*150)*S.uniform(.6,2.2);y[i:i+len(q)]+=q[:len(y)-i]
    return fade(y,.1,.3)
def thunder(d=2.2):x=tt(d);return fade(lp(noise(d),260)*4*np.exp(-x*1.7)*(1+.5*np.sin(2*np.pi*4*x))+bp(noise(d),900,6000)*np.exp(-x*22)*1.8,.002,.4)
def zap(d=.5):x=tt(d);return bp(noise(d),1500,8000)*(np.sin(2*np.pi*58*x)>.2)*np.exp(-x*6)
def honk(f=290,d=.28):x=tt(d);y=((x*f*(1-.12*x/d))%1<.4)*1.-.4;return fade(bp(y,250,2600),.01,.05)
def horn(f=110,d=1.6):x=tt(d);return fade(lp(sum(((x*f*k)%1)*2-1 for k in(1,1.26,1.5)),900)*.4,.1,.3)
def whistle(f=780,d=.9):x=tt(d);q=np.minimum(1,x*14);return fade(sum(np.sin(2*np.pi*f*r*(1-.06*(1-q))*x) for r in(1,1.25,1.5))*.3+bp(noise(d),f,f*4)*.3,.03,.12)
def siren(d,a=420,b=900,r=.45):x=tt(d);f=a+(b-a)*(.5-.5*np.cos(2*np.pi*r*x));return fade(lp(((np.cumsum(f)/SR)%1<.5)*1.-.5,2600),.1,.3)
def tones(fs,d=.09,g=.0):return np.concatenate([np.r_[np.sin(2*np.pi*f*tt(d))*np.sin(np.pi*tt(d)/d),np.zeros(int(g*SR))] for f in fs])
def vox(f0,f1,d,n0=.3,lo=350,hi=2600,vib=0):x=tt(d);f=np.linspace(f0,f1,len(x))*(1+vib*np.sin(2*np.pi*28*x));y=((np.cumsum(f)/SR)%1<.3)*1.-.3;return fade(bp(y,lo,hi)+bp(noise(d),lo*1.4,hi)*n0,.015,min(.08,d/3))
def cluck():return vox(620,480,.09,.2,500,3500)
def squawk():return vox(700,1150,.38,.4,700,4000,.08)
def oink():return np.r_[vox(190,260,.13,.9,250,2200,.2),np.zeros(int(.05*SR)),vox(210,170,.16,.9,250,2200,.2)]
def meow(k=1):x=tt(.6);f=(560+330*np.sin(np.pi*np.minimum(1,x/.45)))*k;y=((np.cumsum(f)/SR)%1<.35)*1.-.35;return fade(bp(y,600,3000)*np.sin(np.pi*x/.6)**.6,.03,.15)
def neigh():x=tt(.9);f=1150*(1-.45*x/.9)*(1+.09*np.sin(2*np.pi*13*x));y=((np.cumsum(f)/SR)%1<.35)*1.-.35;return fade(bp(y,700,3800)*(.6+.4*np.sin(2*np.pi*13*x)),.04,.3)
def gullc():return np.concatenate([fade(bp(((np.cumsum(np.linspace(1500,1000,int(.17*SR)))/SR)%1<.35)*1.-.35,900,4500),.02,.06),np.zeros(int(.05*SR))]*3)
def growl(d=.8):return vox(75,60,d,.8,80,900,.12)
def squeak(f=1900):x=tt(.09);return np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*x/.09)))/SR)*np.sin(np.pi*x/.09)
def feet(a,b,st,g=.35,f=120):
    t=a;i=0
    while t<b:put(t,step(.09,f),g,(-1)**i*.2);t+=st;i+=1
def rep(a,b,st,fn,g=.3,sp=.4,jit=.3):
    t=a;i=0
    while t<b:put(t+S.uniform(0,st*jit),fn() if callable(fn) else fn,g*S.uniform(.7,1.1),S.uniform(-sp,sp));t+=st;i+=1
def bang(t,g=.8,d=2.2):put(t,boom(d,48,2.4),g);put(t,fade(lp(noise(d),900),.002,.8)*np.exp(-tt(d)*2.2)*2,g*.5)
def riser(a,b,g=.12):d=b-a;x=tt(d);put(a,fade(bp(noise(d),500,5000)*(x/d)**2.2,.01,.03),g)
_spl=_A.splash
def splash(d=.6):return _spl(max(d,.55))
