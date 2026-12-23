import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# barn-dance shuffle in G for harmonica, steel guitar and upright bass; calliope waltz on tour; lonely saw in the motel
HA,GT,BS,CL,SW,FD=0,1,2,3,4,5
for c,p,r in((HA,22,45),(GT,25,40),(BS,32,35),(CL,82,55),(SW,78,80),(FD,110,50),(9,0,30)):prog(c,p,r)
u=.14;H1='d5 e5 g5:2 b5 a5 g5:2 e5 g5 a5:2 b5 a5 g5:2 | d5 e5 g5 a5 b5 d6 b5 a5 g5 e5 d5 e5 g5:4'
back(.02,s('a2')-.1,'G G C D',u,'oom',BS,GT,66,dr='brush');mel(HA,.02,s('a2')-.1,H1,u,80)
k=w('a2','swings')-.06
back(s('a2')-.05,k,'G C',u,'oom',BS,GT,58);mel(FD,s('a2')-.05,k,'b4:2 d5:2 g5:4 e5:2 c5:2 e5:4',u,64)
for i in range(6):n(FD,k-.05+i*.05,70+i*2,.06,60+i*6)
t=s('a3')-.05;g=w('a3','gets')-.06
back(g,s('a4')-.1,'G E7 A7 D7',.115,'oom',BS,GT,70,dr='brush');mel(HA,g,s('a4')-.1,'g5 b5 d6:2 b5 g5 e5 g#5 b5:2 g#5 e5 c#5 e5 a5:2 g5 f#5 d5:2',.115,86)
back(s('a4')-.05,s('a5')-.1,'Em C G D7',.16,'arp',BS,GT,58);mel(FD,s('a4')-.05,s('a5')-.1,'e5:3 g5 b5:4 c6:3 b5 g5:4 d5:3 g5 b5:4 a5:8',.16,58)
back(s('a5')-.05,s('a6')-.1,'C G Am D',.15,'arp',BS,GT,60);mel(HA,s('a5')-.05,s('a6')-.1,'e5:2 g5:2 c6:4 b5:2 a5:2 g5:4 c5:2 e5:2 a5:4 f#5:8',.15,66)
C1='b5:2 a5:2 g5:2 d5:4 g5:2 b5:2 c6:2 d6:2 e6:4 c6:2 | a5:2 b5:2 c6:2 f#5:4 a5:2 d6:2 c6:2 a5:2 g5:6'
back(s('a6')-.05,s('a9')-.1,'G G C C D7 D7 D7 G',.105,'waltz',BS,CL,64,per=6);mel(CL,s('a6')-.05,s('a9')-.1,C1,.105,84,tr=0)
for i in range(4):n(9,w('a8','thousands')-.06+i*.16,(56,54,56,54)[i],.1,70)
back(s('a9')-.05,s('a10')-.05,'Em B7',.2,'pad',BS,None,52,per=8);mel(SW,s('a9')-.05,e('a9'),'b4:4 e5:4 d#5:4 f#5:4',.2,62)
mel(HA,s('a10')-.05,s('a11')-.2,'e5:3 d5 b4:4 g4:3 a4 e4:6',.2,60,loop=False);n(BS,s('a10'),40,2,56)
F=w('a12','more')-.06
back(s('a11')-.05,F,'G C G D7',.12,'oom',BS,GT,74,dr='brush');mel(HA,s('a11')-.05,F,H1,.12,88);mel(FD,s('a11')-.05,F,H1,.12,72)
back(F,D-.75,'C D7',.11,'oom',BS,GT,78,dr='brush');mel(FD,F,D-.75,'g5 a5 c6 a5 g5 e5 f#5 a5',.11,82)
hit(D-.7,'G',(GT,BS),.4,90);hit(D-.3,'G',(GT,BS),.25,96)
mus=gate(render_score(),[(k+.35,g-.02,.0)])
for t in(.3,1.1,1.9):put(t,cluck(),.2,.1)
put(k+.1,whoosh(.35),.35);put(k+.36,thunk(95),.75);put(k+.36,squawk(),.22)
feet(w('a3','walks')-.06,s('a4')-.1,.12,.16,260);put(s('a3')+.05,gasp(),.12)
rep(s('a5'),s('a6')-.3,.42,lambda:plink(1300,.14),.13,.1,0)
put(s('a6'),crowd(s('a7')-s('a6')),.05);feet(s('a7'),s('a8'),.3,.14)
for i in range(5):put(s('a8')+i*.22,thunk(130),.3,(i-2)*.2);put(s('a8')+.05+i*.22,clang(2100+i*150,.35),.09)
q=w('a9','chokes');rep(q-.1,s('a10'),.16,cluck,.16,.1);rep(s('a10')+.1,e('a10'),.3,lambda:paper(.3),.12)
put(s('a11')-.05,crowd(D-s('a11')-.1),.06);put(F,squawk(),.14)
finish(mus,.05,.3)
