import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# felt piano, low strings, one cello. Slow, mostly silence. Both flashes are silent first; the sound arrives late.
PNO,STR,VC,HAL=0,1,2,3
for c,p,r in((PNO,0,105),(STR,48,115),(VC,42,100),(HAL,89,120)):prog(c,p,r)
w4=w('a4','white')-.02;w8=w('a8','white')-.02
def P(t,ps,d=3.0,v=46):
    for i,p in enumerate(ps if isinstance(ps,tuple) else (ps,)):n(PNO,t+i*.035,p,d,v-3*i)
def pad(a,b,ps,v=38):
    for p in ps:n(STR,a,p,b-a,v);n(HAL,a,p+12 if p<60 else p,b-a,max(20,v-12))
P(.05,(45,64),3,50);P(1.35,72,2.4,46);P(2.0,71,2.0,42);pad(.05,s('a2')-.1,(45,52),30)
a=s('a2')-.05;P(a,(41,60),3,48);P(a+.85,69,2.5,44);P(a+1.6,67,2.2,42);P(a+2.3,64,2.2,40);pad(a,s('a3')-.15,(41,48,57),30)
a=s('a3')-.05;P(a,(48,67),3,44);P(a+.9,(76,),2.5,40);P(a+1.7,74,2.2,38);pad(a,s('a4')-.1,(48,55,64),26)
a=s('a4')-.05;L=(w4-a)/6;pad(a,w4-.05,(45,52,57),28)
for i,q in enumerate(((45,64),69,(43,67),71,(41,64),72)):P(a+i*L,q,2.6,42+i)
for i in range(6):P(a+i*L+L/2,(60,60,59,59,57,57)[i],1.6,28+i)
# after flash 1
a=s('a5')-.1;pad(a,s('a6')-.05,(33,45,52,53),34);P(a+.3,(40,64),3.2,38);P(a+1.1,65,2.2,34)
a=s('a6')-.05;P(a,(48,64),3,50);P(a+.55,67,2,46);P(a+1.0,72,2.2,46);pad(a,s('a7')-.1,(48,52,55,64),34)
a=s('a7')-.05;b=s('a8')-.05;q=(b-a)/8;pad(a,b,(45,52),26)
for i,p in enumerate(((45,57),64,(43,59),62,(41,57),60,(40,56),59)):P(a+i*q,p,1.9,42)
a=b;q=(w8-a)/7;pad(a,w8-.04,(38,45,53),30);n(VC,a,50,w8-a-.05,48)
for i in range(7):P(a+i*q,(62,65,69,62,65,70,71)[i],1.2,38+i*3)
# after flash 2
a=s('a9')-.05;pad(a,s('a10')-.1,(33,45,52),32);P(a+.5,(45,60),3,40);P(a+1.35,64,2.6,40)
a=s('a10')-.05;b=s('a11')-.1;q=(b-a)/8
pad(a,a+4*q,(41,48,57,60),30);pad(a+4*q,b,(43,50,59,62),32)
for i,p in enumerate(((41,65),69,72,76,(43,67),71,74,79)):P(a+i*q,p,2.4,44)
n(VC,a+2*q,57,2*q,40);n(VC,a+4*q,59,3.6*q,42)
a=s('a11')-.05;P(a,(45,64),3,46);P(a+.9,72,2.4,42);P(a+1.55,71,2.4,38);pad(a,s('a12')-.1,(45,52,60),28)
a=s('a12')-.05;b=s('a13')-.1;q=(b-a)/6;pad(a,a+3*q,(41,53,57,60),34);pad(a+3*q,b,(43,50,59,62),36);n(VC,a,60,3*q,46);n(VC,a+3*q,62,2.9*q,48)
for i,p in enumerate(((41,69),72,76,(43,74),71,67)):P(a+i*q,p,2.6,46)
a=s('a13')-.05;pad(a,D-.35,(45,52,60,64),34);P(a,(45,69),3,48);P(a+.95,(72,),3,46);P(w('a13','third')+.1,(45,64,71),3,42);P(w('a13','third')+1.0,(57,60,69),2.2,34)
mus=render_score();mus=gate(mus,[(w4-.02,s('a5')-.14,.0),(w8-.02,s('a9')-.1,.0)])
def wind(d,lo=160,hi=900):
    x=tt(d);return bp(noise(d),lo,hi)*(.55+.45*np.sin(2*np.pi*.23*x+R.uniform(0,6)))
def cic(d):
    x=tt(d);return bp(noise(d),4200,7200)*(.5+.5*np.sin(2*np.pi*11*x))*(.6+.4*np.sin(2*np.pi*.5*x))
def crick(d):
    x=tt(d);return np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*17*x)>.2)*(np.sin(2*np.pi*.9*x)>.1)
put(0,fade(wind(s('a2')),.05,.4),.05)
a=s('a2')-.08;d=s('a3')-a-.05;put(a,fade(rumble(d,35,160),.4,.4),.10)
t=a+.05;i=0
while t<a+d-.2:put(t,fade(bp(noise(.2),180,1100),.03,.12),.075*(1 if i%4 in(0,2) else .7),-.4+.8*(t-a)/d);t+=.17;i+=1
a=s('a3')-.08;put(a,fade(cic(w4-a),1.2,.02),.012);put(a+.3,bird(2600),.10,-.5);put(a+1.6,bird(3000),.08,.5)
t=s('a4')
while t<w('a4','when')-.1:put(t,step(.12,105),.22);t+=.507
def late(w0,to,g=1):
    # silence, then the pressure wave
    put(w0+.62,boom(2.4,34,1.5),.75*g);put(w0+.62,fade(rumble(min(3.0,to-w0+1.4),22,95),.05,1.4),.26*g)
    x=tt(to-w0+1.2);put(w0+.25,fade(np.sin(2*np.pi*1650*x),.4,1.4),.012)
late(w4,s('a5'));late(w8,s('a9'),.9)
put(s('a5')-.2,fade(wind(s('a6')-s('a5')+.2,120,600),.4,.3),.085);
for i in range(5):put(s('a5')+.2+i*.33,fade(bp(noise(.1),1200,4000),.01,.07),.035,R.uniform(-.6,.6))
put(s('a6')-.05,fade(crick(s('a7')-s('a6')),.2,.2),.006);put(s('a6')+.1,creak(.6,80),.12)
t=s('a7')
while t<w8-.1:put(t,clack(),.10,.45) if 'clack' in globals() else None;t+=.5
put(w8+.66,fade(hp(noise(.8),3000)*np.exp(-tt(.8)*5),.005,.3),.10)
put(s('a9')-.3,fade(wind(s('a10')-s('a9')+.2,120,600),.5,.4),.08)
for i in range(4):put(s('a9')+.1+i*.42,paper(.4),.07,(-1)**i*.5)
put(s('a9')+.5,fade(bp(noise(.5),150,900),.1,.3),.12)
put(s('a10')-.02,paper(.5),.16);put(w('a10','survivor')+.1-.08-.02,thunk(120),.5);put(w('a10','both')+.0,thunk(105),.6)
put(s('a11')-.08,fade(wind(s('a12')-s('a11')),.4,.4),.05)
a=s('a12')-.08;put(a,fade(crick(D-a),.6,1.0),.005);put(a,fade(bp(noise(D-a),200,900)*(.5+.5*np.sin(2*np.pi*.4*tt(D-a))),.5,1.0),.03)
finish(mus,.05,1.0)
