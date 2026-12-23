import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# Texas brass-band two-step in Eb with a train rhythm: cornet, tuba, banjo-free; slow blues harmonica after the disaster
CO,TU,TB,PC,HM,AH=0,1,2,3,4,5
for c,p,r in((CO,56,55),(TU,58,40),(TB,57,55),(PC,72,55),(HM,22,65),(AH,20,55),(9,0,45)):prog(c,p,r)
TW='bb4 eb5 g5:2 f5 eb5 g5:2 | ab5 g5 f5 eb5 d5:2 bb4:2 | c5 d5 eb5 f5 g5:2 c5:2 | f5 eb5 d5 f5 eb5:4'
def tw(a,b,ch='Eb Bb7 Cm Bb7',u=.12,v=70,c=CO,m=TW,mv=88,tr=0):
    back(a,b,ch,u,'oom',TU,TB,v,dr='march',DRv=60,c0=60);m and mel(c,a,b,m,u,mv,tr=tr)
def chug(a,b,u0=.16,u1=.16,g=.35,v=56):
    t=a;i=0
    while t<b-.03:
        put(t,fade(bp(noise(.11),300,3000)*np.exp(-tt(.11)*(16 if i%4 else 9)),.004,.04),g*(1 if i%4==0 else .6));n(9,t,38,.05,v-10+(18 if i%4==0 else 0));t+=u0+(u1-u0)*(t-a)/(b-a);i+=1
H0=w('a1','crash')+.05;tw(.02,H0-.05);hit(H0,'Eb',(CO,TB,TU),.4,98)
b=s('a2')-.05;z=w('a2','crush')-.15;back(b,z,'Cm F7',.17,'oom',TU,AH,56,c0=60);mel(TB,b,z,'c3:2 eb3 g3 f3:2 a3:2',.17,74);hit(z,'Bb7',(CO,TB,TU),.2,88);mel(PC,w('a2','idea')-.1,s('a3')-.05,'bb5 d6 f6 bb6',.1,80,loop=False)
c=s('a3')-.05;tw(c,s('a4')-.1,u=.115,mv=92)
d=s('a4')-.05;m_=w('a4','music')-.1;tw(d,m_,'Eb Bb7',.13,60,PC,'g5 bb5 eb6 bb5 f5 bb5 d6 bb5',76);tw(m_,s('a5')-.1,'Ab Eb Bb7 Eb',.115,72,tr=5)
f=s('a5')-.05;k=w('a5','boilers')-.1;back(f,k,'Eb Ab',.18,'oom',TU,AH,54,c0=62);mel(AH,f,k,'g4:2 bb4 eb5:3 ab4 c5',.18,60);n(TU,k,33,1.4,74);n(TB,k,48,1.3,54);n(TB,k,51,1.3,54);n(TB,k,54,1.3,54)
g=s('a6')-.05;t1=w('a6','touch');b1=w('a6','back')-.1;back(g,t1,'Eb Bb7 Eb',.16,'march',TU,TB,58,c0=60);mel(CO,g,t1,'eb5:2 g5:2 bb5:4 ab5:2 f5:2 g5:4',.16,76);n(PC,t1,94,.3,80);mel(TB,b1,s('a7')-.1,'bb3 a3 ab3 g3 gb3 f3',.1,80,loop=False)
h=s('a7')-.05;HT=w('a8','hit')-.08;BX=w('a9','explode')-.18
N=int((HT-h)/.085)
for i in range(N):
    q=i/N;n(TU,h+i*.085,39+int(q*12),.07,64+int(30*q))
    if i%2==0:n(TB,h+i*.085,58+int(q*12),.07,60+int(30*q));n(CO,h+i*.085,63+int(q*12),.07,60+int(30*q))
hit(HT,'Ebd',(CO,TB,TU),.5,100)
o=s('a10')-.05;back(o+.3,s('a11')-.1,'Cm Ab',.24,'pad',TU,AH,48,c0=58);mel(HM,o+.6,s('a11')-.1,'g4:3 bb4 c5:4 eb5:2 c5 bb4 g4:4',.22,66,loop=False)
p=s('a11')-.05;x=w('a11','fired')-.1;mel(TB,p,x,'g3 r f#3 r f3 r',.14,72);hit(x,'Cm',(CO,TB,TU),.3,90);mel(HM,x+.5,s('a12')-.1,'c5:2 bb4 g4 f4 eb4:2 c4:3',.15,74,loop=False)
q=s('a12')-.05;y=w('a12','hire')-.2;tw(q,y,'Ab Eb',.13,60);mel(PC,y,s('a13')-.15,'bb5 c6 d6 eb6 f6 g6',.13,80,loop=False)
r=s('a13')-.05;hit(r+.9 if D-r>2.2 else r+.7,'Bb7',(CO,TB,TU),.12,86,False);hit(D-.55,'Eb',(CO,TB,TU),.5,98)
for i,t_ in enumerate((0,.14,.28,.42,.56)):n(TU,r+t_,[39,43,46,43,39][i],.12,76)
mus=gate(render_score(),[(H0+.45,b-.03,.0),(BX-.05,o+.25,.0)])
chug(.02,H0,.13,.09,.30);put(.4,whistle(780,.8),.13,-.4);put(.1,crowd(H0),.10);put(H0,boom(1.6,45,4),.9);put(H0,clang(170,1.4),.5);put(H0+.2,crowd(1.2,1),.12)
put(c,crowd(1.6),.05);put(w('a3','builds')+.12,thunk(70),.6);put(d,crowd(f-d),.06);put(f,fade(bp(noise(k-f),2500,8000),.3,.5),.06);chug(g,t1,.22,.34,.3);put(t1,clang(320,.7),.45);put(t1+.15,whistle(640,.5),.12);chug(b1,s('a7')-.1,.2,.13,.28)
chug(h,HT,.10,.055,.55);put(h+.1,whistle(820,HT-h-.3),.18);put(h,fade(rumble(HT-h),.3,.1),.45);put(w('a7','crews')+.1,vox(300,420,.5,.6,300,2400),.16);put(w('a7','crews')+.7,thunk(90),.4)
put(HT,boom(1.4,48,4),1.0);put(HT,clang(140,1.6),.7);put(HT+.06,clang(230,1.2),.5,.4);put(HT+.1,creak(1.0,60),.5);put(HT+.2,fade(bp(noise(max(.5,BX-HT-.2)),1500,8000),.1,.3),.12)
bang(BX,1.0,2.6);put(BX+.25,fade(bp(noise(1.6),1500,8000),.05,1.2),.2);put(BX+.3,boom(1.5,42,3),.7)
for i in range(16):put(o+.1+i*.17,clang(300+97*(i%7),.35),.16,(i%5-2)*.35)
put(o,crowd(2.0,1,2200),.13);put(o,fires(p-o),.10);put(p,vox(230,170,.4,.7,300,2200,.15),.16);put(p,wind(q-p,350),.05);put(q+.1,paper(.4),.3);put(y+.1,laugh(1.0),.08);put(r,fade(bp(noise(D-r),2000,7000),.2,.5),.04)
finish(mus,.05,.35)
