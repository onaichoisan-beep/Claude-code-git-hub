import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# Swedish Christmas polska in D minor: nyckelharpa-style fiddle, flute, sleigh bells, stamping bass; own melody
FD,FL,BS,GL,ST,CH,DR=0,1,2,3,4,5,6
for c,p,r in((FD,110,55),(FL,73,65),(BS,43,45),(GL,9,75),(ST,48,75),(CH,14,80),(DR,21,40),(9,0,45)):prog(c,p,r)
PO='d5:2 e5 f5:2 e5 | d5 a4 d5 f5 a5:2 | g5:2 f5 e5:2 c5 | e5 f5 e5 c#5 a4:2'
def pol(a,b,ch='Dm Dm C A',u=.125,v=68,c=FD,m=PO,mv=84,sl=1):
    back(a,b,ch,u,'waltz',BS,ST,v,per=6)
    for i in range(int((b-a)/u/2)):
        if sl:n(9,a+i*u*2,83 if i%3==0 else 82,.08,58 if i%3==0 else 38)
    if m:mel(c,a,b,m,u,mv)
f1=w('a1','someone')-.1;pol(.02,f1);hit(f1,'Bb7',(ST,FD,BS),.3,88);pol(f1+.35,s('a2')-.1,'Dm A',.105,72)
b=s('a2')-.05;pol(b,s('a3')-.1,'F Bb C F',.135,62,FL,'c6:2 a5 f5 g5 a5 | bb5:2 g5 d6:2 bb5 | c6:2 bb5 a5 g5 e5 | f5:4 r:2',78);n(CH,b,77,1.5,52)
c=s('a3')-.05;g1=w('a3','goes')-.2;mel(GL,c,g1-.05,'a5 d6 f6 a6 f6 d6',.12,64);back(c,g1-.05,'Dm',.18,'pad',BS,ST,50);pol(g1,s('a4')-.1,'Dm Bb A',.1,78,mv=92)
d=s('a4')-.05;k=w('a4','burns')-.35;pol(d,k-.05,'F C F',.12,64,FL,'c6 a5 f5 a5 c6:2 | d6 c6 bb5 g5 e5:2',78);pol(k,s('a5')-.1,'Dm A',.095,78,mv=92)
e_=s('a5')-.05;h=w('a5','hits')+.12
for i in range(int((h-e_)/.09)):n(DR,e_+i*.09,50+i//4,.08,58+i);n(BS,e_+i*.09,38,.08,56)
hit(h,'Dm',(ST,BS,FD),.3,96)
f=s('a6')-.05;sh=w('a6','shot')-.05;r=w('a6','reportedly')-.1;back(f,sh,'Dm',.16,'ost',BS,ST,58);hit(sh+.35,'A7',(ST,BS),.3,84);back(sh+.75,r-.05,'Dm',.12,'march',BS,ST,62);pol(r,s('a7')-.1,'F C Dm A',.115,68,DR,'f5 g5 a5 f5 c5:2 | e5 f5 g5 e5 c5:2 | d5 e5 f5 d5 a4:2 | c#5 e5 a5:4',80)
g=s('a7')-.05;kk=[w('a7',q)-.1 for q in('fences','cameras','guards')]
back(g,s('a8')-.12,'Dm Gm A',.15,'march',BS,ST,58,dr='snr',DRv=52)
for i,t in enumerate(kk):hit(t,['Dm','Gm','A7'][i],(ST,FD,BS),.2,84,False)
l=s('a8')-.05;pol(l,s('a9')-.1,'Dm A',.09,82,mv=96)
m=s('a9')-.05;y=w('a9','he')-.15;pol(m,y,'F Dm Gm A',.12,64,FL,'a5 c6 f6:2 e6 d6 | c6 a5 f5:4 | g5 bb5 d6:2 c6 bb5 | a5:6',76);back(y,s('a10')-.05,'Dm Dm',.18,'tick',BS,None,58);mel(DR,y,s('a10')-.05,'d5 r e5 r f5 r e5 r',.18,62)
o=s('a10')-.05;n(BS,o+.3,38,.8,74);n(CH,o+.3,50,1.0,66)
p=s('a11')-.05;pol(p,s('a12')-.1,'F Bb C F',.14,56,GL,'c6:2 a5 f5 g5 a5 | bb5:2 g5 d6:2 bb5 | c6:4 r:2',70)
q=s('a12')-.05;pol(q,s('a13')-.1,'Gm A Dm',.105,64,FL,'d6 r d6 r d6 c#6 | d6 r a5 r e6 c#6',82)
t=s('a13')-.05;an=w('a13','and')-.1;back(t,an-.05,'Dm Bb',.22,'pad',BS,ST,52);mel(FD,t,an-.05,'d5:4 a4:2 f4:4 d4:2',.2,66);pol(an,D-.75,'F C Dm A',.115,74,mv=92);mel(GL,an,D-.75,PO,.115,66,tr=12);hit(D-.7,'D',(ST,FD,BS),.65,96);n(CH,D-.7,74,.7,72)
mus=gate(render_score(),[(h+.4,f-.03,.12)])
for a,b_ in((f1,b),(g1,d),(k,e_),(sh+.35,g),(l,m),(w('a9','lights')-.1,o)):put(a,fires(b_-a),.30);put(a,fade(bp(noise(.6),150,900),.05,.4),.4)
put(.1,crowd(f1),.06);put(f1,gasp(),.18)
for i in range(4):put(c+i*.47,boom(.5,90,8),.10,(i%2-.5));put(c+i*.47+.1,crackle(.5) if 'crackle' in globals() else fade(bp(noise(.5),3000,9000),.01,.4),.05)
rep(d+.4,k-.2,.28,lambda:thunk(420),.25,.4);put(e_,eng(h-e_,70),.30);put(h-.5,tones([700],.45),.06) if 0 else None;put(h,clang(200,.8),.35);put(h,thunk(60),.9);put(h+.05,fade(bp(noise(.9),900,6000),.01,.7),.3)
put(sh-.15,creak(.25,160),.25);put(sh,whoosh(.35,900,4000),.35);put(r+.2,laugh(),.12)
for i,t_ in enumerate(kk):put(t_+.12,[thunk(110),clack(),step()][i],.55)
put(o+.3,clang(170,1.6),.55);put(o+.32,thunk(60),.6);put(p,wind(q-p,400),.05)
rep(q,t,.09,lambda:clack(),.10,.7);rep(q,t,.33,lambda:squawk(),.10,.8);rep(q,t,.12,lambda:fade(bp(noise(.06),500,2500),.01,.03),.2,.7)
put(t,wind(an-t,350),.06);put(an,crowd(D-an,1),.10);put(w('a13','build')+.15,thunk(60),.7)
finish(mus,.05,.35)
