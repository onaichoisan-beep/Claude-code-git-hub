import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# after-hours cool jazz in G minor: vibraphone, upright bass, brushes, muted horn; drops out in mid air
VB,BS,PN,TP,ST,FL=0,1,2,3,4,5
for c,p,r in((VB,11,80),(BS,32,35),(PN,4,55),(TP,59,65),(ST,48,75),(FL,73,70),(9,40,45)):prog(c,p,r)
def cool(a,b,ch='Gm7 C9 Gm7 D7',u=.19,v=60,m='d5:2 f5 g5:2 bb5 a5:2 f5 d5:3 | c5:2 d5 f5:2 d5 bb4:3 r:3',c=VB,mv=74):
    back(a,b,ch,u,'walk',BS,None,v+6);t=a;i=0
    for x in ch.split()*8:
        if t>b-.2:break
        r=__import__('band').ch(x);[n(PN,t+u*1.33,58+(r[0]+q-10)%12,u*1.4,v-14) for q in r[1][1:]];t+=u*8
    rep_=int((b-a)/u)
    for i in range(rep_):
        n(9,a+i*u,51 if i%2==0 else 42,.08,40);
        if i%4==1:n(9,a+i*u+u*.66,51,.07,30)
    if m:mel(c,a,b,m,u*2/3,mv)
j=w('a1','jumped')-.35;cool(.02,j-.05);n(VB,j,91,.6,86);mel(VB,j,j+.9,'g6 f6 d6 c6 bb5 g5 f5 d5',.09,76,loop=False)
b=s('a2')-.05;back(b,s('a3')-.1,'Gm Eb',.2,'pad',BS,ST,54,c0=58);mel(TP,b,s('a3')-.1,'d5:3 c5 bb4:4',.2,66)
c=s('a3')-.05;cool(c,s('a4')-.1)
d=s('a4')-.05;h=w('a4','hands')-.2;cool(d,h,'Eb7 D7',.18,56,'bb5:2 g5 eb5:2 c#5 d5:3');n(BS,h,31,1.6,72);z=w('a4','bomb')
for i in range(int((s('a5')-.1-h)/.2)):n(9,h+i*.2,37,.05,34);n(VB,h+i*.2,62 if i%2 else 63,.15,46)
n(TP,z-.05,68,.8,70);n(ST,z-.05,55,1.2,56);n(ST,z-.05,61,1.2,54)
f=s('a5')-.05;cool(f,s('a6')-.1,'Gm7 A7',.15,64,'g5 bb5 d6:2 c#6 a5 g5:2')
g=s('a6')-.05;cool(g,s('a7')-.1,'Cm7 F7 Bb D7',.17,60,'g5:2 eb5 c5:2 eb5 f5:2 a5 c6:3 | d6:2 bb5 f5:2 d5 c5:3 f#5:3',TP,72)
k=s('a7')-.05;back(k,s('a8')-.1,'Gm Gm Ab G',.15,'ost',BS,ST,62,dr='shake');mel(FL,k,s('a8')-.1,'d5 r d5 r eb5 r d5:2',.15,64)
l=s('a8')-.05;x=s('a9')-.05
for i in range(int((x-l)/.16)):n(BS,l+i*.16,31+(i//8)%4,.14,60+i);n(ST,l+i*.16,55+(i//8)%4+(i%2)*3,.14,44+i)
n(VB,x,91,1.5,78);n(VB,x+.12,86,1.5,66)
o=s('a10')-.05;y=w('a10','nothing')-.1;cool(o,y,'Gm7 C9',.16,58);mel(TP,y,s('a11')-.05,'d5 c#5 c5:3',.18,66,loop=False)
p=s('a11')-.05;q=w('a11','finds')-.15;back(p,q-.05,'Bb Eb F',.17,'arp',BS,VB,58,c0=62);mel(FL,p,q-.05,'f5:2 g5 bb5:3 a5 g5:2 f5:3',.17,70);mel(VB,q,s('a12')-.1,'bb5 d6 f6 bb6:3 a6 f6',.12,82,loop=False)
r=s('a12')-.05;back(r,s('a13')-.1,'Gm Cm',.21,'pad',BS,ST,50,c0=58);mel(VB,r,s('a13')-.1,'g5:4 r:2 eb5:4 r:2',.21,62)
t=s('a13')-.05;cool(t,D-.95,'Gm7 C9 Gm7 D7',.18,60,None);mel(TP,w('a13','where'),D-.9,'d5 f5 g5:2 bb5:3',.17,76,loop=False)
for i,q_ in enumerate((55,58,62,65,69,72)):n(VB,D-.85+i*.05,q_+12,.8,70)
n(BS,D-.85,31,.8,74)
mus=gate(render_score(),[(x+1.0,o-.03,.25)])
put(0,plane(j,60),.10);put(j,wind(b-j,800),.20);put(b,rainy(c-b),.10);put(b+.5,thunder(1.6),.2);put(c,crowd(1.8,1,1300),.03);put(w('a3','buys')-.05,paper(.4),.3)
put(d,plane(f-d,70),.05);put(d+.35,ring(1900) if 0 else clack(),.12);put(h,paper(.4),.3)
put(w('a5','cash')-.15,thunk(100),.5)
for i in range(4):put(w('a5','four')-.1+i*.16,thunk(130+i*12),.35,(i-1.5)*.4)
put(g,jet(1.6),.16);feet(w('a6','lets')-.2,k-.1,.12,.14,220);put(k,plane(l-k,55),.12);put(l,rainy(x-l),.10);put(l,wind(x-l,600),.10);put(w('a8','opens')-.2,creak(1.2,90),.35);put(w('a8','opens')-.1,wind(x-w('a8','opens'),900),.18);put(w('a8','stairs')+.2,clang(300,.6),.3)
put(x,wind(o-x+.2,1100),.32);put(x,whoosh(.7),.25);rep(o,p-.1,.35,lambda:paper(.35),.10,.6)
rep(p,q,.32,lambda:fade(bp(noise(.2),500,3500),.03,.1),.3);put(p,waves(r-p),.06);put(q,chime(2093,.9),.14);put(r,bird(2300),.07,.5);put(r+1.2,bird(1900),.06,-.5);put(w('a13','where')-.05,whoosh(.6,300,1500),.2)
finish(mus,.05,.4)
