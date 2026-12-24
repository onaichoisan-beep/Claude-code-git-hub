import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# disco in A minor: octave bass, four on the floor, open hats, string runs, clavinet and claps; it slams to silence whenever Earth stops
BS,ST,CV,BR,EP_,VB=0,1,2,3,4,5
for c,p,r in((BS,38,15),(ST,48,60),(CV,7,30),(BR,61,45),(EP_,5,50),(VB,11,55),(9,0,25)):prog(c,p,r)
U=.125
def dis(a,b,ch='Am7 Dm7 G9 CM7',u=U,v=72,cv=1,st=1):
    i=0;t=a;cs=ch.split()
    while t<b-.05:
        k=i%16;x=cs[(i//8)%len(cs)];p=voic(x,64);r=bass(x,33)
        n(BS,t,r+(12 if i%2 else 0),u*.8,v+(8 if i%2==0 else 0))
        if i%2==0 and i%4==0:n(9,t,36,.1,v+20)
        n(9,t,46 if i%4==2 else 42,.06,v-6 if i%4==2 else v-22)
        if i%8==4:n(9,t,39,.1,v+10);n(9,t,38,.1,v)
        if cv and k in(2,3,6,9,11,14):[n(CV,t,q,u*.5,v-14) for q in p]
        if st and i%8==0:[n(ST,t,q+12,min(8*u,b-t),v-22) for q in p]
        t+=u;i+=1
RUN='a5 b5 c6 d6 e6:2 c6:2 | d6 c6 b5 a5 b5:2 g5:2 | e5 g5 b5 d6 c6:4 | r:4 e6 d6 c6 b5'
RUN2='e6:3 d6 c6:2 a5:2 | f6:3 e6 d6:2 a5:2 | g6 f6 e6 d6 b5:2 d6:2 | c6 e6 g6 b6 a6:4'
def stopdead(t):n(9,t,36,.2,110);n(BS,t,33,.12,100)
a1=.02;stp=.75;yo=w('a1','you')-.1
dis(a1,stp,'Am7',.1,84);mel(ST,a1,stp,'a5 b5 c6 d6 e6 f6 g6',.1,92,loop=False);stopdead(stp);hit(yo,'Am7',(BR,ST),.4,98)
b=s('a2')-.05;m=w('a2','1000')-.08;dis(b,m,'Am7 Dm7',v=66,st=0);mel(VB,b+.1,m,'e6 r c6 r d6 r a5 r',U,66,.6);hit(m,'F9',(BR,),.25,94);dis(m,s('a3')-.1,'FM7 G9',v=78);mel(ST,m+.05,s('a3')-.1,RUN2,U,84)
c=s('a3')-.05;gs=w('a3','stops')-.03;an=w('a3','and')-.1;dis(c,gs,'Am7',v=70,st=0);stopdead(gs);hit(an,'Am7',(BR,ST),.25,96);dis(an+.0,s('a4')-.05,'Am7 F9',.11,82);mel(ST,an+.1,s('a4')-.05,RUN,.11,88)
d=s('a4')-.05;ho=w('a4','house')-.2;dis(d,ho,'Dm7',.115,80);mel(BR,d,ho,'d5 r d5 f5 r a5 g5 f5',.115,80,.6);hit(ho,'E7',(BR,ST),.35,96);dis(ho+.05,s('a5')-.08,'E7',.115,80)
e=s('a5')-.05;fa=w('a5','faster')-.08;dis(e,fa,'Am7',.115,82);dis(fa,s('a6')-.08,'Bbm7 Bm7 Cm7',.107,86);mel(ST,e,s('a6')-.08,RUN2,.11,92);
f=s('a6')-.05;ri=w('a6','right')-.08;dis(f,s('a7')-.1,'Dm7 G9 CM7 E7',.115,82);roll(ri-.5,ri,38,30,90,.05);hit(ri,'E7',(BR,ST),.9,100);mel(BR,ri+.2,s('a7')-.1,'e4 g#4 b4 d5 e5 g#5 b5:3',.1,88,loop=False)
g=s('a7')-.05;stt=w('a7','starts')-.05;nb=w('a7','and')-.1
n(VB,g+.05,pit('e6'),1.0,60);n(EP_,g+.05,57,1.1,56);n(EP_,g+.05,60,1.1,50);dis(stt,nb,'Am7',.15,66,st=0);mel(ST,stt,nb,'a5 b5 c6 d6 e6:3',.15,74,loop=False);stopdead(nb)
back(nb+.1,s('a8')-.1,'Dm7 Am7',.26,'pad',None,EP_,50,per=4);mel(VB,nb+.3,s('a8')-.1,'a5 r e5 r c5 r:2 a4:3',.2,58,loop=False)
h=s('a8')-.05;th=w('a8','there')-.05;back(h,th,'FM7 CM7',.19,'pad',None,EP_,56,per=4);mel(VB,h,s('a9')-.1,'c6 e6 g6:2 e6:2 b5 d6 a6:2 g6:2',.17,62);back(th,s('a9')-.1,'FM7 G9',.17,'tick',BS,EP_,56,dr='tick')
k=s('a9')-.05;dis(k,s('a10')-.1,'Am7 Dm7 G9',.14,60,1,0);mel(EP_,k+.1,s('a10')-.1,'e5 r e5 g5 r e5 d5 c5',.14,70,.6)
z=s('a10')-.05;bu=w('a10','but')-.1;n(VB,z+.05,pit('d#6'),.3,72);n(VB,z+.2,pit('a5'),.3,72);hit(bu+.05,'Am7',(BR,ST),.2,90);dis(bu+.05,D-.35,'Am7',.115,82);mel(ST,bu+.05,D-.4,'a5 c6 e6 g6 a6:3',.115,92,loop=False);hit(D-.33,'Am7',(BR,ST),.28,100)
mus=render_score()
put(a1,whoosh(.4),.25);put(stp,thunk(60),.8);put(stp,fade(bp(noise(.5),1200,3600)*np.sin(2*np.pi*31*tt(.5)),.005,.3),.25);put(yo,whoosh(.5),.5);put(yo+.05,vox(520,760,.45,.3,500,3500,.04),.22)
put(b,wind(m-b,500),.10);put(m,wind(s('a3')-m,900),.2);put(gs,fade(bp(noise(.45),1200,3600)*np.sin(2*np.pi*27*tt(.45)),.005,.25),.25);put(gs,thunk(60),.7);put(an,whoosh(.5),.5);put(an+.1,vox(520,800,.6,.3,500,3500,.04),.22);put(an+.2,splash(.5),.10)
put(d,whoosh(.4),.4);put(d+.2,honk(330,.5),.3);put(ho,whoosh(.5),.45);put(ho+.15,thunk(80),.6);put(ho+.2,fade(bp(noise(.7),200,2400)*np.abs(np.sin(2*np.pi*9*tt(.7))),.01,.3),.3)
put(e,wind(s('a6')-e,700),.4);put(e+.35,vox(190,120,.9,.3,140,1400,.02),.32);put(fa+.4,vox(210,140,.8,.3,140,1400,.02),.22)
put(f,lp(waves(s('a7')-f-.1,.2),900),.5);put(ri,boom(1.4,45,2),.55);put(ri,splash(.9),.4);put(w('a6','land'),tones([900,1300],.05),.10)
put(stt,whoosh(.8),.3);put(nb,wind(s('a8')-nb,340),.18);rep(nb+.2,s('a8')-.4,.33,lambda:paper(.12),.16,.3)
put(h,wind(D-h-.1,420),.07)
for q in(h+.5,th+.6,k+.3):put(q,vox(420,360,.16,.4,500,2600,.1),.12)
rep(k,k+1.7,.19,lambda:step(.06,300),.2,.2);put(z+.1,vox(380,620,.3,.4,500,2800,.08),.18);put(w('a10','fine')-.02,chime(1319),.12)
finish(mus,.05,.35)
