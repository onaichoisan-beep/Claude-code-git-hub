import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# scout-camp march in Bb: bassoon, pizzicato, piccolo, field snare; big horns when the sky fills up
BN,PZ,PC,HN,TU,GL,ST=0,1,2,3,4,5,6
for c,p,r in((BN,70,45),(PZ,45,55),(PC,72,60),(HN,60,65),(TU,58,40),(GL,9,60),(ST,48,65),(9,48,45)):prog(c,p,r)
M1='f5:1 bb5:2 bb5 c6 d6:2 bb5:1 c6:2 a5 f5:2 r:2 | f5 bb5:2 bb5 c6 d6:2 eb6 d6 c6 bb5 a5 bb5:3 r'
u=.135
o=w('a1','out')-.05
back(.02,o,'Bb F7 Eb F7',u,'march',TU,PZ,70,dr='snr');mel(PC,.02,o,M1,u,82)
hit(o,'Bb',(HN,TU),.9,96);mel(HN,o,s('a2')-.15,'bb3:3 f4 bb4:3 d5 f5:6',.12,88,loop=False)
back(s('a2')-.05,s('a3')-.1,'Gm C7 F Bb',.16,'oom',PZ,PZ,64,lo=43);mel(BN,s('a2')-.05,s('a3')-.1,'g3 r bb3 r d4 c4 bb3 g3 e3 r g3 r c4 bb3 g3 e3 f3:2 a3:2 c4:2 a3:2 bb3:4 r:4',.16,82)
mel(HN,s('a3')-.05,s('a4')-.1,'d4:4 f4:4 bb4:8 a4:4 f4:4 g4:8',.15,68);back(s('a3')-.05,s('a4')-.1,'Bb Gm Eb F',.15,'pad',ST,ST,46)
t=s('a4')-.05;back(t,s('a5')-.1,'Gm D7',.105,'oom',PZ,PZ,72,lo=43);mel(PC,t,s('a5')-.1,'g5 d6 g5 d6 f#5 c6 f#5 c6',.105,72)
p=w('a5','parachutes')-.1
mel(BN,s('a5')-.05,p,'bb3:2 a3:2 g3:2 f3:2 eb3:2 f3:2',.18,64);
for i,q in enumerate((70,74,77,82,86)):n(GL,p+i*.06,q,.5,80)
back(p+.35,s('a6')-.1,'Eb F7',.135,'march',TU,PZ,60)
k=w('a6','pops')-.06
back(s('a6')-.05,k,'Bb Eb Bb F7',.15,'oom',PZ,PZ,62,lo=43);mel(BN,s('a6')-.05,k,'d4 bb3 f3 bb3 eb4 bb3 g3 bb3 d4 f4 d4 bb3 a3 c4 eb4 c4',.15,72)
n(PC,k,89,.2,90);mel(PC,k+.3,s('a7')-.1,'f5 a5 c6 bb5:3',.12,80,loop=False)
back(s('a7')-.05,s('a8')-.1,'Bb Eb',.14,'march',TU,PZ,64,dr='snr',DRv=48);mel(HN,s('a7')-.05,s('a8')-.1,'bb3 bb3 d4:2 f4:2 d4 f4 bb4:4 g4:4',.14,84)
for i in range(3):
    a=w('a8',(3,5,7)[i])-.06;b=(w('a8',(5,7)[i])-.1) if i<2 else s('a9')-.15
    mel(PC,a,b,'f6 eb6 d6 c6 bb5 a5 g5 f5',.055,70,loop=False);n(TU,a+.5 if a+.5<b else b-.05,34+i,.2,90)
back(s('a9')-.05,s('a10')-.1,'Gm C7 F7',.17,'oom',PZ,PZ,56,lo=43);mel(BN,s('a9')-.05,s('a10')-.1,'d4:2 c4:2 bb3:2 a3:2 g3:2 bb3:2 a3:2 f3:2',.17,76)
back(s('a10')-.05,s('a11')-.1,'Bb Gm Eb F',.13,'ost',TU,ST,74,dr='snr');mel(HN,s('a10')-.05,s('a11')-.1,'f4:2 bb4:4 c5:2 d5:4 bb4:2 g4:2 eb5:4 d5:2 c5:2 f5:8',.13,94);mel(PC,s('a10')-.05,s('a11')-.1,'bb5 d6 f6 d6 bb5 d6 g5 bb5 d6 bb5 g5 bb5 eb6 g5 bb5 g5 a5 c6 f6 c6',.13,64)
back(s('a11')-.05,s('a12')-.1,'Eb F',.15,'arp',PZ,GL,62,c0=72)
E_=D-.95
back(s('a12')-.05,E_,'Bb F7 Eb F7',.135,'march',TU,PZ,68,dr='snr',DRv=50);mel(BN,s('a12')-.05,E_,M1,.135,84,tr=-24);mel(GL,w('a12','three')-.05,E_,'f5 bb5 d6 f6',.27,70)
hit(E_+.05,'F7',(HN,TU),.25,84,False);hit(D-.5,'Bb',(HN,TU),.35,98)
mus=render_score()
put(0,plane(s('a2')-.1),.12);put(o,whoosh(.8,200,1400),.3)
rep(s('a2')+.1,s('a3')-.2,.16,lambda:bp(noise(.05),900,3500)*np.exp(-tt(.05)*70),.35)
put(s('a3'),wind(s('a4')-s('a3')),.07);put(s('a4')+.1,neigh(),.22,.2);feet(s('a4'),s('a5')-.1,.17,.3,150)
put(p,fade(lp(noise(.35),700),.005,.3)*3,.4);put(k,creak(.25,240),.3);put(k+.05,clack(),.5);put(k+.35,squeak(1500),.2)
for i in range(3):
    a=w('a8',(3,5,7)[i])-.06;put(a,whoosh(.7,300,1500),.25);put(a+.75,thunk(100),.55)
feet(s('a9')+.1,w('a9','box')-.1,.15,.18,240);put(w('a9','himself'),creak(.3,200),.22);put(w('a9','himself')+.35,clack(),.35)
put(s('a10')-.05,plane(s('a11')-s('a10')),.14);rep(s('a10')+.2,s('a11')-.2,.22,lambda:fade(lp(noise(.3),700),.005,.25)*3,.22,.7)
put(s('a11'),splash(),.25,-.3);put(s('a11')+.4,splash(),.2,.4);put(s('a12'),bird(2600),.08,.5);put(w('a12','three'),squeak(1700),.12);put(w('a12','three')+.25,squeak(2000),.1,.4)
finish(mus,.05,.3)
