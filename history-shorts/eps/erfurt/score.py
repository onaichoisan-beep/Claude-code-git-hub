import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# Mock-solemn medieval court in G dorian: harpsichord, shawm (oboe), recorder, tabor, church organ, choir, timpani, bells
HC,OB,RC,OR,CH,TI,BE,BN,DR,LU=0,1,2,3,4,5,6,7,9,8
for c,p,r in((HC,6,45),(OB,68,50),(RC,74,55),(OR,19,85),(CH,52,90),(TI,47,60),(BE,14,85),(BN,70,45),(DR,0,45),(LU,24,50)):prog(c,p,r)
G,Fm,C_,D_,Bb=(43,(62,67,70)),(41,(60,65,69)),(36,(60,64,67)),(38,(62,66,69)),(46,(62,65,70))
def est(a,b,q,v=66,ch=(G,Fm,G,D_,G,Bb,C_,D_),harp=True,drum=True,lute=True):   # estampie in 6/8
    i=0;t=a
    while t<b-.05:
        r,tr=ch[(i//6)%len(ch)];k=i%6
        if k in(0,3):n(BN,t,r if k==0 else r+7,q*2.4,v+6)
        if harp:n(HC,t,(tr[0],tr[1],tr[2],tr[1]+12-0,tr[2],tr[1])[k] ,q*1.4,v-6)
        if lute and k in(0,2,3,5):n(LU,t,tr[(k*2)%3]-12,q,v-10)
        if drum:
            if k in(0,3):n(DR,t,41,.1,v-2 if k==0 else v-16)
            if k in(2,5):n(DR,t,54,.05,v-26)
        i+=1;t=a+i*q
def mel(c,a,nt,q,v,b,tr=0):
    t=a
    for p,l in nt:
        if t>b-.05:break
        if p:n(c,t,p+tr,min(l*q*.93,b-t),v)
        t+=l*q
A=[(67,2),(69,1),(70,2),(69,1),(67,2),(65,1),(62,3),(65,2),(67,1),(69,1),(70,1),(72,1),(74,3),(70,1),(69,1),(67,1),(69,3),(66,3),(67,6)]
B=[(74,2),(72,1),(70,2),(72,1),(74,1),(75,1),(74,1),(72,3),(70,2),(69,1),(67,2),(69,1),(70,1),(69,1),(66,1),(67,3)]
def chord(c,t,ps,d,v):
    for p in ps:n(c,t,p,d,v)
q=.142
# hook: fanfare, then slide-whistle fall, splat organ
f=w('a1','fell')-.05;t_=w('a1','toilet')-.05
est(.02,f-.05,q,70);mel(OB,.02,A,q,84,f-.05);mel(RC,.02,A,q,66,f-.05,12)
for i in range(14):n(RC,f+i*.05,91-i*2,.06,78-i*2)
chord(OR,t_,(31,43,50,58,62,67),.55,86);n(TI,t_,31,.5,100)
# town
a=s('a2')-.05;k=w('a2','king')-.06;b=s('a3')-.12;fi=w('a2','settle')-.17
est(a,k-.05,q,58);mel(RC,a,B,q,72,k-.05,12)
chord(OB,k,(55,62,67),.2,76)
for i,(p,d) in enumerate(((67,.14),(67,.14),(74,.5))):
    for o in(0,-5,-12):n(OB,k+.02+i*.17,p+o,d,84-i*2)
chord(CH,k+.4,(55,62,67,70),fi-k-.4,60)
i=0;t=fi                      # squabble: bassoon vs oboe
while t<b:
    n(BN if i%2==0 else OB,t,((43,46,45,42)[i//2%4] if i%2==0 else (75,74,78,74)[i//2%4]),.1,80);t+=.115;i+=1
# squeeze: est. rising
a=s('a3')-.05;u=w('a3','upstairs')-.08
i=0;t=a
while t<u:n(HC,t,55+(0,3,7,10,12,10,7,3)[i%8]+i//8*2,.12,62+i//2);n(BN,t,43+i//8*2,.12,70) if i%4==0 else 0;n(DR,t,54,.04,44) if i%2 else 0;t+=.115;i+=1
for i,p in enumerate((67,71,74,79,83,86)):n(RC,u+i*.055,p,.1,78)
# rotten: creaky, sparse
a=s('a4')-.05;b5=w('a5','breaks')-.02
for i,(d,p) in enumerate(((0,43),(.32,42),(.64,41),(.96,40),(1.28,39),(1.6,38))):n(BN,a+d,p,.2,72)
for i in range(16):n(TI,a+1.0+i*.075,38,.08,34+i*3)
rt=w('a4','rotten')-.05;chord(OR,rt,(50,56,59,65),.6,58)
# BREAK 1
chord(OR,b5,(38,50,54,57,60,63),.55,92);n(TI,b5,38,.6,110)
for i in range(18):n(HC,b5+.1+i*.045,93-i*2,.06,84-i)
a6=s('a6')+.18;chord(OR,a6,(36,48,51,54,60),.5,84);n(TI,a6,36,.6,104)
an=w('a6','and')-.05;b2=[x for x in [w('a6','through')]][0]
import json
b2=[y[1] for l in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timing.json')))['lines'] if l['id']=='a6' for y in l['words']][7]-.04
for i in range(3):n(RC,an+i*.2,(70,69,68)[i],.13,62)
chord(OR,b2,(34,46,50,53,58,61),.5,92);n(TI,b2,34,.6,110)
for i in range(22):n(HC,b2+.08+i*.045,96-i*2,.06,84-i)
# pit
a=s('a7')-.05;tp=w('a7','the')-.05;n(OR,a,31,tp-a,60);n(CH,a+.1,55,tp-a-.1,50);n(CH,a+.1,58,tp-a-.1,50)
chord(OR,tp,(31,43,49,55,58),.75,88);n(TI,tp,31,.5,100);n(BN,tp+.35,34,.35,84)
# sixty people: only a bell and low organ, quiet
a=s('a8')-.08;b=s('a9')-.15
n(BE,a,55,2.0,62);n(BE,a+1.15,55,1.6,46);chord(CH,a,(43,55,58,62),b-a,44);n(OR,a,31,b-a,40)
# king in window
a=s('a9')-.05;h=w('a9','it')-.08;hd=w('a9','held')-.05
mel(RC,a,[(74,1),(0,1),(74,1),(0,3),(70,1),(69,1),(67,1),(66,2),(67,1)],.2,64,h-.1)
for i in range(int((h-a-.6)/.3)):n(LU,a+.6+i*.3,(55,62,58,62)[i%4],.25,60)
chord(OR,hd,(43,50,55,59,62,67),.5,84);n(TI,hd,43,.4,96)
# hang on: plucked waiting, ladder climbs
a=s('a10')-.05;l=w('a10','someone')-.06;b=s('a11')-.1
for i in range(int((l-a)/.24)):n(LU,a+i*.24,(55,54,55,57)[i%4],.12,66);n(BN,a+i*.24,43,.08,60) if i%2==0 else 0
for i in range(12):n(HC,l+i*.085,55+(0,2,3,5,7,9,10,12,14,15,17,19)[i],.12,66+i*2)
chord(OB,l+1.05,(67,71,74),.35,78)
# gallop off & squabble again
a=s('a11')-.05;b=s('a12')-.08;est(a,b,.105,74);mel(OB,a,B,.105,84,b);mel(RC,a,B,.105,70,b,12)
a=b+.03;c=w('a12','settled')+.38
i=0;t=a
while t<c-.05:
    n(BN if i%2==0 else OB,t,((43,46,45,42)[i//2%4] if i%2==0 else (75,74,78,74)[i//2%4]),.1,80);n(DR,t,54,.04,40);t+=.115;i+=1
chord(OR,c,(31,43,50,55,59,62,67),D-c-.05,90);n(TI,c,31,.5,104);n(BE,c,67,.6,60)
mus=render_score()
def crowd(d,g=1.):
    x=tt(d);y=np.zeros(len(x))
    for i in range(9):
        f0=R.uniform(110,210);p=np.cumsum(f0*(1+.12*np.sin(2*np.pi*R.uniform(1.5,3.5)*x+i)))/SR;y+=bp((p%1)-.5,R.uniform(350,600),R.uniform(900,1700))*(.5+.5*np.sin(2*np.pi*R.uniform(2.5,5)*x+i*2))
    return fade(y/4,.06,.12)
def crack(d=.5):
    y=np.zeros(int(SR*d))
    for i in range(26):
        j=int(R.uniform(0,d*.7)**1.3*SR);cc=bp(noise(.05),600,6500)*np.exp(-tt(.05)*110)*R.uniform(.4,1.3);y[j:j+len(cc)]+=cc[:len(y)-j]
    return y
def ahh(d):x=tt(d);y=0;
def scream(d):
    x=tt(d);y=np.zeros(len(x))
    for i in range(6):
        f0=R.uniform(330,620);p=np.cumsum(f0*(1-.45*x/d)*(1+.02*np.sin(2*np.pi*7*x+i)))/SR;y+=bp((p%1)-.5,700,2600)
    return fade(y/5,.03,.2)
def splat(big=1.):
    y=splash(.7)*1.0;z=lp(noise(.5),420)*np.exp(-tt(.5)*9)*2.2;y=y[:len(z)]+z if len(y)>len(z) else y+z[:len(y)];return y*big
def bub(f=170):x=tt(.16);return np.sin(2*np.pi*np.cumsum(f*(1+1.6*x/.16))/SR)*np.sin(np.pi*x/.16)
def fall(tb,g=1.):put(tb,crack(.6),.6*g);put(tb,boom(58,.8),.6*g);put(tb+.06,scream(.75),.20*g);put(tb+.02,fade(rumble(.9),.03,.5),.22*g)
put(.02,crowd(f-.05),.16);fall(f);put(f+.95,splat(),.6)
for i in range(9):put(s('a2')+i*.17,step(.09,130),.28,(-1)**i*.4)
put(s('a2'),bird(3000),.1,-.5);put(s('a2')+.9,ring(1.2,620) if False else chime(520,1.2),.07)
put(fi,crowd(s('a3')-.1-fi),.2)
for i in range(11):put(s('a3')+i*.15,step(.08,120),.3,-.4+i*.05)
put(s('a3')+.2,crowd(s('a4')-s('a3')-.3),.2)
put(s('a4')+.1,creak(.9,95),.42);put(rt-.05,creak(.9,70),.55);put(rt+.05,crack(.3),.22);put(s('a5')-.1,creak(.25,60),.4)
fall(b5,1.15);put(a6,boom(60,.8),.8);put(a6,crack(.4),.35);put(an+.1,creak(.6,72),.55)
fall(b2,1.15);put(b2+.98,splat(1.1),.6)
for i in range(4):put(s('a7')+.15+i*.27,bub(150+i*18),.32,(-1)**i*.4)
put(tp+.1,splat(1.),.62)
for i in range(4):put(tp+.35+i*.2,bub(130+R.uniform(0,90)),.34,R.uniform(-.5,.5))
put(s('a8'),fade(bp(noise(s('a9')-s('a8')),200,700),.4,.5),.025)
put(s('a9')+.2,fade(bp(noise(2.0),300,900),.3,.4),.05);put(hd,thunk(110),.6)
for i in range(9):put(l+.05+i*.11,clack(),.24)
put(l+1.05,thunk(140),.5)
for i in range(9):put(s('a11')-.03+i*.115,step(.08,130),.42,(-1)**i*.2)
put(s('a12')-.05,crowd(c-s('a12')),.2)
for i in range(3):put(s('a12')+.1+i*.4,fade(np.sin(2*np.pi*np.cumsum(210+25*np.sin(2*np.pi*3*tt(.4)))/SR)*(.6+.4*np.sin(2*np.pi*420*tt(.4))),.1,.15),.035,-.5)
finish(mus,.05,.35)
