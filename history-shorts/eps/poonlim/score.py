import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# slow sea-song in A minor for bandoneon and low strings, ukulele and shaker when he starts fishing, lifts into A major at the shore
BN,ST,UK,CB,WH,VB,HN=0,1,2,3,4,5,6
for c,p,r in((BN,23,65),(ST,48,75),(UK,24,45),(CB,43,60),(WH,78,75),(VB,11,75),(HN,60,75),(9,0,40)):prog(c,p,r)
S1='a4:2 c5 e5:3 | d5:2 c5 b4:3 | c5:2 b4 a4:2 g4 | a4:6'
def sea_(a,b,u=.17,ch='Am G F E7',v=58,m=S1,c=BN,mv=78,tr=0):
    back(a,b,ch,u,'waltz',CB,UK,v,per=6,c0=60)
    if m:mel(c,a,b,m,u,mv,tr=tr)
sea_(.02,s('a2')-.1);n(ST,.02,57,3,46);n(ST,.02,64,3,42)
t=w('a2','torpedo')+.36;back(s('a2')-.05,t-.3,'Am F',.2,'pad',CB,ST,54)
for i in range(8):n(CB,w('a2','a')-.5+i*.13,45+(i%2),.12,60+i*4)
hit(t,'Am',(ST,CB,HN),1.0,100)
a=s('a3')-.05;back(a,s('a4')-.1,'Am Em',.24,'pad',CB,ST,52,c0=57);mel(WH,a+.3,s('a4')-.1,'e5:3 c5 a4:6',.24,62,loop=False)
b=s('a4')-.05;sea_(b,w('a4','runs')-.1,.18,v=52);n(BN,w('a4','runs')-.05,56,.9,66);n(BN,w('a4','runs')-.05,59,.9,60)
F1='e5 a5 e5 c5 e5 a5 | g5 e5 d5 e5 d5 c5 | a4 c5 d5 e5 g5 e5 | d5 c5 b4 a4:3'
c=s('a5')-.05;back(c,s('a7')-.1,'Am C G Am',.13,'oom',CB,UK,66,c0=64,dr='shake',DRv=44);mel(BN,c,s('a7')-.1,F1,.13,82)
d=s('a7')-.05;g=w('a7','shark')-.2;back(d,g-.05,'Am',.13,'tick',CB,None,64);
i=0;q=g
while q<s('a8')-.15:
    n(CB,q,(45,46,45,48)[i%4],.1,84);n(ST,q,(57,58,57,60)[i%4],.1,72);i+=1;q+=.11
mel(BN,g,s('a8')-.15,'a5 g#5 a5 b5 c6 b5 a5 e5',.11,88)
h=s('a8')-.05;p=w('a8','past')-.1;back(h,p-.05,'C G',.13,'oom',CB,UK,70,c0=64);mel(BN,h,p-.05,'g5 c6 e6 c6 d6 b5 g5 b5',.13,86);mel(BN,p+.1,s('a9')-.15,'e5:2 d#5:2 d5:4',.2,60,loop=False)
j=s('a9')-.05;back(j,s('a10')-.1,'Am Em F C',.2,'arp',CB,VB,50,c0=69);mel(WH,j,s('a10')-.1,'c5:4 b4:4 a4:4 g4:4',.2,56)
k=w('a10','land')-.1;back(s('a10')-.05,k-.05,'F G',.17,'pad',CB,ST,58);hit(k,'A',(HN,ST,CB),.9,90)
l=s('a11')-.05;M1='e5:2 a5 c#6:3 | b5:2 a5 g#5:3 | f#5:2 a5 e5:2 c#5 | b4:2 d5 c#5:3'
sea_(l,s('a12')-.1,.15,'A E F#m D',70,M1,BN,88);mel(HN,l,s('a12')-.1,'a3:6 g#3:6 f#3:6 d4:6',.15,66)
m=s('a12')-.05;sea_(m,s('a13')-.1,.14,'D A',66,M1,BN,80);n(VB,w('a12','world')-.05,81,.6,80);n(VB,w('a12','world')+.08,85,.8,80)
z=s('a13')-.05;back(z,D-.7,'D A E A',.2,'pad',CB,ST,54,per=6,c0=62);mel(BN,z,D-.7,M1,.2,62);n(ST,D-.7,69,.7,50);n(CB,D-.7,45,.7,54)
mus=gate(render_score(),[(w('a4','runs')+.9,s('a5')-.1,.3)])
put(0,waves(s('a2')),.16);put(s('a2')-.05,waves(t-s('a2')),.10);put(t,boom(2,46,2),.95);bang(t,.5);put(a-.2,waves(b-a+.2),.16)
put(b,waves(c-b),.09);put(w('a4','runs')-.05,clack(),.35);put(w('a4','runs')+.15,clack(),.25);put(c,waves(s('a6')-c),.07);put(w('a5','bends')-.05,creak(.5,300),.18)
put(s('a6')-.05,rainy(d-s('a6')),.12);put(s('a6'),thunder(1.8),.18);rep(g,h-.1,.24,lambda:splash(.6),.45,.5);put(g,vox(180,120,.5,.5,150,1600,.1),.25)
put(h,waves(j-h),.10);put(h+.1,horn(98,1.5),.26);put(j,waves(l-j),.09);put(w('a10','land')-.05,gullc(),.12,.4);put(l,waves(m-l),.10);put(l+.3,gullc(),.07,-.4)
feet(w('a11','walks')-.05,m-.1,.36,.2);put(m,crowd(1.6),.05);put(z,waves(D-z),.14)
finish(mus,.05,.55)
