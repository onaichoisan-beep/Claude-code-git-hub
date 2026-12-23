import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# fife-and-drum jig in D against a pompous oboe minuet; the two armies trade phrases, end in one tavern reel, then a last post for the pig
FI,OB,HN,TU,AC,ST,TP=0,1,2,3,4,5,6
for c,p,r in((FI,72,55),(OB,68,55),(HN,60,60),(TU,58,40),(AC,21,50),(ST,48,60),(TP,56,75),(9,48,50)):prog(c,p,r)
J='d5 f#5 a5 d6 a5 f#5 | g5 b5 g5 e5 g5 e5 | c#5 e5 a5 g5 e5 c#5 | d5 e5 f#5 d5:3'
def jig(a,b,u=.12,ch='D G A7 D',v=70,m=J,c=FI,mv=84):
    back(a,b,ch,u,'waltz',TU,AC,v,per=6,c0=62)
    t=a;i=0
    while t<b-.05:n(9,t,(38,40,38,38,40,38)[i%6],.05,(54,30,40,50,30,40)[i%6]);t+=u;i+=1
    if m:mel(c,a,b,m,u,mv)
M='d5:2 g5 a5 b5 c6 d6:2 g5:2 g5:2 | e6:2 c6 d6 e6 f#6 g6:2 g5:2 g5:2'
def minu(a,b,u=.15,v=62,mv=78):
    back(a,b,'G G C G D7 G',u,'waltz',TU,ST,v,per=6,c0=62);mel(OB,a,b,M,u,mv)
o=w('a1','over')-.05;jig(.02,o);hit(o,'D',(HN,TU),.35,96);n(TU,o+.55,33,.5,90);mel(OB,o+.7,s('a2')-.1,'f#5 e5 d5:3',.13,80,loop=False)
minu(s('a2')-.05,s('a3')-.1)
back(s('a3')-.05,w('a3','again')-.1,'D A7',.16,'oom',TU,AC,58,c0=62);mel(FI,s('a3')-.05,w('a3','again')-.1,'d5 f#5 a5 f#5 b5 a5 f#5 e5',.16,66);hit(w('a3','again')-.05,'Dd7',(HN,TU),.3,86,False)
x=w('a4','shoots')+.05;roll(s('a4'),x-.05,38,40,86)
mel(TP,x+.55,s('a5')-.05,'d5:1 a4:2',.2,60,loop=False)
k=w('a5','british')-.05;mel(OB,s('a5')-.05,k,'d5 g5',.2,74);hit(k,'G',(HN,ST,TU),.5,94)
minu(s('a6')-.05,w('a6','so')-.05,.13);jig(w('a6','so'),s('a7')-.1,.11)
g=w('a7','america')-.1;back(s('a7')-.05,g,'G D7',.13,'march',TU,HN,74,dr='march');mel(OB,s('a7')-.05,g,'g5 b5 d6 b5 a5 c6 f#5 a5',.13,86);jig(g+.05,s('a8')-.1,.11,mv=90)
y=s('a8')-.05;back(y,s('a9')-.15,'Dm Bb Gm A7',.12,'march',TU,HN,82,dr='snr');mel(TP,y,s('a9')-.15,'d5:2 d5 f5 a5:4 g5:2 f5 g5 a5:4',.12,84)
z=w('a9','no')-.08;roll(s('a9')-.05,z,47,26,70,.07);hit(z,'D7',(ST,),.25,60,False)
minu(s('a10')-.05,s('a11')-.1,.16,54,70)
q=s('a11')-.05;back(q,s('a12')-.1,'D G',.24,'oom',TU,AC,50,c0=62);mel(FI,q,s('a12')-.1,'a5:3 f#5 d5:4 b4:3 d5 a4:4',.24,56)
r=s('a12')-.05;jig(r,s('a13')-.15,.095,'D G D A7',84,mv=94);mel(AC,r,s('a13')-.15,J,.095,80,tr=-12);mel(OB,r,s('a13')-.15,J,.095,66)
c=s('a13')-.05;mel(TP,c,w('a13','the')-.2,'a4 d5:2 f#5:4',.2,66,loop=False);f=w('a13','the')-.1;back(f,D-.1,'D',.2,'pad',TU,ST,56);mel(FI,f+.2,D-.2,'f#5 a5 d6:4',.16,62,loop=False)
mus=gate(render_score(),[(x-.04,x+.5,.0),(z+.3,e('a9'),.35)])
put(.6,oink(),.25);put(o+.5,oink(),.35);put(s('a2'),waves(s('a3')-s('a2')),.10);put(s('a2')+.7,gullc(),.06,.4)
rep(s('a3')+.1,w('a3','again')-.1,.35,lambda:bp(noise(.07),900,3500)*np.exp(-tt(.07)*50),.35);put(s('a3')+1.2,oink(),.3,.4)
put(x,shot(),.9);put(x+.02,boom(.8,80,6),.4);put(x+.3,vox(900,500,.3,.3,400,3000),.18,.4);put(x+.75,thunk(80),.5)
put(w('a6','arrested'),gasp(),.10);feet(w('a6','so'),s('a7')-.1,.22,.4);put(s('a7'),waves(s('a8')-s('a7')),.12);feet(g,s('a8')-.1,.22,.35)
put(y,crowd(1,1,1500),.02);put(w('a8','five'),waves(2),.10);put(w('a8','five')+.3,horn(80,1.2),.12)
put(s('a9'),waves(s('a11')-s('a9')),.08);put(w('a10','pig')-.35,oink(),.28,.4);put(s('a11'),crickets(2.6) if 0 else bird(2700),.06)
put(r,crowd(s('a13')-r),.07);put(r+.4,clang(2100,.4),.12);put(r+.4+.76,clang(2100,.4),.12);put(r,fires(1.6),.06)
put(f+.1,chime(1760,1.2),.10);put(f+.55,oink(),.22)
finish(mus,.05,.45)
