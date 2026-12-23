import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# forties minor swing in Cm: walking bass, brushes, muted trumpet, tenor sax, vibes; everything stops for the boom
BS,TP,SX,VB,PN,TB,ST=0,1,2,3,4,5,6
for c,p,r in((BS,32,35),(TP,59,50),(SX,66,50),(VB,11,60),(PN,0,45),(TB,57,50),(ST,49,70),(9,40,40)):prog(c,p,r)
def sw_(a,b,ch='Cm7 Fm7 G7 Cm7',u=.15,v=68):
    back(a,b,ch,u,'walk',BS,PN,v,c0=60)
    t=a;i=0
    while t<b-.05:
        n(9,t,51,.1,50)
        if i%2:n(9,t,42,.06,46)
        n(9,t+u*1.33 if i%2 else t,51,.08,38 if i%2 else 30);t+=u*2;i+=1
def swm(c,a,b,txt,u=.15,v=84):mel(c,a,b,txt,u*2/3,v)
M1='c5:2 eb5 g5:2 c6 bb5:3 g5:3 | ab5:2 g5 f5:2 eb5 d5:3 g4:3 | b4:2 d5 f5:2 ab5 g5:3 eb5:3 | c5:6 r:6'
k=w('a1','with')-.05;sw_(.02,k);swm(TP,.02,k,M1);hit(k,'Cm6',(TB,TP,BS),.35,98);swm(SX,k+.45,s('a2')-.1,'g4 ab4 g4 f#4 g4:2',.13,86)
b=s('a2')-.05;g=w('a2','gets')-.05;back(b,g-.05,'Fm Cm',.18,'pad',BS,ST,54);
for i in range(26):n(VB,b+i*(g-b-.1)/26,60+(i*5)%24,.15,52+i)
n(VB,g,91,.7,88);n(VB,g+.05,96,.7,84)
c=s('a3')-.05;sw_(c,s('a4')-.1,'Fm7 Cm7 G7 Cm7',.145);swm(SX,c,s('a4')-.1,'c4:2 eb4 f4:2 f#4 g4:3 c5:3 bb4:2 g4 f4:2 eb4 c4:6',.145,84)
d=s('a4')-.05;f=w('a4','everything')-.1;sw_(d,f,'Ab7 G7',.14,60);hit(f,'Cm',(TB,BS,ST),.6,92);n(ST,f+.6,60,s('a5')-f-.8,58);n(ST,f+.6,66,s('a5')-f-.8,54)
h=s('a5')-.05;back(h,s('a6')-.1,'Eb Bb7 Eb G7',.16,'march',BS,PN,60,dr='snr',DRv=42);mel(TP,h,s('a6')-.1,'g5 g5 bb5:2 eb5:2 f5:2 g5:4 d5:4',.16,76)
i0=s('a6')-.05;z=w('a6','sleep')-.15;sw_(i0,z,'Cm7 Fm7',.15,58);swm(VB,i0,z,'g5 eb5 c5 f5 ab5 c6',.15,64);mel(VB,z,s('a7')-.1,'g5:2 eb5:2 c5:4',.2,56,loop=False)
j=s('a7')-.05;q=w('a7','wake')-.1;back(j,q,'Cm G7',.16,'tick',BS,None,60);mel(SX,j,q,'c4 r eb4 r d4 r g3 r',.16,64)
for i in range(4):n(TP,q+i*.09,72+i*3,.1,84)
l=s('a8')-.05;u_=w('a8','under')-.1;sw_(l,u_-.05,'Cm7 G7',.1,74);swm(SX,l,u_-.05,'c5 eb5 g5 c5 eb5 g5 b4 d5 f5',.1,86);n(BS,u_,43,.2,80);n(TB,u_+.3,42,.3,70)
x=s('a9')-.08
o=s('a10')-.05;back(o,s('a11')-.1,'Cm Ab G7',.17,'oom',BS,PN,58);mel(TB,o,s('a11')-.1,'c3:2 bb2:2 ab2:2 g2:4 r:2',.17,80)
p=s('a11')-.05;sw_(p,s('a12')-.1,'Fm7 Bb7 Eb G7',.14,66);swm(TP,p,s('a12')-.1,'c6:2 ab5 f5:2 ab5 bb5:2 g5 eb5:3 d5:6',.14,86)
r=s('a12')-.05;y=w('a12','cancelled')-.05;sw_(r,y-.05,'Cm7 Fm7',.15,64);swm(SX,r,y-.05,'g4:2 c5 eb5:2 d5 c5:3 ab4:3',.15,78);hit(y,'G7',(TB,TP,BS),.25,96)
t=s('a13')-.05;sw_(t,D-.8,'Cm7 Fm7 G7',.14,62);swm(TP,t,D-.8,M1,.14,76);hit(D-.72,'Cm6',(TB,TP,BS),.2,84,False);n(VB,D-.4,84,.4,80);n(VB,D-.4,93,.4,74)
mus=gate(render_score(),[(u_+.75,o-.03,.0),(y+.3,t-.03,.15)])
fl_=lambda:fade(bp(noise(.05),400,2500),.01,.03)
rep(.1,s('a2')-.1,.075,fl_,.35,.5,0);rep(b,g,.03,fl_,.35,.8);rep(b,g,.16,lambda:squeak(5200),.05,.8);put(g,chime(2637,.9),.12);put(w('a3','fire'),fires(1.2),.10)
v=w('a3','drop')-.1;put(v,fade(np.sin(2*np.pi*np.cumsum(np.linspace(1700,700,int(1.7*SR)))/SR),.1,.2),.05);put(v+.6,clang(500,.5),.2);put(d,wind(1.4),.04);put(f,fires(s('a5')-f),.28);put(f,boom(.8,60,5),.3)
put(h+.1,paper(.5),.25);put(i0+.3,clack(),.3);put(i0+.35,creak(.5,130),.16)
for i in range(3):put(z+.2+i*.55,fade(bp(noise(.4),150,700),.12,.2),.10)
rep(q,u_,.05,fl_,.4,.7,0);rep(q,u_,.2,lambda:squeak(4600),.06,.7)
bang(x,1.0,2.6);put(x+.1,clang(260,1),.2);put(o,fires(p-o),.32);put(o,siren(p-o,350,700,.35),.04);put(p,fires(1.5),.08);rep(r,y,.22,lambda:paper(.35),.10,.6);put(y,thunk(110),.6);rep(t,t+1.4,.5,lambda:squeak(4300),.05,.5)
finish(mus,.05,.35)
