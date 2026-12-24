import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# steel-drum beach tune while nobody knows; the tune dies; glassy celesta and choir in the cold; the steel drum comes back, small, at the vents
SD,MB,GU,CE,CH,BG,HP_,CB=0,1,2,3,4,5,6,7
for c,p,r in((SD,114,55),(MB,12,45),(GU,24,45),(CE,8,95),(CH,52,100),(BG,92,95),(HP_,46,85),(CB,32,40),(9,0,40)):prog(c,p,r)
TUNE='g5 e5:2 g5 a5 g5 e5:2 c5 e5 g5:2 e5:4 | f5 d5:2 f5 g5 f5 d5:2 b4 d5 f5:2 g5:4'
def beach(a,b,u=.15,v=74,m=1,g=62):
    back(a,b,'C C G G',u,'hab',CB,GU,g,dr='shake',DRv=44);m and mel(SD,a,b,TUNE,u,v)
off=w('a1','out')-.08;P_=s('a1')
for i,c in enumerate('C G'.split()):back(.02+i*.44,min(off,.02+(i+1)*.44),c,.11,'oom',CB,GU,66)
mel(SD,.02,off,'g5 e5 g5 c6 b5 g5 d5 g5',.11,84)
b=w('a1','and')-.08;beach(b,s('a2')-.1);c=s('a2')-.05;y=w('a2','the')-.1;beach(c,y);
back(y,s('a3')-.1,'Am F',.21,'arp',CB,HP_,58,per=6,c0=64);n(CH,y,57,s('a3')-y,46);n(CH,y,64,s('a3')-y,42)
d=s('a3')-.05;k=w('a3','black')-.06;mel(SD,d,k,'g5 e5',.16,66,loop=False)
n(BG,k+.2,33,s('a4')-k-.2,54);n(BG,k+.2,45,s('a4')-k-.2,48)
def cold(a,b,chs,u,m,v=60,mv=66,oct_=0):back(a,b,chs,u,'pad',None,BG,v-6,per=8,c0=57);back(a,b,chs,u,'arp',None,HP_,v-14,per=8,c0=69);mel(CE,a,b,m,u,mv,.95,oct_)
e_=s('a4')-.05;g=w('a4','goes')-.0;cold(e_,g,'Am',.2,'e5:2 a5:2 c6:2 b5:2',60,70);n(CE,g,88,1,50);cold(g+.5,s('a5')-.1,'F E',.21,'c6:2 a5 b5 g#5:3 e5')
f=s('a5')-.05;cold(f,s('a6')-.1,'Dm',.2,'a5 g#5 g5 f#5 f5 e5 d5:3',58,68)
h=s('a6')-.05;cold(h,s('a7')-.1,'Am Em',.165,'e6 r c6 r b5 r a5 r | g5 r b5 r e6:3 r');mel(CH,h,s('a7')-.1,'a4:8 g4:8',.165,56)
i0=s('a7')-.05;x=w('a7','colder')-.05;cold(i0,x,'Dm A',.17,'f6 r d6 r a5 r c#6 r e6');n(CH,i0,50,x-i0,60);n(CH,i0,57,x-i0,56);back(x,s('a8')-.1,'Dm Gm A',.13,'oom',CB,MB,56,per=8,c0=62);mel(MB,x,s('a8')-.1,'d5 f5 a5 f5 bb5 a5 g5 r c#5 e5 g5 e5 a5 r d5 r',.13,68)
j=s('a8')-.05;l=w('a8','but')-.08;cold(j,l,'C G',.2,'g5 c6 e6:2 d6 b5 g5:2',56,64);back(l,s('a9')-.1,'F C G C',.13,'arp',CB,HP_,60,per=4,c0=64);mel(MB,l,s('a9')-.1,'a5:2 c6:2 g5:2 e5:2 d5:2 g5:2 c6:4',.13,64)
m_=s('a9')-.05;back(m_,s('a10')-.1,'Am F C G',.16,'pad',BG,CH,52,per=8,c0=60);mel(HP_,m_,s('a10')-.1,'e6 c6 a5 e5 c6 a5 f5 c5 g5 e5 c5 g4 d5 b4 g4 d4',.16,64);mel(CE,m_+.6,s('a10')-.1,'e6:4 r:4 g6:4 r:4',.32,48)
o=s('a10')-.05;back(o,s('a11')-.1,'C F G C',.155,'hab',CB,MB,58,dr='shake',DRv=34,per=8);mel(SD,o,s('a11')-.1,TUNE,.155,64)
p=s('a11')-.05;q=w('a11','there')-.05;back(p,q,'F',.16,'pad',CB,MB,54);mel(SD,p,q,'a5 g5 f5 d5 e5:2',.16,62);z=w('a11','sun')+.42;mel(SD,z,D-.1,'g5 e5 g5 c6:4',.13,72,loop=False);n(CB,z+.39,36,.8,66);[n(MB,z+.39,t,.8,60) for t in(60,64,67)]
mus=gate(render_score(),[(off,b-.05,.0),(k-.0,k+.45,.0),(q,z-.05,.12)])
def down(d_,f0=520):x_=tt(d_);f_=f0*np.exp(-x_*3.2);return lp(((np.cumsum(f_)/SR)%1<.5)*1.-.5,1800)*np.linspace(1,0,len(x_))**.7
put(.02,rumble(off,60,240),.10);put(off,clack(),.7);put(off+.02,down(.6),.34);put(off+.25,fade(hp(noise(.7),3000),.03,.6),.07)
put(b,bird(2800),.10,.5);put(b+.3,laugh(.9),.10,-.4);put(c,crowd(1.5),.05);put(c+1.2,bird(3100),.09,-.5);put(c+.4,laugh(1.2),.10,.4);put(y,whoosh(1.4,300,1800),.18)
put(d,bird(2900),.08);put(k,clack(),.8);put(k+.02,down(.55,420),.38);put(k+.5,gasp(.6),.34)
for q_ in range(4):put(e_+q_*.35,tones([4300,4300,4300],.03,.02),.025,.5)
put(g+.02,clack(),.5);put(g+.05,down(.5,300),.22);put(g+.6,gasp(.6),.26);put(w('a5','stop'),creak(1.3,90),.22);put(w('a5','right'),thunk(140),.25)
put(h,wind(i0-h,420),.26);feet(h+.1,i0-.2,.42,.22,150);put(i0,wind(x-i0,560),.34);rep(i0+.1,x-.1,.11,lambda:tones([S.uniform(1700,2300)],.03),.05,.4);feet(x,j-.1,.15,.16,260);put(x+.2,honk(520,.14),.10);put(x+.6,honk(560,.14),.09,.4)
put(j,creak(.9,70),.35);put(j+.9,clang(1500,.5),.08);put(l,whoosh(.35),.3);put(l+.2,thunk(100),.4)
put(m_,rumble(o-m_,40,170),.16);rep(m_,o,.3,lambda:plink(S.uniform(500,900),.12),.09,.6);put(o,rumble(D-o,45,190),.14);rep(o,D-.6,.22,lambda:plink(S.uniform(380,760),.12),.07,.6);rep(o+.3,p-.2,.24,lambda:clack(),.10,.5)
put(q,squeak(1500),.12);put(q+.15,squeak(1250),.10);put(z,plink(620),.2)
finish(mus,.05,.35)
