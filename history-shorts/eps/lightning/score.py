import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# surf-spaghetti in B minor: spring-reverb guitar, tremolo picking, whistling lead, baritone twang; every strike gets its own chord
GT,TW,BS,WH,OR,TP,DB=0,1,2,3,4,5,6
for c,p,r in((GT,27,85),(TW,28,60),(BS,34,30),(WH,78,75),(OR,17,45),(TP,56,65),(DB,104,40),(9,0,40)):prog(c,p,r)
R1='b3 b3 d4 b3 f#4 b3 e4 d4 | b3 b3 d4 b3 a3 a3 c#4 a3'
def surf(a,b,ch='Bm Bm G A',u=.12,v=74,m=R1,dr='rock',tr=0):
    back(a,b,ch,u,'rock',BS,None,v,dr=dr);back(a,b,ch,u,'stab',None,GT,v-18,c0=60)
    if m:mel(GT,a,b,m,u,v+12,tr=tr)
hs=[]
def strike(t,ch='Bm',tr=0):
    hs.append(t);hit(t,ch,(GT,OR,BS),.5,104);n(TP,t,78+tr,.5,86)
H1=w('a1','hit');strike(H1);surf(H1+.55,s('a2')-.1,'Bm A',.11)
b=s('a2')-.05;back(b,s('a3')-.05,'D A',.18,'oom',BS,DB,58,c0=62);mel(WH,b,s('a3')-.05,'f#5:2 a5:2 d6:3 c#6 b5:2 a5:4',.18,70)
c=s('a3')-.05;H2=w('a3','burns')-.3;back(c,H2-.05,'Bm Em',.13,'tick',BS,None,66,dr='tick');strike(H2,'Em');mel(TW,H2+.6,s('a4')-.1,'e3 g3 b3 e4 d4 b3',.13,78,loop=False)
d=s('a4')-.05;H3=w('a4','hits')-.05;surf(d,H3-.05,'Bm',.09,70);strike(H3,'F#7',1);surf(H3+.55,s('a5')-.1,'Bm F#7',.11,72)
e_=s('a5')-.05;H4=w('a5','gets')-.05;mel(WH,e_,H4-.05,'d6 b5 f#5 b5',.15,66);strike(H4,'G',2);mel(TW,H4+.7,s('a6')-.1,'g3 b3 d4 g4 f#4 d4 c#4 b3',.14,76,loop=False)
f=s('a6')-.05;H5=w('a6','sets')-.15;back(f,H5-.05,'Bm',.12,'tick',BS,None,66);strike(H5,'Bm',3);surf(H5+.5,s('a7')-.1,'Bm Cd7' if 0 else 'Bm F#7',.09,80)
g=s('a7')-.05;back(g,s('a8')-.05,'D G A D',.15,'oom',BS,DB,64,c0=62,dr='brush');mel(WH,g,s('a8')-.05,'d5 f#5 a5:2 b5 a5 f#5:2 g5 b5 a5:2 f#5 e5 d5:2',.15,74)
h=s('a8')+.05;strike(h,'Bm',5);k=w('a8','again');mel(OR,h+.7,k-.1,'b4 c5 b4 c5',.11,66);n(TW,k,47,.8,84);n(TW,k+.02,46,.8,70)
i0=s('a9')-.05;back(i0,s('a10')-.1,'G D',.14,'oom',BS,DB,62,c0=62);mel(WH,w('a9','water'),s('a10')-.1,'a5 f#5 d5:2',.14,72,loop=False)
j=s('a10')-.05;y=w('a10','wont')-.3;back(j,y-.05,'Bm G',.15,'arp',BS,GT,60,c0=62);
for q in range(12):n(DB,y+q*.07,74-q,.1,74)
mel(WH,y+.95,s('a11')-.1,'f#5:3 e5 d5:4 c#5:4',.2,66,loop=False);n(BS,y+.95,35,1.4,58)
l=s('a11')-.05;H7=w('a11','gets')-.05;mel(DB,l,H7-.05,'d5 f#5 a5 f#5',.12,70);strike(H7,'F#7',7);back(H7+.6,s('a12')-.1,'Bm',.15,'tick',BS,None,60)
m=s('a12')-.05;back(m,s('a13')-.1,'Bm C',.14,'tick',BS,None,76);mel(TW,m,s('a13')-.1,'b2:2 c3:2 b2:2 c3:2',.14,84)
o=s('a13')-.05;p=w('a13','hits')+.1;hit(p,'E7',(GT,OR,BS),.3,100);mel(DB,p+.4,s('a14')-.1,'e5 d5 b4 a4 b4:2',.1,80,loop=False)
z=s('a14')-.05;surf(z,D-.75,'Bm G D A',.115,84);mel(TP,z,D-.75,'f#5:2 b5:4 a5:2 b5:2 d6:4 c#6:2',.115,84);hit(D-.7,'B',(GT,OR,BS),.65,100)
mus=gate(render_score(),[(k+.75,i0-.03,.2)])
put(0,rainy(s('a2')),.05)
for a,b_ in(('a3','a6'),('a8','a9'),('a10','a14')):put(s(a),rainy(s(b_)-s(a)),.04)
for t in hs:put(t-.02,zap(.4) if callable(zap) else 0,.3);put(t,thunder(2.0),.55);put(t+.35,fade(bp(noise(.8),2500,8000),.02,.6),.05)
put(d,eng(s('a5')-d,48),.12);put(H5+.1,fires(s('a7')-H5-.2),.25);put(h+.1,fires(i0-h),.25);put(w('a7','water')-.1,clang(420,.4),.2)
q=w('a9','water')-.45;put(q,splash(1.0),.7);put(q+.3,fade(bp(noise(1.3),3000,9000),.03,.8),.20);put(b,bird(2800),.08,.4)
feet(y,y+1.0,.09,.3,160);put(l+.1,whoosh(.4,800,3000),.15);put(m,growl(1.0),.4);put(m+1.0,growl(.6),.3,.4);put(p-.15,whoosh(.25),.3);put(p,thunk(180),.8);put(p+.12,vox(300,180,.5,.5,150,1400,.1),.3,.4)
put(z,crowd(1.8),.08);put(w('a14','world')-.05,chime(1976,1),.10)
finish(mus,.05,.3)
