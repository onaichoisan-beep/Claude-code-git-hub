import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# 1976 soft rock in D: electric piano, twelve-string guitar, round bass, warm strings, flute, brushed kit
EP_,GT,BS,ST,FL,OG=0,1,2,3,4,5
for c,p,r in((EP_,4,50),(GT,25,45),(BS,33,20),(ST,48,65),(FL,73,55),(OG,16,45),(9,0,30)):prog(c,p,r)
U=.165
def rk(a,b,ch,u=U,v=62,dr='brush',gt=1):
    back(a,b,ch,u,'arp',None,GT if gt else EP_,v,c0=62);back(a,b,ch,u,'stab',BS,None,v,dr=dr);back(a,b,ch,u,'pad',None,EP_,v-10,c0=64)
V1='f#5:3 e5 d5:2 a4:2 | b4:3 c#5 d5:4 | g5:3 f#5 e5:2 d5:2 | c#5:3 d5 e5:4'
V2='a5:3 g5 f#5:2 d5:2 | e5:3 f#5 g5:4'
a1=.02;an=w('a1','and')-.08;e8=w('a1','800')-.05
rk(a1,an,'DM7 GM7',.16,70);mel(FL,a1,an,V1,.16,80);rk(an,s('a2')-.1,'Em7 A7',.16,66);mel(FL,an,e8,'g5 f#5 e5 d5 c#5',.16,74,loop=False);hit(e8,'A7',(OG,EP_),.35,90)
b=s('a2')-.05;c2=w('a2','start')-.1;rk(b,s('a3')-.1,'DM7 Bm7 GM7 A7',.15,72,'rock');mel(OG,b,s('a3')-.1,'d5 r d5 e5 f#5:2 d5:2 b4 r d5 e5 f#5:4',.15,62)
c=s('a3')-.05;g=w('a3','grown')-.35;rk(c,g,'GM7',.16,70,'rock');back(g,s('a4')-.1,'Em7',.2,'pad',BS,ST,60);mel(FL,g,s('a4')-.1,'b4:2 e5:4',.2,64,loop=False)
d=s('a4')-.05;rk(d,s('a5')-.1,'DM7 A7 GM7 DM7',.155,64);mel(FL,d,s('a5')-.1,V2,.155,74)
e=s('a5')-.05;f_=w('a5','fails')-.1;back(e,s('a6')-.1,'Bm F#7',.18,'arp',BS,EP_,60);mel(ST,f_,s('a6')-.1,'b4:3 c#5 d5:2 c#5:2 a#4:6',.18,56)
f=s('a6')-.05;q=w('a6','quits')-.12;back(f,q,'Em7 A7',.14,'tick',BS,None,64,dr='tick');hit(q,'Bm',(EP_,ST),.8,86,cr=False);mel(FL,q+.15,s('a7')-.05,'f#5 e5 d5 b4:3',.12,70,loop=False)
g=s('a7')-.05;h=w('a7','hundreds')-.08;roll(w('a7','could'),h,38,24,80,.07);back(g,h,'GM7 A7',.15,'pad',BS,ST,64,per=6);mel(EP_,g,h,'d5 f#5 a5 b5 e5 g5 a5 c#6',.17,74);hit(h,'D',(ST,OG,EP_),1.0,98);mel(FL,h+.1,s('a8')-.1,'a5 f#6 e6 d6:4',.14,86,loop=False)
k=s('a8')-.05;ke=w('a8','kept')-.2;so=w('a8','sold')-.3;x5=w('a8','500')-.05
back(k,ke,'Bm',.2,'pad',BS,ST,62);mel(FL,k+.1,ke,'d5 c#5 b4 a#4:3',.18,68,loop=False);rk(ke,so,'GM7 DM7',.17,56,None);mel(EP_,ke,so,'b5 a5 g5 f#5 a5:4',.2,60);back(so,x5,'Em7 A7',.15,'stab',BS,EP_,64,per=6,dr='brush');hit(x5,'Bm',(OG,EP_),.5,90);mel(FL,x5+.3,s('a9')-.05,'f#5 f5 e5 eb5 d5:3',.14,72,loop=False)
t=s('a9')-.05;x2=w('a9','two')-.06;rk(t,x2,'GM7 A7',.14,68,'rock');roll(x2-.6,x2,38,24,84,.06);hit(x2,'D',(ST,OG),.4,96);rk(x2+.05,s('a10')-.1,'D A7',.14,72,'rock');mel(FL,x2,s('a10')-.1,'a5 d6 f#6 e6 d6:4',.14,84)
y=s('a10')-.05;rk(y,s('a11')-.1,'GM7 DM7',.18,56);mel(FL,y,s('a11')-.1,V1,.18,68)
z=s('a11')-.05;ye=w('a11','yeah')-.08;n(BS,z,40,.6,60);back(ye,D-.1,'Em7 Gm6 D',.2,'pad',BS,ST,58,per=4);mel(EP_,ye,D-.2,'b5:2 a5:2 bb5:2 g5:2 f#5:4',.17,62,1,loop=False)
mus=render_score()
put(w('a1','apple')-.2,bp(noise(.22),900,5000)*np.exp(-tt(.22)*14)*2,.22);put(a1+.55,whoosh(.35),.25);put(e8-.4,paper(.4),.4);put(e8,clang(1800,.5),.12)
rep(b,c2-.2,.12,clack,.10,.3);put(c2,step(.1,300),.7);put(c2,laugh(.9),.25);feet(c,c+.65,.17,.45);put(c+.1,crowd(1.2),.14);rep(d,w('a4','he')+1.4,.13,lambda:paper(.12),.16,.2)
put(w('a4','draws')-.15,whoosh(.35),.3);put(w('a4','logo')-.1,chime(990),.10);put(f_,wind(1.4,350),.12);put(w('a5','hes')-.1,squeak(1700),.08);rep(f,q-.05,.24,lambda:tones([1100],.03),.16,.1)
feet(q,s('a7')-.1,.13,.5);put(h,boom(1.5,55,2.4),.4);rep(g+.2,s('a8')-.2,.06,lambda:clang(S.uniform(2000,3600),.25),.05,.6);put(ke+.1,paper(.4),.35);put(x5-.55,paper(.4),.4);put(x5,clang(1800,.5),.12)
put(t,crowd(x2-t),.16);put(x2,crowd(1.3),.28);put(x2,gasp(),.25)
for i in range(4):put(x2+.1+i*.314,thunk(190),.7);put(x2+.1+i*.314,clack(),.25)
rep(y,z-.1,1.3,lambda:fade(bp(noise(.4),300,900),.1,.2),.16,.1);put(y,wind(D-y-.1,260),.07);put(w('a11','hurts')+.1,vox(210,140,.5,.5,300,1500),.12)
finish(mus,.05,.35)
