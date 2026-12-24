import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# New Orleans street band: a bright second line that keeps collapsing into a funeral dirge. Clarinet, trumpet, trombone, tuba, banjo, snare
CL,TP,TB,TU,BJ,OR=0,1,2,3,4,5
for c,p,r in((CL,71,45),(TP,56,40),(TB,57,45),(TU,58,30),(BJ,105,30),(OR,19,70),(9,0,30)):prog(c,p,r)
U=.15
def line(a,b,ch='F F C7 F',u=U,v=70,lead=TP,tun=None,sn=1):
    back(a,b,ch,u,'oom',TU,BJ,v,lo=29)
    i=0;t=a
    while sn and t<b-.05:
        q=(38,0,38,38,0,38,0,38)[i%8]
        if q:n(9,t,38,.05,v-12+(16 if i%8 in(3,5) else 0))
        if i%4==0:n(9,t,36,.1,v+6)
        t+=u;i+=1
    if tun:mel(lead,a,b,tun,u,v+8,.8)
def dirge(a,b,ch='Fm Bbm C7 Fm',tun='c5:4 ab4:2 g4:2 f4:6 r:2',u=.21,v=62):back(a,b,ch,u,'pad',TU,TB,v,per=6,lo=29);mel(CL,a+.05,b,tun,u,v+12,.95,loop=False)
SAINT='c5 f5 a5 c6:5 a5 f5 a5:2 g5 f5:3 a5:2 g5 f5 d5:2 c5:4'
B2='f5:2 a5 c6 d6:2 c6 a5 | g5:2 bb5 a5 g5:2 e5 c5'
def wah(t,g=0):
    for i,q in enumerate(('e4','eb4','d4')):n(TB,t+i*.17,pit(q)+g,.16,88)
    n(TB,t+.51,pit('db4')+g,.7,92)
a1=.02;fo=w('a1','fortune')-.1;tr=w('a1','trash')-.05
line(a1,s('a2')-.1,'F C7',.14,76,TP,SAINT);hit(fo,'F',(TP,TB),.3,88)
line(s('a2')-.05,s('a3')-.1,'F Bb C7 F',tun=B2,lead=CL)
c=s('a3')-.05;back(c,w('a3','8000')-.1,'F Dm Gm C7',.17,'oom',TU,BJ,58,lo=29);mel(CL,c,w('a3','8000')-.1,'c5 r a4 r bb4 r g4 r',.17,62,.5);hit(w('a3','8000')-.05,'F',(TP,TB),.6,92)
d=s('a4')-.05;k=w('a4','dump')-.05;roll(d,k,38,24,70,.07);mel(TB,d,k,'c5 bb4 ab4 gb4 f4 e4',.2,84,1,loop=False);hit(k,'Fm',(TU,),.4,96);wah(k+.12)
e=s('a5')-.05;g=w('a5','and')-.1;mel(TP,e,g,'c4 e4 g4 bb4 c5 e5 g5 bb5 c6:3',.12,86,1,loop=False);back(e,g,'C7',.15,'march',TU,BJ,70,lo=29);line(g,s('a6')-.1,'F Bb F C7',.14,78,TP,SAINT)
f=s('a6')-.05;no=w('a6','no')-.05;line(f,no-.05,'Bb C7',.16,58,CL,B2,0);hit(no,'Fm',(TB,TU),.35,98)
f=s('a7')-.05;no2=w('a7','no')-.05;line(f,no2-.05,'Bb',.15,58,CL,'d5 f5 bb5 f5 g5 a5 bb5:2',0);hit(no2,'Fm',(TB,TU),.35,98)
f=s('a8')-.05;st=w('a8','still')-.05;line(f,st-.05,'F Bb C7 F',.13,68,CL,B2);hit(st,'Fm',(TB,TU),.3,96);wah(st+.4,-2)
f=s('a9')-.05;x9=w('a9','and')-.1;th=w('a9','throws')-.05;back(f,x9,'Fm C7',.2,'pad',OR,None,62,per=5);roll(x9,th,38,24,86,.06);hit(th,'Fm',(TB,TU,TP),.4,98);wah(th+.3)
f=s('a10')-.05;line(f,s('a11')-.1,'F C7',.13,76,TP,SAINT)
f=s('a11')-.05;dirge(f,w('a11','trash')-.05);n(TU,w('a11','trash')-.02,29,1.2,84);mel(CL,w('a11','trash')+.05,D-.05,'c5 f5 a5 c6:4',.13,66,1,loop=False)
mus=render_score()
put(a1+.05,whoosh(.4),.3);put(fo,clang(420,.6),.3);rep(fo,s('a2')-.1,.07,lambda:clang(S.uniform(2200,3600),.25),.05,.5)
rep(s('a2'),s('a3')-.1,.45,lambda:paper(.35),.28);put(w('a3','empty')-.1,clack(),.4);put(w('a3','8000')-.1,chime(1170),.13)
put(d,gullc(),.12);put(k,thunk(75),.7);put(k+.05,clang(300,.5),.25)
for i in range(7):put(e+i*.2,tones([500+i*140],.07),.12)
rep(g,s('a6')-.1,.08,lambda:clang(S.uniform(2200,3600),.25),.045,.6);put(w('a5','hundreds')-.2,gasp(),.25)
for q in(no,no2,st):put(q,thunk(150),.8);put(q,clack(),.3);put(q+.02,vox(230,150,.35,.4),.22)
rep(s('a8'),st-.1,.12,lambda:tones([1600],.02),.10,.5);rep(w('a8','ai')-.1,st-.1,.3,lambda:tones([900,1500],.05),.09)
for i in range(4):put(th+i*.28,thunk(190),.8);put(th+i*.28,clack(),.3)
put(th+.1,paper(.5),.35);rep(s('a10'),s('a11')-.1,.1,lambda:clang(S.uniform(2000,3400),.25),.05,.4);put(s('a10')+.4,gullc(),.1)
put(s('a11'),wind(D-s('a11')-.1,300),.12);put(w('a11','trash')+.05,chime(1170),.12)
finish(mus,.05,.35)
