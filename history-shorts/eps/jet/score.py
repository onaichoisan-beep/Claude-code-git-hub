import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# nineties TV-ad funk in E: slap bass, clean guitar scratch, synth brass, orchestra hits, breakbeat
SB,GT,BR,OH,EP_,ST=0,1,2,3,4,5
for c,p,r in((SB,36,20),(GT,27,40),(BR,62,45),(OH,55,55),(EP_,4,50),(ST,48,65),(9,0,25)):prog(c,p,r)
U=.142
def beat(a,b,u=U,v=74,full=1):
    i=0;t=a
    while t<b-.05:
        k=i%16
        if k in(0,3,8,10) and full:n(9,t,36,.1,v+14)
        if k in(4,12):n(9,t,38,.1,v+18)
        if k in(7,9,15) and full:n(9,t,38,.05,v-34)
        n(9,t,46 if k==14 else 42,.05,v-14+(8 if k%2==0 else -6));t+=u;i+=1
RF={'E':'e2 r e3 r r d3 e3 r g2 r g#2 e3 r b2 d3 r','A':'a2 r a3 r r g3 a3 r c3 r c#3 a3 r e3 g3 r','C':'c3 r c4 r r a#3 c4 r g2 r a2 a#2 r b2 c3 r','D':'d3 r d4 r r c4 d4 r a2 r b2 c3 r c#3 d3 r'}
def funk(a,b,chs='E E A E',u=U,v=88,g=1,dr=1):
    t=a;i=0;cs=chs.split()
    if dr:beat(a,b,u)
    while t<b-.1:
        c=cs[i%len(cs)];z=min(t+16*u,b);mel(SB,t,z,RF[c],u,v,.6)
        if g:
            for k in(2,3,6,10,11,14):
                if t+k*u<b-.05:[n(GT,t+k*u,q,.06 if k%2 else .1,60+(k%3)*6) for q in voic(c+'9',66)]
        t+=16*u;i+=1
