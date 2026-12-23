import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# mock-gothic trial in C minor: church organ, harpsichord, choir stabs, bell, timpani; bassoon as the guilty silence
OG,HC,CH,TI,BE,BN,CB=0,1,2,3,4,5,6
for c,p,r in((OG,19,70),(HC,6,45),(CH,52,75),(TI,47,60),(BE,14,75),(BN,70,45),(CB,43,50),(9,48,40)):prog(c,p,r)
u=.13;T1='c5 eb5 g5 eb5 c5 d5 eb5 f5 g5:2 ab5 g5 f5 eb5 d5:2 | c5 eb5 g5 c6 b5 g5 d5 f5 eb5 d5 c5 b4 c5:4'
n(BE,.02,48,2,86);hit(.02,'Cm',(OG,CB),1.0,78,False);mel(HC,.7,s('a2')-.1,T1,u,80);back(.7,s('a2')-.1,'Cm G7 Ab G7',u,'oom',CB,HC,56,c0=60)
hit(w('a1','trial')-.05,'Cm',(CH,OG),.5,90)
a=s('a2')-.05;back(a,s('a3')-.1,'Ab Eb',.17,'pad',CB,CH,62)
back(s('a3')-.05,s('a4')-.1,'Cm Fm',.2,'pad',CB,OG,52,c0=52);n(BE,s('a3'),48,2,60);n(BE,s('a3')+1.3,48,2,52)
back(s('a4')-.05,s('a5')-.1,'Cm Db G7',.14,'tick',CB,HC,66);k=w('a4','hates')-.05;hit(k,'Cd7',(CH,OG,TI),.6,88)
b=s('a5')-.05;back(b,s('a6')-.1,'Cm G7 Cm Ab Fm G7',.125,'march',CB,HC,64,dr='march',DRv=46);mel(BN,b,s('a6')-.1,T1,.125,86,tr=-24)
c=s('a6')-.05;back(c,s('a7')-.1,'Cd7 Cd7',.09,'ost',CB,HC,80);mel(OG,c,s('a7')-.1,'c5 b4 c5 d5 eb5 d5 eb5 f#5',.09,76)
for i,p in enumerate((60,63,67,71)):n(HC,s('a7')+i*.22,p,.18,70)
hit(e('a7')+.02,'Cd7',(OG,),.3,72,False)
mel(BN,w('a8','nothing')+.35,s('a9')-.05,'c3 b2:.5',.3,74,loop=False)
back(s('a9')-.05,s('a10')-.1,'Fm Cm',.1,'tick',CB,None,56);mel(HC,s('a9')-.05,s('a10')-.1,'c6 b5 c6 b5 ab5 g5 ab5 g5',.1,54)
g=w('a10','guilty')-.05;roll(s('a10')-.05,g,47,40,92,.05);hit(g,'Cm',(CH,OG,TI),1.0,108);n(BE,g,48,2,100)
q=s('a11')-.05;x=w('a11','throw')-.06
back(q,x,'Cm G7',.11,'oom',CB,HC,70);
for i in range(3):n(HC,w('a11','fingers')-.1+i*.12,84-i*3,.1,88);n(9,w('a11','fingers')-.1+i*.12,76,.05,80)
for i in range(12):n(HC,x+i*.08,84-i*3,.1,78)
m=s('a12')-.05;back(m,s('a13')-.15,'Cm Fm G7 Cm',.11,'march',TI,OG,72,dr='march');mel(CH,m,s('a13')-.15,'c5:2 eb5:2 f5:2 d5:2 g4:2 b4:2 c5:4',.11,90);hit(w('a12','killed')-.05,'Cm',(OG,TI),.4,100)
z=s('a13')-.05;back(z,D-.8,'Ab Bb G7',.16,'pad',CB,CH,66);mel(HC,z,D-.8,'c5 eb5 ab5 eb5 d5 f5 bb5 f5 b4 d5 g5 f5',.16,64);hit(D-.75,'C',(OG,CH),.7,84,False);n(BE,D-.75,60,1,80)
mus=gate(render_score(),[(e('a7')+.35,w('a8','nothing')+.33,.0),(e('a10')+.1,q-.03,.3)])
put(.05,creak(.8,110),.12);put(s('a3')+.2,wind(1.6,400),.08);put(w('a5','digs')-.1,thunk(90),.5);put(w('a5','digs')+.2,creak(1.0,90),.25);put(w('a5','sits')-.1,thunk(110),.55)
for i in range(5):put(c+.1+i*.28,vox(260+40*(i%3),190,.2,.35,300,2200),.16,-.3)
put(s('a7')-.1,thunk(140),.3);put(w('a8','nothing')+.05,np.zeros(10),0);rep(w('a8','nothing')+.1,s('a9')-.1,.13,squeak,.0)
put(s('a9'),crowd(1.5,1,1500),.03);put(g,thunk(70),.9);put(g,crowd(.7),.10)
for i in range(3):put(w('a11','fingers')-.1+i*.12,thunk(300),.4,.3)
put(x,whoosh(.9),.28);put(x+1.0,splash(1.0),.85);put(x+1.05,boom(.6,60,6),.3)
put(m,crowd(s('a13')-m),.12);v=w('a12','within');put(v,clang(240,1.0),.55);put(v+.05,thunk(80),.6);put(z+.3,bird(2900),.07,.4)
finish(mus,.05,.35)
