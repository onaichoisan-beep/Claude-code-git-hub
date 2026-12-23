import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# seventies funk in Em: clavinet, wah guitar, fingered bass, brass stabs; surf organ for the plan; silence before the bang
CV,WA,EB,BR,OR,FL,TI=0,1,2,3,4,5,6
for c,p,r in((CV,7,30),(WA,28,25),(EB,33,25),(BR,61,45),(OR,16,45),(FL,73,60),(TI,47,60),(9,16,35)):prog(c,p,r)
R1='e3 r e4 d4 r e3 g3 a3 | e3 r e4 d4 b3 a3 g3 r'
def funk(a,b,v=74,u=.125,ch='Em7 Em7 A7 A7'):
    back(a,b,ch,u,'stab',EB,None,v+4,dr='rock');mel(CV,a,b,R1,u,v)
    back(a,b,ch,u,'stab',None,WA,v-18,c0=64)
B=w('a1','up')+.06
funk(.02,B);hit(B,'Em7',(BR,EB),.8,100)
back(B+.6,s('a2')-.1,'C7 B7',.125,'stab',EB,BR,66)
back(s('a2')-.05,s('a3')-.1,'Em Am Em B7',.17,'oom',EB,OR,58,dr='brush');mel(FL,s('a2')-.05,w('a2','stinks')-.2,'b4:3 e5 g5:2 f#5:2 e5:3 c5 a4:4 g4:2 b4:2 e5:4',.17,64)
k=w('a2','stinks')
for i,p in enumerate((67,66,65,64)):n(BR,k+i*.13,p-12,.16,74)
back(s('a3')-.05,w('a3','idea')-.1,'G C G D7',.14,'walk',EB,OR,60,dr='brush');n(BR,w('a3','idea')-.04,71,.1,80);n(BR,w('a3','idea')+.1,76,.4,86)
funk(s('a4')-.05,s('a5')-.1,80,.12,'Em7');mel(BR,s('a4')-.05,s('a5')-.1,'e4 g4 r b4:2 r a4 g4',.12,76)
back(s('a5')-.05,s('a6')-.1,'G Em C D',.13,'oom',EB,OR,62,dr='shake');mel(FL,s('a5')-.05,s('a6')-.1,'g5 b5 d6:2 b5 g5 e5:2 g5 a5 b5:2 a5 g5 e5:2',.13,72)
back(s('a6')-.05,s('a7')-.15,'Am7 B7',.125,'tick',EB,None,70,dr='tick');mel(CV,s('a6')-.05,s('a7')-.15,'a3 a3 c4 a3 b3 b3 d#4 b3',.125,66)
for i in range(3):
    t=w('a7',i)-.04;n(TI,t,40+i,.4,86+i*8);n(9,t,37,.1,80)
x=s('a8')-.1;hit(x,'E7',(BR,EB),1.0,104)
back(x+.7,s('a9')-.1,'E7 A7',.115,'stab',EB,BR,76,dr='rock')
y=s('a9')-.05
back(y,s('a10')-.05,'Em F Em F',.098,'rock',EB,WA,76,dr='rock');mel(BR,y,s('a10')-.05,'e5 d#5 e5 f5 e5 d5 c5 b4',.098,76)
h=w('a10','flattens')
for i in range(8):n(FL,s('a10')+i*(h-s('a10'))/8,96-i*3,.12,76)
hit(h+.05,'Em',(BR,EB),.3,100)
back(h+.5,s('a11')-.1,'Em',.15,'oom',EB,OR,50)
back(s('a11')-.05,s('a12')-.1,'G D7',.15,'walk',EB,OR,60,dr='brush');mel(FL,s('a11')-.05,s('a12')-.1,'d6 b5 g5 r d5:2 f#5 a5 g5:4',.15,70)
mel(BR,s('a12'),s('a13')-.15,'e4:2 d4:2 c4:2 b3:6',.2,60,loop=False);n(EB,s('a12'),28,2,66)
funk(s('a13')-.05,D-.5,78,.12,'Em7 A7');hit(D-.42,'Em7',(BR,EB),.3,100)
mus=gate(render_score(),[(w('a7',2)+.3,x-.02,.0),(h+.2,h+.55,.1)])
put(0,waves(B),.12);put(B,boom(2.4,44,1.8),.95);bang(B,.5);put(B+.4,crowd(1.6),.10)
put(s('a2'),waves(s('a4')-s('a2')),.09);put(s('a2')+.6,gullc(),.08,-.4);put(s('a2')+2,gullc(),.07,.5);put(k-.05,laugh(.8)*0+gasp(.8),.13)
for i in range(8):put(s('a4')+i*.16,thunk(120),.4,(i%3-1)*.4)
put(s('a5')+.4,gullc(),.10,.4);put(s('a5')+1.9,gullc(),.09,-.4);feet(s('a6'),s('a7')-.2,.14,.2)
for i in range(3):put(w('a7',i)-.04,plink(500,.12),.25)
g=w('a7',2)+.5;put(g,clack(),.7)
bang(x,1.0,3);put(x+.5,crowd(1.4),.12)
rep(y+.1,s('a10'),.13,lambda:splash(.35),.22,.6);put(y,crowd(1.5,1,3400),.10)
put(s('a10'),fade(vox(1500,300,h-s('a10'),.1,300,3000),.05,.05),.12);put(h+.05,boom(1.4,60,3),.9);put(h+.05,clang(300,.8),.4);put(h+.1,splash(.8),.4)
rep(s('a11'),s('a11')+1.1,.13,gullc,.05,.6);put(s('a12'),waves(s('a13')-s('a12')),.14);put(s('a13')+.6,gullc(),.08,.3)
finish(mus,.05,.3)
