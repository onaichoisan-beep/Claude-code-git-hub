import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# mock-Classical overture in C: strings, bassoon, oboe, timpani; pompous march, then a rabbit gallop
S1,CB,BN,OB,HN,HC,PZ,TP=0,1,2,3,4,5,6,7
for c,p,r in((S1,48,60),(CB,43,45),(BN,70,50),(OB,68,60),(HN,60,65),(HC,6,45),(PZ,45,45),(TP,47,55),(9,48,50)):prog(c,p,r)
MA='g4:2 c5:3 c5 c5:2 | e5:3 d5 c5:2 g4:2 | f5:3 e5 d5:2 b4:2 | c5:4 r:4'
GA='c5 e5 g5 e5 c6 g5 e5 g5 | b4 d5 g5 d5 b5 g5 f5 d5 | c5 e5 g5 c6 e6 c6 g5 e5 | d5 f5 b5 f5 g5 d5 b4 g4'
def mar(a,b,ch='C C G7 C',u=.14,v=70,c=HN,m=MA,mv=86):back(a,b,ch,u,'march',CB,S1,v,c0=60);m and mel(c,a,b,m,u,mv)
def gal(a,b,ch='C G7 C G7',u=.085,v=74,tr=0,mv=90):back(a,b,ch,u,'oom',CB,PZ,v,c0=60);mel(S1,a,b,GA,u,mv,tr=tr);
k=w('a1','then')-.1;mar(.02,k-.05,u=.125);gal(k,s('a2')-.1)
b=s('a2')-.05;z=w('a2','celebrate')-.2;back(b,z-.05,'F C G7 C',.16,'oom',CB,HC,60,c0=62);mel(OB,b,z-.05,'a5:3 g5 f5 e5 f5:2 | g5:3 f5 e5 d5 e5:2 | d5 e5 f5 g5 a5 b5 c6 d6',.13,74);hit(z,'C',(S1,HN,CB),.3,90);mel(HN,z+.35,s('a3')-.05,'g4 c5 e5 g5:3 e5 g5',.12,86,loop=False)
c=s('a3')-.05;mel(BN,c,s('a4')-.1,'c3:2 e3 g3 c4:2 g3:2 | d3 f3 g3 b3 g3:2 d3:2 | e3 g3 c4 e4 d4 b3 g3:2',.13,82);back(c,s('a4')-.1,'C G7 C',.13,'tick',CB,PZ,58)
d=s('a4')-.05;h=w('a4','lifts')-.1;mar(d,h,'C G7',.12,64,HN);roll(h,s('a5')-.1,48,24,80,.05)
f=s('a5')-.05;n(PZ,f+.1,60,.2,70);mel(BN,f+.4,s('a6')-.15,'c3 r e3 r d#3 r',.17,68,loop=False)
g=s('a6')-.08;hit(g,'G7',(S1,HN,CB),.25,98);gal(g+.3,s('a7')-.1,'C G7',.08,82,mv=96)
l=s('a7')-.05;y=w('a7','then')-.1;back(l,y-.05,'F C G7',.13,'oom',CB,PZ,60);mel(OB,l,y-.05,'c6 a5 f5 a5 g5 e5 c5 e5 | d5 f5 b4 d5 c5:4',.12,76);gal(y,s('a8')-.1,'Am E7 Am E7',.085,76,tr=-3)
o=s('a8')-.05;gal(o,s('a9')-.1,'Dm A7 Dm G7',.078,80,tr=2,mv=94);mel(HN,o,s('a9')-.1,'d4:4 a4:4 f4:4 g4:4',.078,86)
p=s('a9')-.05;gal(p,s('a10')-.35,'C G7 C C7',.075,84,tr=5,mv=96);hit(s('a10')-.3,'F',(S1,CB,HN),.15,92,False)
q=s('a10')-.05;back(q,s('a11')-.1,'Am Dm E7 Am',.17,'oom',CB,HC,56,c0=60);mel(BN,q,s('a11')-.1,'a2:2 c3 e3 a3:2 g#3:2 f3 d3 f3 e3 b2:2 e3:2',.17,76)
r=s('a11')-.05;x=w('a11','hungry')-.1;back(r,x,'C G7',.18,'arp',CB,PZ,52,c0=62);mel(OB,r,x,'e5:2 g5:2 f5:2 d5:2',.18,70);mel(OB,x,s('a12')-.1,'g5 e5 c5:3',.16,78,loop=False)
t=s('a12')-.05;back(t,s('a13')-.1,'F C',.2,'pad',CB,S1,54,c0=62);mel(HC,t,s('a13')-.1,'a5 c6 f5 a5 g5 e5 c5:2',.17,72)
v_=s('a13')-.05;mar(v_,D-.8,'C G7 C',.13,62,BN,'c3:2 e3:3 e3 e3:2 | d3:2 f3:3 e3 d3:2',80);hit(D-.75,'G7',(S1,CB),.15,84,False);hit(D-.45,'C',(S1,CB,HN),.42,98)
for tt_ in(.02,k,g,D-.45):n(TP,tt_,48,.4,92)
mus=gate(render_score(),[(f+.02,f+.38,.4)])
hp=lambda:fade(bp(noise(.05),120,900),.004,.03)
for a,b_,st,gn in((k,b,.045,.5),(g,l,.03,.8),(y,q,.03,.6),(w('a4','open')+.3,h,.07,.3)):rep(a,b_-.1,st,hp,gn,.8)
rep(c,d-.1,.4,lambda:squeak(2600),.06,.7);rep(y,q,.3,lambda:squeak(2900),.05,.8)
put(k,vox(300,220,.25,.9,300,2400),.22);rep(b+.1,z,.3,lambda:paper(.2),.12);put(z,crowd(1.2),.10);put(z+.1,clink() if 'clink' in globals() else plink(1900),.2)
put(w('a4','open')-.1,creak(.5,120),.35);put(w('a4','open')+.15,thunk(110),.4);put(h,clack(),.4);put(f,bird(2600),.08,.4);put(g,rumble(l-g,40,160),.35)
put(l,laugh(),.22);put(l+.5,laugh(),.14,.5);put(o,crowd(1.6,1,1500),.08);rep(o,p-.1,.23,lambda:whoosh(.18,500,2500),.22,.6)
feet(p,p+1.4,.13,.3,170);put(w('a9','follow')-.1,creak(.5,100),.3);put(p+.5,neigh(),.12,-.5);put(x,rustle() if 'rustle' in globals() else clack(),.12);rep(x,t-.1,.11,lambda:clack(),.13,.4);put(t+.1,plink(1600),.25);put(v_+1.0,laugh(),.08)
finish(mus,.05,.35)
