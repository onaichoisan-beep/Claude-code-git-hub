import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# parlour ragtime in Ab for upright piano, tuba and clarinet; jackscrew ratchets on the beat; every lift climbs a semitone
PN,TU,CL,TB,GL,XY=0,1,2,3,4,5
for c,p,r in((PN,3,45),(TU,58,40),(CL,71,55),(TB,57,55),(GL,9,60),(XY,13,45),(9,0,35)):prog(c,p,r)
R1='eb5 c5 ab5:2 g5 f5 eb5:2 | eb5 f5 c6:2 bb5 ab5 f5:2 | bb5 g5 eb5:2 f5 g5 bb5:2 | c6 ab5 eb5 f5 ab5:4'
def rag(a,b,tr=0,u=.13,v=66,ch='Ab Fm Bb7 Eb7',c=PN,m=R1,mv=86):
    chs=ch.split();N_='C Db D Eb E F Gb G Ab A Bb B'.split()
    def sh(x):
        r,_=__import__('band').ch(x);q=re.sub(r'^[A-G][#b]?','',x);return N_[(r+tr)%12]+q
    back(a,b,' '.join(sh(x) for x in chs),u,'oom',TU,PN,v,c0=60);mel(c,a,b,m,u,mv,tr=tr)
z=w('a1','lifted')-.05;rag(.02,z);rag(z,s('a2')-.1,1,.12,72)
b=s('a2')-.05;back(b,s('a3')-.1,'Fm Bb7 Fm C7',.17,'oom',TU,PN,54);mel(TB,b,s('a3')-.1,'f3:2 e3 f3 ab3:2 g3:2 f3:2 db3:2 c3:4',.17,70)
c=s('a3')-.05;back(c,s('a4')-.1,'Fm C7',.19,'tick',TU,None,54);mel(CL,c,s('a4')-.1,'ab4:2 g4:2 f4:2 e4:4 r:2',.19,64)
d=s('a4')-.05;rag(d,w('a4','but')-.05,0,.14,60,mv=74);mel(TB,w('a4','but'),s('a5')-.05,'eb3 d3 db3:3',.24,70,loop=False)
f=s('a5')-.05;r_=w('a5','raised')-.4;rag(f,r_,0,.135,62,'Db Ab Eb7 Ab',CL)
for i in range(18):n(XY,r_+i*(s('a6')-r_-.1)/18,60+i,.1,70);n(TU,r_+i*(s('a6')-r_-.1)/18,36+i//2,.1,70)
g=s('a6')-.05;n6=(s('a7')-.1-g)/3
for i in range(3):rag(g+i*n6,g+(i+1)*n6-.02,i,.115,72,'Ab Eb7',PN,'eb5 c5 ab5:2 g5 f5 eb5:2 | bb5 g5 eb5:2 f5 g5 bb5:2')
h=s('a7')-.05;y=w('a7','lifted')-.1;rag(h,y,0,.14,60);roll(y,w('a7','once'),47,30,90,.06)
for i in range(14):n(TB,y+i*(w('a7','once')+.2-y)/14,48+i,.14,70+i*2)
hit(w('a7','once')+.25,'Db',(TB,TU,PN),.35,96)
i0=s('a8')-.05;rag(i0,s('a9')-.1,5,.12,68,'Ab Ab Eb7 Ab');n(GL,w('a8','shops')-.05,92,.5,84);n(GL,w('a8','shops')+.12,88,.6,80)
j=s('a9')-.05;back(j,s('a10')-.05,'Fm Bb7',.2,'tick',TU,None,54)
k=s('a10')-.05;l=e('a10')
for i in range(8):n(XY,k+i*(l-k)/8,65+i*2,.2,76);n(PN,k+i*(l-k)/8,53+i*2,.2,66)
n(CL,l+.05,80,.3,70)
m=s('a11')-.05;back(m,s('a12')-.1,'Ab Eb7 Db Ab',.125,'march',TU,PN,64,dr='oom',DRv=48);mel(CL,m,s('a12')-.1,R1,.125,82)
o=s('a12')-.05;rag(o,s('a13')-.1,2,.115,74,mv=92);mel(CL,o,s('a13')-.1,R1,.115,66,tr=14)
p=s('a13')-.05;u_=w('a13','old')-.1;rag(p,u_,0,.13,60,mv=78);mel(PN,u_,D-.7,'eb4 c4 ab3 f3',.16,72,loop=False);hit(D-.6,'Ab',(TB,TU,PN),.5,92,c0=52)
mus=render_score()
ra=lambda:bp(noise(.045),1200,5000)*np.exp(-tt(.045)*90)
rep(.1,s('a2')-.1,.11,ra,.3,.5,0);put(z,creak(1.0,80),.28)
rep(b,s('a4')-.2,.75,lambda:fade(bp(noise(.35),200,900)*(np.sin(2*np.pi*17*tt(.35))>0),.03,.15),.16,.5);put(b+.6,oink(),.14,.5);put(w('a3','sick')-.3,vox(260,180,.25,.8,300,2000),.14)
put(w('a4','dig'),thunk(150),.35);put(f+.3,thunk(70),.5);rep(r_,s('a6')-.1,.1,ra,.32,.5,0);put(r_,creak(1.3,85),.25)
rep(g,s('a7')-.1,.115,ra,.34,.6,0)
for q in range(4):put(g+q*(s('a7')-g)/4,creak(.6,75+q*6),.16,(q%2-.5))
rep(y,w('a7','once')+.2,.08,ra,.36,.7,0);put(y,fade(rumble(1.8),.2,.4),.14);put(w('a7','once')+.25,thunk(60),.7);put(w('a8','shops')-.05,chime(2093,1),.12);put(i0,crowd(1.6,1,1600),.03)
put(j,crowd(1.6,1,1300),.02);feet(k,l,(l-k)/8,.3,200);put(m,fade(rumble(s('a12')-m,40,300),.2,.3),.12);feet(m,s('a12')-.1,.2,.2,210);put(m+.6,neigh(),.08,.3);put(o,crowd(s('a13')-o),.07)
finish(mus,.05,.35)
