import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# shakuhachi, koto and taiko over low strings in E minor pentatonic; wind and insects; a plain piano line when the order is read
SH,KO,TK,ST,CB,PN,HN=0,1,2,3,4,5,6
for c,p,r in((SH,77,85),(KO,107,60),(TK,116,70),(ST,49,75),(CB,43,60),(PN,0,70),(HN,60,75),(9,48,60)):prog(c,p,r)
def tai(a,b,u,pat='X..x.xx.',v=88):
    t=a;i=0
    while t<b-.05:
        q=pat[i%len(pat)]
        if q!='.':n(TK,t,40 if q=='X' else 47,.4,v if q=='X' else v-24)
        t+=u;i+=1
tai(.02,s('a2')-.1,.17);mel(SH,.02,s('a2')-.15,'e5:4 g5:1 a5:3 b5:6 a5:1 g5:1 e5:6 d5:2 e5:6',.17,84,loop=False);back(.02,s('a2')-.1,'Em C',.17,'pad',CB,ST,56)
back(s('a2')-.05,s('a3')-.1,'Em Am C D',.21,'pad',CB,ST,48);mel(KO,s('a2')-.05,s('a3')-.1,'e4 b4 e5 g5 b5 g5 e5 b4 a4 e5 a5 b5 d6 b5 a5 e5',.21,76)
b=s('a3')-.05;tai(b,s('a4')-.1,.15,'X.x.X.xx',84);mel(HN,b,s('a4')-.1,'e3:4 b3:4 a3:2 g3:2 b3:6',.15,76,loop=False);hit(w('a3','never')-.05,'Em5' if 0 else 'E5',(HN,CB),.8,84,False)
back(s('a4')-.05,s('a5')-.1,'C D',.17,'pad',CB,ST,54);mel(KO,s('a4')-.05,s('a5')-.1,'b5 a5 g5 e5 d5 e5 g5 a5',.085,68)
for a in('a5','a7'):n(TK,w(a,'trick')-.05,38,.6,96);n(KO,w(a,'trick')-.05,52,.6,88);n(KO,w(a,'trick')+.05,53,.6,76)
mel(KO,s('a5')-.05,w('a5','trick')-.1,'e4:2 g4:2 a4:2',.17,70)
back(s('a6')-.05,s('a7')-.1,'Am Em',.19,'pad',CB,ST,56);mel(SH,s('a6')-.05,s('a7')-.1,'c5:3 b4 a4:4 g4:3 a4 b4:6',.19,72,loop=False)
c=s('a8')-.05;back(c,s('a9')-.2,'Em Bm C Am',.24,'pad',CB,ST,66,c0=57);mel(SH,c,s('a9')-.3,'b4:3 a4 g4:4 f#4:3 g4 e4:8',.26,76,loop=False)
for i in range(5):n(TK,c+i*1.05,36,.8,60-i*4)
d=s('a9')-.05;back(d,s('a10')-.1,'G D Em C',.16,'arp',CB,KO,62,c0=67);tai(d,s('a10')-.1,.16,'x..x..x.',62);mel(SH,d,s('a10')-.1,'d5:2 e5:2 g5:4 a5:3 g5 b5:6',.16,74)
f=s('a10')-.05;back(f,s('a11')-.1,'Em Am',.22,'pad',CB,ST,50);mel(KO,f,s('a11')-.1,'e4:2 g4 b4 a4:2 g4:2 e4:2 d4 e4:3',.22,66)
g=s('a11')-.05;back(g,s('a12')-.1,'C G Am D',.18,'oom',CB,KO,54,c0=64);mel(PN,g,s('a12')-.1,'e5:2 g5 c6:3 b5:2 g5:2 d5:4',.18,60)
h=s('a12')-.05;back(h,s('a13')-.15,'Em C',.3,'pad',CB,ST,46);tai(h,s('a13')-.4,.42,'X.x.',50)
z=s('a13')-.05;back(z,D-.7,'C D Em C G',.18,'pad',CB,ST,66,per=6,c0=62);mel(PN,z,D-.7,'g5:3 a5 b5:2 d6:4 b5:2 a5:2 g5:4',.18,70,loop=False);mel(SH,z+.2,D-.7,'g4:6 b4:4 a4:2 e5:8',.18,64,loop=False);n(CB,D-.7,40,.6,60);n(ST,D-.7,64,.6,56)
mus=gate(render_score(),[(e('a7')+.12,c-.05,.12)])
def bugs(a,b,g=.02):x=tt(b-a);put(a,fade(bp(noise(b-a),4200,5600)*(.5+.5*np.sin(2*np.pi*11*x)),.2,.3),g)
bugs(0,s('a4'));bugs(s('a5'),c,.016);bugs(s('a9'),s('a11'),.02);bugs(s('a12'),D,.018)
feet(s('a2'),s('a3')-.1,.38,.18,150);put(s('a4')-.05,plane(s('a5')-s('a4')+.3,70),.20);rep(s('a4')+.6,s('a5')+.2,.2,lambda:paper(.4),.16,.6)
put(s('a5'),paper(.4),.3);put(s('a6'),paper(.4),.3);put(w('a6','letters'),paper(.4),.3);put(w('a7','trick')-.02,paper(.35),.5);put(w('a7','trick')+.05,bp(noise(.2),1500,6000)*np.exp(-tt(.2)*18),.3)
put(c,wind(s('a9')-c,350),.12);put(f,fires(s('a11')-f),.12);put(g+.1,chime(1568,.9),.08);put(h,paper(.5),.2)
p=w('a13','puts');put(p+.85,thunk(110),.6);put(p+.88,clack(),.3);put(p+1.4,bird(2700),.06,.5)
finish(mus,.05,.6)
