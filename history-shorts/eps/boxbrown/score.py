import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# solo cello and guitar in D minor, heartbeat drum inside the box, travelling ostinato, then an original hymn in F for choir and piano
CE,GT,CH,PN,DB,VI=0,1,2,3,4,5
for c,p,r in((CE,42,75),(GT,24,55),(CH,52,85),(PN,0,65),(DB,43,60),(VI,48,75),(9,48,60)):prog(c,p,r)
mel(CE,.02,s('a2')-.15,'d3:3 a3 g3:2 f3:2 e3:2 a3:4 d4:6',.24,82,loop=False);back(.02,s('a2')-.15,'Dm Gm A7 Dm',.24,'arp',DB,GT,54,c0=57)
back(s('a2')-.05,s('a3')-.1,'Dm Bb Gm A7',.23,'arp',DB,GT,54,c0=57);mel(CE,s('a2')-.05,s('a3')-.1,'f3:4 g3:2 a3:2 bb3:4 a3:4',.23,64)
back(s('a3')-.05,s('a4')-.15,'Bb Gm A7 Dm',.27,'pad',DB,VI,56,c0=57);mel(CE,s('a3')-.05,s('a4')-.15,'d4:3 c4 bb3:4 g3:3 bb3 d4:4 c#4:4 a3:4',.27,84)
back(s('a4')-.05,s('a5')-.1,'Dm Dm Gm A7',.18,'tick',DB,None,60);mel(GT,s('a4')-.05,s('a5')-.1,'d4 f4 a4 f4 e4 a4 c#5 a4',.18,58)
back(s('a5')-.05,s('a6')-.1,'Dm Bb F C',.2,'arp',DB,GT,54,c0=60)
k=w('a6','nobody')-.1
back(s('a6')-.05,k,'F C',.16,'oom',DB,GT,60,c0=60);[n(DB,k+i*.07,45-i,.15,66) for i in range(8)]
t=k+.6
while t<s('a9')-.1:
    n(9,t,41,.1,72);n(9,t+.2,41,.1,54);t+=.86
for q,L in((s('a7')-.05,s('a8')-s('a7')),(s('a8'),s('a9')-s('a8')-.1)):
    for p in(38,45,50,51 if q<s('a8')-.1 else 53):n(VI,q,p,L,50)
mel(CE,s('a7'),s('a8'),'d3:4 eb3:4 d3:8',.24,60,loop=False)
z=s('a9')-.05;back(z,s('a10')-.1,'Dm Dm Bb C',.115,'ost',DB,VI,72,dr='snr',DRv=46);mel(CE,z,s('a10')-.1,'d4:2 e4 f4 g4:2 f4 e4 d4:2 bb3:2 c4:4',.115,82)
mel(PN,s('a10')-.05,s('a10')+1.4,'a4:4 c#5:4',.22,46,loop=False);n(VI,w('a10','right')-.3,57,2,50);n(VI,w('a10','right')-.3,61,2,50)
n(PN,s('a11'),65,1.2,62);n(PN,s('a11')+.05,69,1.2,58);n(PN,s('a11')+.3,72,1.4,62)
u=.2;H1='f4:3 g4 a4:4 c5:3 a4 g4:4 a4:2 c5:2 d5:3 c5 c5:8'
a=s('a12')-.05;back(a,s('a13')-.1,'F C Dm Bb F C',u,'pad',DB,CH,58,c0=62);mel(PN,a,s('a13')-.1,H1,u,74);mel(CE,w('a12','stands'),s('a13')-.1,H1,u,66,tr=-12)
b=s('a13')-.1;back(b,D-1.0,'F Bb F C',.17,'pad',DB,CH,86,c0=65);mel(CH,b,D-1.0,'c5:2 d5:2 f5:4 d5:2 c5:2 a4:4',.17,100);mel(PN,b,D-1.0,'f4 a4 c5 f5 a5 f5 c5 a4',.17,68)
for q in range(4):n(9,b+.34+q*.68,39,.1,56)
hit(D-.95,'F',(CH,VI,DB),.95,88,False);n(PN,D-.95,77,.9,80)
mus=gate(render_score(),[(w('a10','knocks')+.5,w('a10','right')-.35,.35),(e('a11'),s('a12')-.1,.2)])
g=w('a1','freedom');put(g+.18,thunk(100),.7);put(g-.3,creak(.5,140),.15)
feet(s('a2'),s('a3')-.1,.4,.18);v=w('a3','sold')-.7;put(v,fade(rumble(s('a4')-v,60,400),.1,.3),.12);feet(v,s('a4')-.2,.24,.22,170)
put(w('a4','so'),thunk(120),.35);put(w('a4','climbs')+.4,creak(.7,150),.2);put(s('a5')+.1,thunk(90),.5);put(w('a5','water'),clack(),.25)
put(k+.45,thunk(70),.9);put(k+.5,clack(),.4);put(k,whoosh(.5),.25)
put(s('a7'),fade(rumble(s('a9')-s('a7'),50,300),.2,.3),.08)
for q in range(9):put(s('a8')+q*.36,step(.1,90),.2,-.6+q*.15)
put(z,fade(rumble(.9,60,400),.05,.2),.2);feet(z,z+.8,.12,.3,190);y=w('a9','train');put(y-.05,whistle(),.25);rep(y,y+1.0,.17,lambda:fade(bp(noise(.12),300,3000),.005,.09),.35);put(w('a9','steamboat'),horn(95,1.4),.28);put(w('a9','steamboat'),waves(1.8),.12)
for q in range(3):put(w('a10','knocks')-.05+q*.2,thunk(180),.6)
put(w('a12','opens')-.1,creak(.6,170),.3);put(w('a12','opens')+.35,thunk(110),.5);put(w('a12','stands'),crowd(1.2,1,1800),.03)
finish(mus,.05,.5)