HK='e5:2 g5 e5 r b4 d5 e5 r g5:2 a5 g5 e5 d5:2 | b4:2 d5 e5 r g5 r a5 b5:2 a5 g5 e5:4'
a1=.02;so=w('a1','so')-.06;h=lambda t,c='E',L=.35:hit(t,c+'7',(OH,BR),L,96)
hit(a1,'E7',(OH,BR),.3,100);funk(a1+.0,so-.05);h(so,'A');funk(so,s('a2')-.1,'A E')
b=s('a2')-.05;funk(b,s('a3')-.1,'E A D');mel(BR,b,s('a3')-.1,HK,U,74,.7)
for x in('drink','get','win'):hit(w('a2',x)-.03,'E',(OH,),.15,72,cr=False)
c=s('a3')-.05;j=w('a3','and')-.15;funk(c,j,'E',g=1);h(w('a3','tshirt')-.05,'E',.2);h(w('a3','leather')-.15,'G',.2)
back(j,s('a4')-.1,'C D',.13,'rock',SB,ST,70,dr='rock');mel(BR,j+.05,s('a4')-.1,'e4 g4 c5:2 e5 d5:3 f#5:2 a5:4',.16,88,loop=False)
d=s('a4')-.05;h(d,'E',.3);beat(d,s('a5')-.15,.12,60);mel(SB,d+.15,s('a5')-.15,'e3 eb3 d3 db3 c3 b2 a#2 a2',.1,84,loop=False)
f=s('a5')-.05;back(f,s('a6')-.1,'Em Am',.17,'tick',SB,EP_,56,dr='tick');mel(EP_,f,s('a6')-.1,'e5 r g5 r f#5 r b4 r',.17,60)
g=s('a6')-.05;funk(g,w('a6','ten')-.05,'E',v=80);h(w('a6','ten')-.03,'A',.25);mel(EP_,w('a6','ten')+.2,s('a7')-.1,'a5 c6 e6 a6 e6 c6',.09,70)
q=s('a7')-.05;x7=w('a7','a')-.1;funk(q,x7,'A D');mel(BR,w('a7','costs'),x7,'a4 d5 e5 f#5 a5:3',.12,80,loop=False);h(x7,'C',.3);back(x7+.35,w('a7','about')-.05,'C',.14,'tick',SB,None,66);k7=w('a7','about')-.05;h(k7,'D',.7);roll(k7+.4,s('a8')-.1,38,36,84,.07)
r8=s('a8')-.05;m8=w('a8','and')-.1;funk(r8,s('a9')-.1,'E A',.135,94);mel(BR,r8,s('a9')-.1,HK,.135,78,.7)
t9=s('a9')-.05;back(t9,w('a9','it')-.1,'Am',.16,'pad',SB,ST,56);mel(EP_,w('a9','it')-.05,s('a10')-.08,'b5 a#5 a5 g#5 g5:3',.13,70,loop=False)
t10=s('a10')-.05;back(t10,w('a10','wheres')-.05,'Em',.15,'pad',SB,ST,60);h(w('a10','jet')-.03,'E',.45)
t11=s('a11')-.05;y=w('a11','and')-.08;back(t11,y,'Em C D',.16,'march',SB,ST,66,dr='march',per=4);z=w('a11','agrees')-.05;back(y,z,'B7',.16,'pad',SB,ST,60);hit(z,'Em',(OH,ST),.5,92);hit(z+.3,'Em',(OH,ST),.5,84);mel(SB,z+.5,s('a12')-.1,'e3 d3 c3 b2:2',.13,80,loop=False)
t12=s('a12')-.05;bt=w('a12','but')-.12;back(t12,bt,'Am Em',.17,'arp',None,EP_,58,per=8,c0=64);mel(GT,t12,bt,'e5:2 d5 c5:2 b4 a4:2',.17,62);funk(bt,s('a13')-.1,'E A',v=84)
t13=s('a13')-.05;k=w('a13','700')-.1;roll(t13,k-.03,38,30,92,.055);h(k,'E',.4);funk(k+.0,D-.75,'E A',.135,96);mel(BR,k+.3,D-.75,HK,.135,84,.7);hit(D-.7,'E7',(OH,BR,ST),.6,100)
mus=render_score()
put(a1,__import__('band').jet(so,.9,.5),.20);put(a1+.4,laugh(1.0),.16);put(so,whoosh(.3),.35);put(so+.12,paper(.3),.35)
put(b,clack(),.4)
for x in('get','win'):put(w('a2',x)-.1,clack(),.25);put(w('a2',x)-.1,tones([900,1350],.05),.08)
put(w('a3','tshirt')-.1,plink(700),.35);put(w('a3','leather')-.15,whoosh(.3),.3);J=__import__('band').jet;put(j,J(s('a4')-j,.4,1.2),.34);put(j+1.05,thunk(70),.5)
put(d,laugh(1.25),.5);put(d+.1,crowd(1.1),.12);put(f,paper(.35),.25);put(w('a5','rules')-.1,gasp(),.2)
put(g,paper(.4),.4);rep(w('a6','cents')-.1,s('a7')-.05,.07,lambda:clang(S.uniform(2200,3600),.25),.05,.5)
for x in('so','costs'):put(w('a7',x)-.06,clack(),.35)
put(w('a7','700000')-.36,clack(),.4);put(w('a7','700000')-.3,chime(1320),.10);put(x7,J(1.2,.5,.2),.15);put(k7,chime(880),.14);put(k7,thunk(70),.5)
rep(r8,m8,.13,lambda:paper(.3),.18,.6);put(w('a8','check')-.05,clang(330,.4),.25);put(w('a8','check')-.1,paper(.25),.4)
put(w('a9','it')-.1,laugh(1.0),.5);put(w('a10','jet')-.1,wind(.7,400),.10);put(t11,crowd(w('a11','judge')-t11),.10)
for i in range(3):put(z+i*.285,thunk(190),.8);put(z+i*.285,clack(),.3)
put(w('a11','pepsi'),gasp(),.12);put(t12+.1,wind(bt-t12,350),.10);rep(bt+.1,s('a13')-.1,.22,lambda:thunk(320),.22,.3)
put(k,thunk(80),.6);put(k,chime(990),.10);put(k+.7,laugh(1.2),.35);put(w('a13','points')+.55,plink(900),.3)
finish(mus,.05,.35)
