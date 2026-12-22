import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# creeping pizzicato + bassoon in C minor; hold; then the wave as low brass, timpani and running strings
PIZ,BSN,LOW,BRS,CEL,TIM,DR,CLA=0,1,2,3,4,5,9,6
for c,p,r in((PIZ,45,60),(BSN,70,60),(LOW,48,80),(BRS,61,70),(CEL,42,90),(TIM,47,80),(DR,48,70),(CLA,71,70)):prog(c,p,r)
def chase(a,b,ch,u=.145,v=84,up=0):
    t=a;i=0
    while t<b-.03:
        r=ch[(i//8)%len(ch)];q=(0,7,12,7,15,12,7,12)[i%8];n(LOW,t,r+q+up,u*.9,v+(12 if i%4==0 else 0));
        if i%8==0:n(TIM,t,r-(12 if r>47 else 0),.5,v+8);n(BRS,t,r,u*7,v-14);n(BRS,t,r+7,u*7,v-18)
        if i%8==6:n(TIM,t,r-(12 if r>47 else 0),.3,v-10)
        if i%4==2:n(DR,t,38,.1,v-26)
        t+=u;i+=1
def creep(a,b,ch,u=.34,v=66,mel=True):
    t=a;i=0
    while t<b-.05:
        r=ch[(i//4)%len(ch)];n(PIZ,t,r-12 if i%4==0 else r+(None,7,12,7)[i%4],.2,v+(8 if i%4==0 else 0));
        if mel and i%2:n(PIZ,t+u/2,r+15,.15,v-18)
        t+=u;i+=1
chase(.05,s('a2')-.1,[48,48,51,46],.145,80);z=s('a2')-.05
n(LOW,z,36,1.2,70);n(LOW,z,37,1.2,56);chase(z+.0,s('a3')-.12,[48],.145,54)
for i,p in enumerate((60,63,67,72)):n(PIZ,s('a3')+.08+i*.13,p,.2,74)
n(BSN,w('a3','syrup')+.1,48,.7,76)
a=s('a4')-.1;creep(a,s('a5')-.1,[48,51,44,43]);seq(BSN,a+.1,[(55,1),(51,.5),(48,.5),(56,1),(55,1),(53,.5),(51,.5),(50,1),(48,1.5),(None,.5),(55,1),(56,.5),(55,.5),(51,1)],.34,64,.85)
a=s('a5')-.08;creep(a,s('a7')-.1,[41,48,43],.34,62);seq(CLA,a+.1,[(68,.5),(67,.5),(65,.5),(63,.5),(62,1),(None,.5),(67,.5),(66,.5),(65,.5)],.34,56,.8)
n(BSN,s('a7'),43,.4,70);n(BSN,s('a7')+.5,42,.9,66)
a=s('a8')-.05;creep(a,s('a9')-.3,[48,53,51,43],.31,68);seq(CLA,a+.1,[(72,.5),(75,.5),(74,.5),(72,.5),(79,1),(75,1),(77,.5),(75,.5),(74,1),(72,.5),(71,.5),(72,2)],.31,64,.75)
# pressure
a=s('a9')-.05;z=w('a9','burst')-.06
t=a;d=.30
while t<z-.1:n(TIM,t,36,.3,46+40*(t-a)/(z-a));t+=d;d=max(.085,d*.9)
for i in range(12):n(LOW,a+i*(z-a)/12,60+i,(z-a)/10,34+i*5)
x=z+.02
for p in(24,36,43,48,51):n(BRS,x+.45,p+12,1.2,104)
for p in(36,48):n(TIM,x+.45,p,1.4,112)
n(DR,x+.45,49,2,104);n(DR,x+.45,36,.4,110)
a=s('a10')-.1;m=s('a11')-.1;chase(a,m,[48,51,53,50],.14,92);seq(BRS,a+.1,[(60,2),(63,1),(62,1),(67,2),(65,1),(63,1),(62,2),(60,2)],.38,94)
chase(m,s('a12')-.35,[53,55,56,55],.13,98,0);seq(BRS,m,[(72,2),(75,1),(74,1),(79,3),(80,1.5),(79,3)],.24,98)
n(DR,s('a12')-.33,49,1.5,96);n(TIM,s('a12')-.33,36,1.5,100)
seq(CEL,s('a12')-.02,[(60,1),(58,.7),(55,1.4),(56,.7),(51,1.4)],.45,66,1.1);n(LOW,s('a12'),44,2.2,34);n(LOW,s('a12'),51,2.2,30)
a=s('a13')-.05;creep(a,s('a14')-.1,[48,44],.31,66);n(TIM,s('a14')-.02,43,.8,80);n(BRS,s('a14')-.02,43,.5,72);creep(s('a14')+.3,s('a15')-.1,[43,48],.31,64);seq(BSN,s('a14')+.3,[(50,.7),(51,.7),(55,1.4)],.34,64)
creep(s('a15')-.03,s('a16')-.1,[48,50],.24,58,False)
a=s('a16')-.06;chase(a,D-.72,[48,51,53,56],.125,96);seq(BRS,a,[(60,1),(63,1),(67,1),(72,2.4)],.42,98)
n(TIM,D-.62,36,.6,120);n(DR,D-.62,36,.5,120)
mus=render_score();mus=gate(mus,[(z-.1,z,.0),(s('a12')-.12,s('a12')-.02,.3)])
# ---- sound ----
def scream(d=.9,f=700):
    x=tt(d);g=f*(1+.25*np.sin(np.pi*x/d)+.02*np.sin(2*np.pi*6*x));p=np.cumsum(g)/SR;y=(p%1-.5);return bp(y,500,3200)*np.sin(np.pi*x/d)**.5
def goo(d,lo=60,hi=700):
    y=bp(noise(d),lo,hi)*(1+.5*np.sin(2*np.pi*3.1*tt(d)));
    for _ in range(int(d*9)):
        q=plink(R.uniform(110,330),.25)*.8;i=int(R.uniform(0,max(.01,d-.3))*SR);y[i:i+len(q)]+=q[:len(y)-i]
    return y
def feet(d,r=16):
    y=np.zeros(int(d*SR));t=0
    while t<d-.15:q=step(.1,R.uniform(80,130));i=int(t*SR);y[i:i+len(q)]+=q*R.uniform(.4,1);t+=1/r*R.uniform(.7,1.3)
    return y
def wavefx(a,b,g=1):
    d=b-a;put(a,fade(rumble(d,28,140),.12,.12),.12*g);put(a,fade(goo(d),.1,.12),.16*g);put(a,fade(bp(noise(d),700,3000),.2,.12),.02*g)
wavefx(0,s('a3')-.1);put(.02,fade(feet(s('a2')),.05,.1),.22)
for k in range(7):put(.15+k*.55,scream(R.uniform(.6,1),R.uniform(560,980)),.055,R.uniform(-.7,.7))
put(s('a3')-.02,fade(goo(1.05,120,900),.05,.2),.30);put(s('a3')-.05,chime(1319,1),.05)
put(s('a4'),fade(bp(noise(s('a7')-s('a4')),200,900),.4,.3),.018)
put(w('a4','fifty')-.05,thunk(80),.6);put(w('a4','over')-.05,whoosh(.6,200,1500),.14);put(w('a4','over')+.1,clang(140,1.5),.18)
for k in range(5):put(w('a5','leaked')-.35+k*.27,plink(R.uniform(220,420),.3),.36,R.uniform(-.4,.4))
put(s('a7')+.75+.05,chime(1568,1.2),.09);put(s('a7')+.75,chime(2093,1.2),.07)
t=s('a8')
while t<w('a8','nobody')-.2:put(t,fade(bp(noise(.42),900,4200),.12,.15),.10,.3*np.sin(t*6));t+=.52
put(s('a9')-.42,plink(300,.3),.45);
for k,q in enumerate((.55,.8,1.0,1.12,1.22,1.3,1.38,1.45,1.5)):
    b=w('a9','burst')-s('a9');put(s('a9')-.02+q*b/1.62,clang(R.uniform(500,900),.35),.30,(-1)**k*.4);put(s('a9')-.02+q*b/1.62,shot(.2),.22)
put(s('a9')-.05,creak(w('a9','burst')-s('a9'),62),.5);put(z-.02,boom(1.2,44,3),.3);put(z,clang(110,1.0),.12);put(z+.5,boom(2.2,44,2.2),1.0);put(z+.5,clang(95,1.6),.35);wavefx(z+.45,s('a12')-.3,1.25)
put(s('a10'),fade(feet(s('a12')-s('a10')-.3,14),.1,.1),.2)
for k in range(9):put(s('a10')+k*.72,scream(R.uniform(.5,1),R.uniform(560,1000)),.05,R.uniform(-.7,.7))
put(w('a10','moving')+.1,clang(180,.4),.2);put(w('a10','moving')+.5,thunk(110),.6);put(w('a10','moving')+1.0,thunk(95),.6)
put(s('a12')-.33,fade(bp(noise(2.4),200,700),.3,.6),.04)
for k in range(4):put(s('a12')+.1+k*.45,fade(goo(.3,80,600),.05,.12),.18)
put(s('a13')-.12,thunk(300),.7);put(s('a13')+.05,thunk(290),.5);put(s('a14')+.05,clang(260,.9),.3)
for k in range(3):put(s('a15')+k*.32,fade(bp(noise(.32),900,4200),.1,.12),.11,(-1)**k*.3)
wavefx(s('a16')-.08,D-.55,1.5);put(D-.66,boom(.9,48,5),.8)
finish(mus,.05,.3)
