import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# "Silent Night" (Gruber 1818, public domain), own arrangement: celesta, harmonica, small choirs, strings
CEL,CHO,HRM,STR,CEL2,GTR,TIM,BRS,VLN=0,1,2,3,4,5,6,7,8
for c,p,r in((CEL,8,95),(CHO,52,100),(HRM,22,70),(STR,48,95),(CEL2,42,85),(GTR,24,60),(TIM,47,80),(BRS,57,80),(VLN,40,85)):prog(c,p,r)
u=.40
P1=[(67,1.5),(69,.5),(67,1),(64,3)]
P2=[(74,2),(74,1),(71,3),(72,2),(72,1),(67,3)]
P3=[(69,2),(69,1),(72,1.5),(71,.5),(69,1),(67,1.5),(69,.5),(67,1),(64,3)]
P5=[(74,2),(74,1),(77,1.5),(74,.5),(71,1),(72,3),(76,3),(72,1.5),(67,.5),(64,1),(67,1.5),(65,.5),(62,1),(60,4)]
C_,G7,F_,Am=(48,55,60,64),(43,53,59,62),(41,53,57,60),(45,52,57,60)
def pad(t,ch,d,v=44,c=STR):
    for p in ch:n(c,t,p,d,v)
def pick(a,b,chs,uu,v=48):
    t=a;i=0
    while t<b-.05:
        ch=chs[(i//6)%len(chs)];n(GTR,t,(ch[0],ch[1],ch[2],ch[3],ch[2],ch[1])[i%6],uu*1.6,v+(8 if i%6==0 else 0));t+=uu;i+=1
def mel(c,t,notes,uu,v,lim=99,tr=0):
    for p,b in notes:
        if t>lim-.1:break
        n(c,t,p+tr,min(b*uu*.98,lim-t),v);t+=b*uu
    return t
# hook: warm statement
pad(.02,C_,2.5,46);pad(2.5,F_,1.2,46);pad(3.7,C_,1.2,44);mel(CEL,.1,P1,.4,74,99,12);mel(CEL,2.5,[(69,1.5),(72,.5),(71,.5),(69,.5),(67,2)],.36,70,99,12);pick(.1,4.7,[C_,C_,F_,C_],.2,42)
# Christmas Eve: one bare celesta
a=s('a2')-.05;pad(a,(48,55),3.0,34);mel(CEL,a+.15,[(76,1.5),(74,1.5),(72,3)],.42,56,99,12)
a=s('a3');k=w('a3','and')-.06;pad(a,(45,52,60),k-a,36);mel(CEL,a+.2,[(72,1),(76,1),(79,1),(84,3)],.4,54,k)
# Germans sing, British answer
q=s('a4')-.1;d=(q-k)/6.2
mel(CHO,k,P1,d*1.0,84,q,-12);mel(CHO,k,[(p-3 if p!=64 else 60,b) for p,b in P1],d,66,q,-12);pad(k,C_,q-k,30)
z=s('a5')-.25;d=(z-q)/6.2
mel(CHO,q,P1,d,88,z,0);mel(HRM,q,P1,d,64,z,0);mel(CHO,q,[(60,3),(60,3)],d,60,z);pad(q,C_,z-q,34)
# the climb: almost nothing
a=s('a5')-.05;b=s('a7')-.2
for p in(57,64):n(VLN,a,p,s('a6')-a,40)
for p in(55,62):n(VLN,s('a6')-.05,p,b-s('a6'),42)
# friendship: full
a=s('a7')-.1;b=s('a8')-.1;x=(b-a)/12
for i,ch in enumerate((G7,C_,F_,C_)):pad(a+i*3*x,ch,3*x,56)
mel(VLN,a,P2,x,82,b);mel(CEL,a,P2,x,66,b,12);pick(a,b,[G7,C_,F_,C_],x/2,54)
# burial: solo cello
a=s('a8');b=s('a9')-.1;x=(b-a)/6
pad(a,(45,52),b-a,34);mel(CEL2,a,[(57,1.5),(60,.5),(59,1),(57,3)],x,72,b)
# football: skipping version
a=s('a9')-.05;b=s('a10')-.1;x=(b-a)/12
for i in range(12):
    ch=(C_,G7,C_,G7)[i//3];n(GTR,a+i*x,ch[0] if i%3==0 else ch[2],x*.5,64);n(GTR,a+i*x,ch[3],x*.4,50) if i%3 else None
mel(HRM,a,[(79,1),(81,.5),(79,.5),(76,1),(74,1),(77,.5),(74,.5),(71,1),(72,1),(76,.5),(72,.5),(67,1),(71,1),(74,1),(79,1)],x,78,b)
# general
a=s('a10')-.05;b=s('a11')-.1
for i in range(6):n(BRS,a+i*.24,(43,43,46,43,48,46)[i],.2,64);n(TIM,a+i*.24,43,.2,70)
st=s('a10')-.08+1.21
n(TIM,st,36,1.5,100);n(BRS,st,31,1.6,72);n(BRS,st,43,1.6,66);pad(st+.5,(43,46,50),b-st-.4,38)
# war goes on
a=s('a11')-.05;b=s('a12')-.15
for p in(36,43,44):n(STR,a,p,b-a,46)
n(CEL2,a+.3,48,b-a-.4,50)
# end: last phrase, big and slow
a=s('a12')-.05;x=(D-.15-a)/12.6
for i,ch in enumerate((F_,C_,G7,C_)):pad(a+i*3*x,ch,3*x+(.6 if i==3 else 0),52)
fin=[(72,1.5),(76,1.5),(72,1.5),(67,.5),(64,1),(67,1.5),(65,.5),(62,1),(60,4)]
mel(CEL,a,fin,x,76,99,12);mel(CHO,a,fin,x,72,99,0);mel(VLN,a+6*x,[(67,1.5),(65,.5),(62,1),(64,4)],x,56,99,12)
mus=render_score();mus=gate(mus,[(s('a6')+.05,s('a7')-.14,.5)])
def wind(d,g=1):
    x=tt(d);return bp(noise(d),200,900)*(.55+.45*np.sin(2*np.pi*.23*x+2))*g
put(0,fade(wind(s('a7')),.3,.6),.028);put(s('a8'),fade(wind(e('a8')-s('a8')+.5),.3,.3),.045);put(s('a11')-.1,fade(wind(2.9),.2,.3),.05);put(s('a12'),fade(wind(D-s('a12')-.1),.5,.6),.02)
for t in(.25,.95):put(t,step(.1,90),.12)
put(s('a3')+.95,thunk(190),.35);
for i in range(3):put(s('a3')+1.1+i*.12,plink(1900+i*200,.12),.03)
a=s('a5')-.1
for i in range(4):put(a+.25+i*.28,step(.13,85),.45);put(a+.25+i*.28,fade(bp(noise(.18),700,3000),.02,.1),.06)
for i in range(3):put(a+1.75+i*.42,step(.13,80),.5)
put(s('a6')+.45,clack(),.25,-.3);put(s('a6')+.62,clack(),.22,.3)
for i in range(5):put(s('a7')+.2+i*.33,fade(bp(noise(.12),500,2400),.02,.06),.05)
put(w('a7','buttons'),chime(2637,.5),.05);put(w('a7','tobacco')-.1,clang(900,.25),.09)
for i in range(4):put(F9:=s('a9')-.08+i/1.15,thunk(120),.55,(-.4,.4,0,.4)[i])
put(st,thunk(70),1.1);put(st,boom(.5,60,7),.22)
for i,q in enumerate((.35,1.05,1.7,2.35)):put(s('a11')-.08+q,boom(1.6,40,2.6),.33,(-.5,.4,-.2,.6)[i])
finish(mus,.058,.7)
