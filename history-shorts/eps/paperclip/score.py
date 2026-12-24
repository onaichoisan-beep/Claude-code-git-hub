import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# whistled indie-folk stomp in G: whistle, steel guitar, glockenspiel, upright bass, claps; each trade moves the tune up a key
WH,GT,GL,BS,EG,ST=0,1,2,3,4,5
for c,p,r in((WH,78,50),(GT,25,35),(GL,9,55),(BS,32,20),(EG,30,40),(ST,48,60),(9,0,30)):prog(c,p,r)
U=.15
def fol(a,b,ch,u=U,v=66,clap=1,tr=0):
    i=0;t=a;cs=ch.split()
    while t<b-.05:
        k=i%8;x=cs[(i//8)%len(cs)];p=voic(x,60);r=bass(x)
        if k%4==0:n(BS,t,(r if k==0 else r+7 if r<43 else r-5)+tr,u*1.6,v+8)
        if k in(0,2,3,5,6):[n(GT,t+j*.012,q+tr,u*.9,v-(0 if k in(2,6) else 8)) for j,q in enumerate(p)]
        if clap:
            if k in(0,4):n(9,t,36,.1,v+12)
            if k in(2,6):n(9,t,39,.1,v+4)
        t+=u;i+=1
A='d5 g5 b5:2 a5 g5 a5:2 | b5 a5 g5:2 e5:2 d5:2 | e5 g5 c6:2 b5 a5 b5:2 | a5 g5 f#5 a5 g5:4'
B='b5:2 d6 b5 a5:2 g5:2 | c6:2 e6 c6 b5:2 a5:2'
a1=.02;en=w('a1','ended')-.35
fol(a1,en,'G C',.145,70,0);mel(WH,a1,en,A,.145,84);hit(en,'G',(GT,ST),.4,88);fol(en+.05,s('a2')-.1,'C D',.145,76);mel(WH,en+.05,s('a2')-.1,B,.145,90);mel(GL,en+.05,s('a2')-.1,B,.145,60)
b=s('a2')-.05;bt=w('a2','but')-.1;th=w('a2','this')-.06;fol(b,bt,'G Em C D',.16,58,0);mel(WH,b,bt,A,.16,72);mel(BS,bt,th,'d3 c3 b2 a2',.2,70,loop=False);n(GL,th,pit('d6'),.6,84);n(GL,th+.12,pit('g6'),.8,80)
def trade(a,k,b,tr,ch='G C'):
    fol(a,b,ch,.14,68,1,tr);mel(WH,a,k-.05,'d5 g5 b5 g5 a5 b5',.14,80,tr=tr);[n(GL,k+i*.07,pit(q)+tr,.3,86) for i,q in enumerate(('g5','b5','d6','g6'))];mel(WH,k+.3,b,'b5 a5 g5:4',.14,82,tr=tr,loop=False)
t3=s('a3')-.05;trade(t3,w('a3','pen'),s('a4')-.1,0)
t4=s('a4')-.05;m4=w('a4','#6') if 0 else w('a4','doorknob')+.55;trade(t4,t4+.85,m4,2,'G D');trade(m4,m4+.9,s('a5')-.1,4,'C G')
t5=s('a5')-.05
for i,(q,tr) in enumerate(((w('a5','generator')-.2,5),(w('a5','party')-.35,7),(w('a5','snowmobile')-.35,9))):
    z=(w('a5','party')-.4,w('a5','snowmobile')-.4,s('a6')-.1)[i];fol(q,z,'G',.125,76,1,tr-12);mel(WH,q,z,'g5 b5 d6 b5 c6 a5 b5 g5',.125,84,tr=tr-5);mel(GL,q,z,'g5 b5 d6 b5 c6 a5 b5 g5',.125,60,tr=tr-5)
t6=s('a6')-.05;rs=w('a6','rock')-.6;fol(t6,rs,'G Em',.14,64);mel(WH,t6,rs,A,.14,74);back(rs,s('a7')-.05,'E5 G5 A5 G5',.13,'rock',BS,EG,84,per=4,c0=52,dr='rock',DRv=92)
t7=s('a7')-.05;fo=w('a7','for')-.08;back(t7,fo,'E5',.13,'rock',BS,EG,78,c0=52,dr='rock');mel(GL,fo,s('a8')-.05,'g6 d6 b5 g5 a5 b5 d6 g6',.14,74);n(ST,fo,55,1.1,52);n(ST,fo,71,1.1,48)
t8=s('a8')-.05;hit(t8,'Em',(GT,),.2,86);back(t8+.1,s('a9')-.1,'Em Cm',.17,'pad',BS,ST,60,per=5);mel(WH,t8+.3,s('a9')-.1,'b5 bb5 a5 ab5 g5:3',.17,74,loop=False)
t9=s('a9')-.05;tz=w('a9','thousands')-.08;back(t9,tz,'C D',.15,'arp',BS,GT,60);mel(GL,t9,tz,'e6 g6 c6 g6 d6 a6 f#6 a6',.15,62);hit(tz,'G',(ST,GT),.6,90);mel(GL,tz,s('a10')-.1,'g5 b5 d6 g6 b6 g6 d6 b5',.09,74)
t10=s('a10')-.05;trade(t10,t10+.8,s('a11')-.1,2,'D G')
t11=s('a11')-.05;hy=w('a11','they')-.1;fol(t11,hy,'C G C D',.145,72);mel(WH,t11,hy,B,.145,84);roll(hy-.6,hy,38,24,76,.06);fol(hy,s('a12')-.1,'G D',.14,80);mel(WH,hy,s('a12')-.1,A,.14,92);mel(GL,hy,s('a12')-.1,A,.14,64);mel(ST,hy,s('a12')-.1,'g4:8 a4:8',.14,60)
z=s('a12')-.05;pc=w('a12','paperclip')-.3
for q in(z,w('a12','one')-.05):hit(q,'G' if q==z else 'C',(GT,ST),.25,92)
fol(pc,D-.45,'D G',.14,78,1);mel(WH,pc,D-.4,'d5 f#5 a5 d6 b5:4',.14,92,loop=False);mel(GL,pc,D-.3,'d5 f#5 a5 d6 b5 d6 g6:3',.14,72,loop=False)
mus=render_score()
put(a1+.05,tones([2300,3100],.03),.10);put(en,crowd(1.2),.22);put(en,whoosh(.4),.25);put(w('a2','wants')-.1,plink(900),.3);put(bt,vox(260,170,.4,.4,300,1500),.10);put(th,tones([2300,3100],.03),.12)
for q in(w('a3','pen'),t4+.85,m4+.9,t10+.6):put(q-.15,whoosh(.3),.25);put(q,plink(1050),.35)
put(w('a4','stove')+.1,fade(bp(noise(.6),600,3000),.02,.3),.15);g=w('a5','generator')-.2;put(g+.25,thunk(80),.7);put(g+.3,eng(.75,38),.35)
g=w('a5','party')-.25;put(g+.25,thunk(110),.6);put(g,crowd(.7),.25);g=w('a5','snowmobile')-.35;put(g,eng(1.2,50,95),.4);put(rs,crowd(s('a7')-rs),.25);put(fo,chime(1568),.10)
put(t8+.1,gasp(),.4);put(t8+.4,crowd(1.3),.28);put(tz,chime(1318),.10);put(t10+1.0,clack(),.6);put(t10+.1,clack(),.5);put(t11,crowd(hy-t11),.18);put(hy+.6,clang(2100,.5),.14);put(hy+.3,crowd(1.3),.3);put(pc,tones([2300,3100],.03),.12);put(pc+.3,crowd(1.1),.2)
finish(mus,.05,.35)
