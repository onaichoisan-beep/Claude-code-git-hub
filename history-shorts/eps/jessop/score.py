import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# salon ragtime waltz in G (upright piano, violin, tuba) - turns minor for each disaster, stops dead on 'She lives'
PNO,VLN,TUB,STR,ACC,GLK,TIM,DR=0,1,2,3,4,5,6,9
for c,p,r in((PNO,3,55),(VLN,40,65),(TUB,58,50),(STR,48,85),(ACC,21,65),(GLK,9,80),(TIM,47,80),(DR,0,50)):prog(c,p,r)
B=.27
G_=(43,(59,62,67));D7=(38,(60,66,69));C_=(48,(60,64,67));Em=(40,(59,64,67));A7=(45,(61,64,67));Gm=(43,(58,62,67));Ebm=(39,(58,63,67));Cm=(36,(60,63,67));D_=(38,(57,62,66))
def oom(a,b,chs,u=B,v=62,tub=True):
    t=a;i=0
    while t<b-.06:
        bs,ch=chs[(i//3)%len(chs)]
        if i%3==0:
            n(PNO,t,bs,u*1.1,v+8);
            if tub:n(TUB,t,bs,u*.9,v)
        else:
            for p in ch:n(PNO,t,p,u*.45,v-12)
        t+=u;i+=1
A=[(71,1),(74,1),(79,.5),(78,.5),(76,1),(74,1),(71,1),(72,1),(76,1),(81,1),(78,2),(74,1),(71,1),(74,1),(79,1),(83,1),(81,.5),(79,.5),(76,1),(74,.5),(76,.5),(78,1),(81,1),(79,3)]
def mel(ch,a,notes,u=B,v=74,lim=99,tr=0):
    t=a
    for p,l in notes:
        if t>=lim-.05:break
        if p:n(ch,t,p+tr,min(l*u*.92,lim-t),v)
        t+=l*u
def tense(a,b,roots,u=.15,v=62):
    t=a;i=0
    while t<b-.04:
        r=roots[(i//8)%len(roots)];n(STR,t,r+(12,13,12,15,12,13,12,11)[i%8],u*.8,v+(12 if i%4==0 else 0));n(STR,t,r+24+(0,1,0,3,0,1,0,-1)[i%8],u*.8,v-16)
        if i%4==0:n(TIM,t,r if r>=36 else r+12,.3,v-4)
        t+=u;i+=1
def hit(t,r=31,v=108):
    for p in(r,r+12,r+19,r+24,r+25):n(PNO,t,p,1.4,v-8);
    n(TIM,t,r+12,1.2,v);n(STR,t,r+12,1.0,v-14);n(STR,t,r+13,1.0,v-20)
z=s('a3')+.62-.08
oom(.02,s('a2')-.12,[G_,Em,C_,D7]);mel(PNO,.02,[(p+12,l) for p,l in A],v=70,lim=s('a2')-.12)
oom(s('a2')-.06,s('a3')-.08,[G_,G_,A7,D7]);mel(VLN,s('a2')-.06,[(74,2),(79,1),(83,2),(81,1),(79,1),(78,1),(76,1),(74,2),(71,1),(76,3)],v=72,lim=s('a3')-.08)
tense(s('a3')-.06,z,[31],.12,60);hit(z,31,112)
oom(s('a4')+.34,s('a5')-.1,[G_],B,58);mel(PNO,s('a4')+.34,[(83,1),(86,1),(91,1)],v=70)
k=w('a5','the')-.08
oom(s('a5')-.05,k,[C_,G_,A7,D7]);mel(ACC,s('a5')-.05,[(76,1),(79,1),(84,1),(83,2),(79,1),(81,1),(85,.5),(83,.5),(81,1),(78,2)],v=70,lim=k)
for p in(43,50,58,62,67):n(STR,k,p,s('a6')-k,52)
n(TIM,k,31,1.2,64);mel(GLK,k+.1,[(86,1),(82,1),(79,1)],.3,56)
# lifeboat lullaby: glockenspiel + soft strings
a=s('a6')-.05;e=s('a7')-.12
for i,(r,ch) in enumerate((Gm,Ebm,Cm,D_)):
    t=a+i*(e-a)/4;d=(e-a)/4
    n(STR,t,r,d,40)
    for p in ch:n(STR,t,p,d,36)
mel(GLK,a,[(74,1),(79,1),(82,1),(79,2),(75,1),(72,1),(75,1),(79,1),(78,3)],(e-a)/12,58);mel(VLN,a,[(74,3),(75,3),(72,3),(74,3)],(e-a)/12,46)
m=s('a8')+.42-.08
oom(s('a7')-.05,s('a8')-.1,[G_,C_,D7,G_,Em,A7,D7]);mel(VLN,s('a7')-.05,[(83,1),(81,1),(79,1),(76,2),(79,1),(78,1),(81,1),(84,1),(83,3),(79,1),(83,1),(88,1),(85,2),(81,1),(78,2)],v=72,lim=s('a8')-.1)
tense(s('a8')-.08,m,[31],.11,60);hit(m,29,116)
tense(s('a9')-.05,w('a9','spinning')-.06,[31,32,34],.135,70);tense(w('a9','spinning')-.06,s('a10')-.1,[36,37],.115,82)
a=s('a10')-.08
for i,p in enumerate((67,70,74,79,82,86,91)):n(VLN,a+i*.06,p,.1,80);n(PNO,a+i*.06,p,.1,72)
u=s('a11')+.42-.08;n(STR,s('a11')-.1,43,1.6,40);n(STR,s('a11')-.1,44,1.6,34);hit(u,31,88);mel(GLK,u+.1,[(98,.5),(97,.5),(95,.5),(94,.5),(91,1)],.16,60)
for i,p in enumerate((67,71,74,79,83,86)):n(PNO,s('a12')-.02+i*.045,p,1.0-i*.04,80)
n(GLK,s('a12')+.3,91,.8,66)
a=s('a13')-.05;oom(a,w('a13',3)-.06,[G_,D7],B,64)
for x,p in((a,67),(a+.2,71),(a+.4,74)):n(ACC,x,p,.5,80);n(ACC,x,p+12,.5,70)
h=w('a13',3)-.06
for i in range(3):n(PNO,h+i*.12,(79,83,86)[i],.12,84)
oom(h+.36,w('a13','one')-.06,[C_,D7],B,64);mel(PNO,h+.36,[(88,1),(86,1),(84,1)],v=76,lim=w('a13','one')-.06)
o=w('a13','one')-.06;oom(o,s('a14')-.08,[G_,D7]);mel(VLN,o,[(83,1),(86,1),(91,2)],v=80,lim=s('a14')-.05)
oom(s('a14')-.05,s('a15')-.1,[G_,Em,C_,D7],.25,64);mel(PNO,s('a14')-.05,[(p+12,l) for p,l in A],.25,76,s('a15')-.1);mel(ACC,s('a14')-.05,[(71,3),(76,3),(72,3),(74,3)],.25,56,s('a15')-.1)
b=s('a15')
for p in(43,59,62,67):n(PNO,b,p,.3,84)
g=s('a15')+.62-.08
for i in range(8):n(VLN,g+i*.06,86-i*2,.09,70)
E=D-.42
for p in(38,60,66,69):n(PNO,E-.28,p,.2,82)
for p in(31,43,59,67,71,79):n(PNO,E,p,.4,94)
n(TUB,E,43,.35,84)
mus=render_score();mus=gate(mus,[(u-.02+1.0,s('a12')-.03,.0),(s('a15')+.42,g-.03,.0)])
def sea(d,g=1):
    y=bp(noise(d),180,1500);x=tt(d);return y*(.6+.4*np.sin(2*np.pi*.32*x+1))*g
def horn(d=1.3,f=98):
    x=tt(d);y=sum(np.sin(2*np.pi*f*k*x+.3*np.sin(2*np.pi*5*x))/k**.8 for k in range(1,9));y=lp(y,900);return fade(y/np.max(abs(y)),.09,.25)
def scr(d=.7,f=640):
    x=tt(d);q=f*(1+.3*np.sin(np.pi*x/d));y=(np.cumsum(q)/SR)%1-.5;return bp(y,500,3200)*np.sin(np.pi*x/d)**.5
put(.0,fade(sea(s('a6'),1),.05,.3),.05);put(.1,horn(1.1,110),.10,.3)
for c in(.42,.55):put(w('a1','you')-.06+c,scr(.55,620 if c<.5 else 900),.09,.4)
for i in range(7):put(w('a1','you')+.4+i*.11,step(.1,120),.5,.2+i*.09)
put(s('a2')-.05,horn(1.5,92),.17,-.2);put(w('a2','violet')+.7,chime(2093,.5),.03)
put(z-.35,whoosh(.4,120,900),.16);put(z,boom(.9,44,4),.4);put(z,clang(95,.8),.25);put(e3:=s('a4')-.42,boom(1.5,44,2.6),.6);put(z+.1,creak(1.0,70),.5);put(z+.05,splash(1.0),.30)
put(s('a4')-.02,creak(.6,90),.35);
for i in range(4):put(s('a4')+.04+i*.07,plink(1500+i*130,.12),.10)
put(s('a4')-.08+.42,thunk(300),.4);put(s('a4')-.08+.42,chime(2349,.6),.05)
for i in range(int((w('a5','the')-s('a5'))/.185)):put(s('a5')+i*.185,step(.09,150),.38)
put(k,horn(1.2,82),.15,-.3);put(k,fade(sea(s('a7')-k),.2,.3),.05);put(k,fade(bp(noise(s('a7')-k),200,700),.3,.4),.018)
for i in range(4):put(s('a6')+.3+i*.95,fade(bp(noise(.5),400,2200),.15,.25),.07,(-1)**i*.3)
put(s('a6')+.6,creak(1.6,55),.14,-.3)
put(s('a7')-.05,horn(1.2,104),.13,.2);put(s('a7'),fade(sea(D-s('a7')-2.2),.2,.3),.045)
put(m,boom(.8,40,5),.35);put(m+.38,boom(2.2,40,2.0),1.0);put(m+.3,splash(1.6),.5);put(m+.1,rumble(1.6,25,110),.2)
P0,P1=s('a9')-.05,s('a10')-.1
d=P1-P0;x=tt(d);sw=.55+.45*np.sin(2*np.pi*(9*3/6.283)*x);put(P0,fade(bp(noise(d),90,900)*sw,.1,.08),.22);q=w('a9','spinning')-.06;put(q,fade(rumble(P1-q,28,140),.05,.08),.28);put(P0,fade(rumble(d,30,90),.2,.1),.10)
for i in range(4):put(P0+.15+i*.55,scr(.5,R.uniform(620,980)),.06,(-1)**i*.4)
put(s('a10')-.02,whoosh(.6,300,1600),.16);put(s('a10')-.08+.72,splash(1.0),.6)
v=s('a11')-.12;put(v,fade(lp(noise(s('a12')-v),380),.05,.1),.10);
for i in range(16):put(v+R.uniform(.05,1.2),plink(R.uniform(260,620),.16),.10,R.uniform(-.6,.6))
put(u,thunk(75),1.0);put(u,clang(150,.9),.25)
put(s('a12')-.05,splash(.9),.5)
for i in range(3):put(s('a13')-.05+i*.2,horn(.55,(98,123,147)[i]),.12,(i-1)*.5);put(h+i*.12+.16,thunk(150+i*20),.5,(i-1)*.4)
put(o,chime(1568,1),.06)
for i in range(int((s('a15')-s('a14'))/.185)):put(s('a14')+i*.185,step(.09,150),.38)
put(g-.02,scr(.8,560),.16,.3);put(g,step(.1,110),.8,.2);put(g+.02,thunk(190),.45,.2);put(min(g+.75,D-.4),splash(.9),.42,.3)
finish(mus,.045,.3)
