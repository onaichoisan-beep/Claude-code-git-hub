import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# 1982 synth-pop in E major: octave bass, gated drums, bright brass lead, airy pad for three miles up, blackout stop
BA,LD,PD,AR,BE,SG=0,1,2,3,4,5
for c,p,r in((BA,38,20),(LD,62,55),(PD,89,75),(AR,81,55),(BE,98,75),(SG,80,55),(9,24,45)):prog(c,p,r)
L1='e5:3 e5 f#5:2 g#5:2 b5:3 a5 g#5:2 f#5:2 | e5:3 e5 f#5:2 g#5:2 c#6:4 b5:4'
def pop_(a,b,ch='E B C#m A',u=.128,v=78,m=L1,mv=84):
    back(a,b,ch,u,'ost',BA,PD,v,c0=64);back(a,b,ch,u,'tick',None,None,v,dr='rock')
    if m:mel(LD,a,b,m,u,mv)
k=w('a1','16000')-.05
pop_(.02,k);hit(k,'E',(LD,BA),.5,96);pop_(k+.62,s('a2')-.1,'A B',m=None)
back(s('a2')-.05,s('a3')-.1,'C#m A E B',.17,'arp',BA,AR,58,c0=69);mel(BE,s('a2')-.05,s('a3')-.1,'g#5:4 e5:2 f#5:2 a5:4 g#5:4',.17,60)
a=s('a3')-.05;back(a,s('a4')-.1,'E A B',.13,'ost',BA,PD,72,c0=64)
for i in range(16):n(BE,a+i*(s('a4')-a-.6)/16,64+(0,2,4,7,9,12,14,16,19,21,24,26,28,31,33,36)[i],.3,64+i)
back(s('a4')-.05,s('a5')-.1,'A E F#m B',.15,'stab',BA,AR,64,dr='brush')
for x in('sandwiches','drinks','pellet'):n(BE,w('a4',x)-.04,88,.4,84)
b=s('a5')-.05;back(b,s('a6')-.1,'E B A B',.14,'oom',BA,AR,60);mel(SG,b,s('a6')-.1,'b4 c#5 e5 f#5 g#5 f#5 e5 c#5',.14,62)
c=s('a6')-.05;x=w('a6','snaps')-.05
for i in range(8):n(AR,c+i*.09,59+i,.1,60+i*4)
q=s('a7')-.05;pop_(q,s('a8')-.1,'E A B C#m',.11,90,'e5 g#5 b5 e6 b5 g#5 e5 b4 a4 c#5 e5 a5 e5 c#5 a4 e4',.0+92)
f=s('a8')-.05;back(f,s('a9')-.1,'C#mM7' if 0 else 'C#m A',.2,'pad',BA,PD,60,c0=69);mel(BE,f,s('a9')-.1,'g#6 r e6 r b5 r c#6 r a6 r e6 r',.2,54)
g=s('a9')-.05;back(g,s('a10')-.1,'A B',.14,'stab',BA,AR,68,dr='rock');mel(LD,w('a9','see')-.05,s('a10')-.1,'c#6 b5 a5 g#5 b5:4',.14,78)
h=s('a10')-.05;dr_=w('a10','drops')-.05;back(h,dr_-.05,'E A',.135,'oom',BA,AR,64,dr='tick')
for i in range(4):n(BE,w('a10','pops')-.05+i*.36,76+i*3,.2,84)
for i in range(14):n(SG,dr_+i*.075,90-i*2,.1,80-i*3)
m=s('a11')-.05;po=w('a11','power')+.2;back(m,po,'C#m G#m A',.15,'ost',BA,PD,66,dr='tick');hit(po,'B7',(LD,BA,PD),.4,98)
n(PD,po+.7,40,1.6,50)
y=s('a12')-.05;back(y,s('a13')-.12,'E A F#m B',.14,'stab',BA,AR,64,dr='rock');n(BE,w('a12','1500')-.05,64,.5,90);n(BE,w('a12','1500')+.08,63,.5,86)
z=s('a13')-.05;pop_(z,D-.75,'A B E C#m',.128,80);hit(D-.7,'E',(LD,BA,PD),.65,96)
mus=gate(render_score(),[(x,x+.28,.0),(dr_+1.05,m-.03,.1),(po+.42,y-.03,.25)])
put(0,wind(s('a2'),600),.10);put(a,whoosh(.5),.12);rep(a+.2,s('a4')-.7,.24,lambda:squeak(700),.12,.4)
for x_ in('sandwiches','drinks'):put(w('a4',x_)-.05,plink(900,.15),.2)
put(w('a4','pellet'),clack(),.4);put(b+.1,wind(s('a6')-b,500),.05)
put(c,creak(x-c,170),.25);put(x,shot(),.55);put(x+.05,whoosh(1.1,300,3000),.5);put(q,wind(s('a8')-q,900),.22);put(q+.2,crowd(1.0),.05);put(f,wind(s('a9')-f,650),.17)
put(w('a8','airport')-.6,jet(2.0,.3,1),.16);put(g,jet(s('a10')-g),.07);put(w('a9','see')-.1,gasp(),.14)
for i in range(4):put(w('a10','pops')-.02+i*.36,shot(.14),.4,(i-1.5)*.3)
put(dr_,fade(vox(1300,350,1.1,.1,300,3000),.05,.2),.09);put(m,wind(po-m,500),.12);put(po,zap(.8),.6);put(po,boom(1.0,70,4),.5);put(po+.35,zap(.4),.3);put(po+.5,eng(.9,60,12),.12)
put(w('a12','1500')-.03,clang(1900,.4),.2);put(z,wind(D-z,550),.09)
finish(mus,.05,.35)
