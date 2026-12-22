import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# comic military march in D minor -> silence -> gallop -> lonely bugle -> march tag
TUB,PIC,TRB,TPT,STR,DR,TIM=0,1,2,3,4,9,5
for c,p,r in((TUB,58,50),(PIC,72,70),(TRB,57,60),(TPT,56,90),(STR,48,80),(DR,48,60),(TIM,47,80)):prog(c,p,r)
B=.5
def drums(a,b,v=70,dbl=False):
    t=a;i=0
    while t<b-.04:
        k=i%8
        n(DR,t,38,.1,v+(16 if k in(0,4) else 0));
        if k in(3,7):n(DR,t+B/4,38,.1,v-14)
        if k%2==0:n(DR,t,36,.2,v+10)
        if dbl:n(DR,t+B/4,38,.1,v-8)
        t+=B/2;i+=1
def oom(a,b,ch,v=80,u=B):
    t=a;i=0
    while t<b-.05:
        r=ch[int(i//4)%len(ch)];n(TUB,t,r if i%4<2 else r-5,u*.7,v)
        for q in(12,15 if r in(38,43,45) and r!=45 else 16,19):n(TRB,t+u/2,r+q,u*.3,v-22)
        t+=u;i+=1
def roll(a,b,v0=30,v1=100):
    t=a
    while t<b:n(DR,t,38,.05,v0+(v1-v0)*(t-a)/(b-a),0);t+=.045
MEL=[(74,.5),(74,.25),(74,.25),(77,.5),(74,.5),(81,1),(77,.5),(74,.5),(79,.5),(77,.25),(76,.25),(74,.5),(73,.5),(74,1.5),(None,.5)]
drums(.05,s('a1')+w('a1','to')-.1,64);oom(.05,w('a1','to')-.1,[38,38,43,45],72)
a=w('a2','birds')+.05
for i,(p,d) in enumerate(((50,.22),(49,.22),(48,.22),(47,.8))):n(TRB,e('a2')-.15+i*.16,p+0,d,78)
a=s('a3')-.05;z=s('a4')-.05;drums(a,z,66);oom(a,z,[38,38,43,45],78);seq(PIC,a,MEL,B*1.05,72,.7)
a=z;z=s('a5')-.1;drums(a,z,74);oom(a,z,[43,38,45,38],82);seq(PIC,a,[(79,.5),(79,.25),(79,.25),(82,.5),(79,.5),(81,1),(77,.5),(74,.5),(76,.5),(73,.5),(76,.5),(79,.5),(77,.5),(76,.5)],B,72,.7)
roll(z-.55,z,40,96)
a=w('a5','the')-.05;z=w('a6','jams')-.08;drums(a,z,86,True);oom(a,z,[38,41,43,45],90,.36)
seq(TPT,a+.7,[(74,.5),(77,.5),(81,1),(82,.5),(81,.5),(77,1)],.36,86,.8)
for i,p in enumerate((57,54,50,45)):n(TUB,z+.12+i*.17,p-12,.14,76-i*6)
a=s('a7')-.02;z=s('a8')-.1;drums(a,z,70);oom(a,z,[38,40,41,45],80);roll(z-.5,z,40,105)
a=s('a8')-.06;z=s('a9')-.22;drums(a,z,92,True);oom(a,z,[38,38,43,45],94,.3);seq(PIC,a,[(86,.5),(81,.5),(86,.5),(81,.5),(89,.5),(86,.5),(82,.5),(79,.5),(85,.5),(81,.5),(86,1)],.3,88,.7)
a=s('a9')-.05;x=w('a9','986')-.45
for i in range(6):n(STR,a+i*.35,50+(i%2)*3,.2,50)
roll(x,w('a9','986')+.3,30,92);n(DR,w('a9','986')+.32,49,1,96);n(TUB,w('a9','986')+.32,38,.6,92);n(TRB,w('a9','986')+.32,62,.6,84)
for i,(p,d) in enumerate(((58,.2),(57,.2),(56,.2),(55,.9))):n(TRB,e('a10')-.1+i*.13,p,d,80)
seq(TPT,s('a11')-.05,[(69,1),(74,1.5),(72,.5),(70,.5),(69,1.6)],.36,60,1.05)
n(TIM,s('a12')+.02,38,1.2,60)
a=s('a13')-.05;z=w('a13','coat')-.1;drums(a,z,54);oom(a,z,[38,43,45,38],66);seq(PIC,a,MEL,B,58,.7)
roll(z,w('a13','arms')+.2,26,90)
t=e('a13')+.42
for q in(38,50):n(TUB,t,q,.5,100)
for q in(62,66,69,74):n(TPT,t,q,.45,88)
for q in(86,90):n(PIC,t,q,.4,80)
n(DR,t,49,1.2,104);n(DR,t,36,.3,110)
mus=render_score()
mus=gate(mus,[(s('a2')-.12,e('a2')-.2,.0),(s('a12')-.12,s('a12')-.0,.1)])
# sound design
def burst(a,b,g,pan=0):
    t=a
    while t<b:put(t,shot(),g*R.uniform(.8,1.1),pan);t+=.09
def boomE(f=78):x=tt(.5);return np.sin(2*np.pi*f*x)*np.sin(np.pi*x/.5)**.6*np.exp(-x*5)   # an emu's drumming boom
def feather(d=1,r=14):
    y=np.zeros(int(d*SR));t=0
    while t<d-.15:q=step(.1,R.uniform(70,120));i=int(t*SR);y[i:i+len(q)]+=q*R.uniform(.5,1);t+=1/r*R.uniform(.7,1.3)
    return y
burst(.14,w('a1','to')-.15,.15)
x=w('a1','to');put(x,fade(bp(noise(e('a2')-x+.3),250,900),.3,.3),.05)
put(x+.35,boomE(),.5,-.2);put(x+.8,boomE(70),.45,.3);put(s('a2')+.72,boomE(84),.45);put(s('a2')+.36,step(.1,220),.25)
z=s('a4')-.1;put(s('a3')-.08,fade(feather(z-s('a3')+.05,22),.1,.15),.17);put(s('a3')-.08,fade(rumble(z-s('a3')),.2,.2),.05)
t=w('a3','are')
while t<z:put(t,fade(bp(noise(.13),1800,6000),.03,.06),.10,R.uniform(-.6,.4));t+=.17
for i in range(3):put(s('a4')-.08+.16+i*.22,step(.18,75),.6,(0,-.4,.4)[i]);put(s('a4')-.08+.16+i*.22,whoosh(.2),.06)
put(w('a4','two')+.08,clang(330,.5),.22,-.3);put(w('a4','two')+.34,clang(370,.5),.22,.3)
for i in range(46):put(w('a4','ten')+.25+R.uniform(0,1.0),clang(R.uniform(1700,3600),.25),.045,R.uniform(-.7,.7))
burst(s('a5')+.52,s('a6')-.12,.2,-.2);burst(s('a5')+.55,s('a6')-.12,.16,.3);put(s('a5')+.4,fade(feather(1.1,34),.1,.2),.28);put(s('a5')+.4,fade(rumble(1.1),.1,.3),.08)
burst(s('a6')-.05,w('a6','jams')-.2,.24);j=w('a6','jams')-.06;put(j-.08,clack(),.7);put(j-.02,clang(240,.4),.3);put(j,fade(hp(noise(1.0),2500),.05,.6),.05)
for k in range(3):put(j+.25+k*.42,clang(410,.25),.2)
put(j+.55,boomE(),.4,.4)
def engine(d,f=34):x=tt(d);p=np.cumsum(f*(1+.06*np.sin(2*np.pi*2.2*x)))/SR;return lp((p%1<.3)*1.-.3,380)*(1+.4*np.sin(2*np.pi*f/2*x))
put(s('a7')-.08,fade(engine(s('a8')-s('a7')),.15,.05),.22);put(s('a7')+.5,clang(200,.5),.42);put(s('a7')+.5,thunk(90),.6)
d=s('a9')-s('a8')-.05;put(s('a8')-.08,fade(engine(d,52),.05,.2),.24);put(s('a8')-.08,fade(feather(d,30),.1,.2),.32);put(s('a8')-.08,fade(bp(noise(d),500,1800),.3,.2),.03)
for q in(.55,.85):put(s('a8')+q,whoosh(.5,300,1800),.14,.3)
for k in range(10):put(w('a9','986')-.5+k*.08,clack(),.10)
put(w('a9','986')+.3,chime(1568,1),.05);put(s('a10')+.1,whoosh(.35),.08);put(s('a10')+.35,boomE(90),.45,.1)
d=s('a12')-s('a11')+.6;put(s('a11')-.08,fade(engine(d,36),.05,.9),.12);put(s('a12')-.05,fade(bp(noise(1.5),250,800),.2,.4),.05)
for k in range(4):put(s('a12')+.15+k*.3,boomE(72+k*5),.42,(-1)**k*.4)
put(s('a13')-.1,whoosh(.5,600,3000),.12);put(w('a13','coat')-.1,whoosh(.9,400,2400),.12);put(e('a13')+.43,chime(2349,1.2),.09)
import audio as _A
_i=slice(int((s('a5')-.15)*SR),int((w('a5','the')-.02)*SR));print('fx rms',np.sqrt((_A.fx[_i]**2).mean()));_A.fx[_i]*=.15;mus=gate(mus,[(s('a5')-.1,w('a5','the')-.04,.3)])
finish(mus,.048,.35)
