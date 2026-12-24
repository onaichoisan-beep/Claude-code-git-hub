import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# music-box lullaby waltz in G with harp and strings; a mouse bossa nova in the middle; the tune drifts out of tune when Earth wobbles
MB,HP_,ST,VC,NG,FLT,BS,CH_=0,1,2,3,4,5,6,7
for c,p,r in((MB,10,70),(HP_,46,65),(ST,48,75),(VC,42,60),(NG,24,40),(FLT,75,55),(BS,32,20),(CH_,52,80),(9,0,30)):prog(c,p,r)
U=.19
L1='d6:2 b5 g5:3 e6:2 c6 a5:3 d6:2 c6 b5:2 a5 g5:6'
def lul(a,b,ch='G C D7 G',u=U,v=60,tune=L1,m=MB,tr=0,o=0):
    back(a,b,ch,u,'arp',None,HP_,v,per=6,c0=62);back(a,b,ch,u,'pad',VC,ST,v-14,per=6)
    if tune:mel(m,a+o,b,tune,u,v+14,.95,tr)
a1=.02;x=w('a1','disappears')+.1
lul(a1,x,'G',.17,64);n(MB,x+.05,pit('c#6'),.9,70);n(ST,x,37,1.0,64);n(ST,x,43,1.0,54)
b=s('a2')-.05;r=w('a2','really')-.1;back(b,r,'Em',.2,'pad',VC,ST,54,per=6);mel(MB,b,r,'b5:2 g5 e5:3',.2,56);n(VC,r,28,1.0,44)
c=s('a3')-.05;hi=w('a3','high')-.1;lul(c,hi,'Am D7',.19,56,'c6:2 b5 a5:3 f#5:6');back(hi,s('a4')-.1,'G Eb',.21,'pad',VC,ST,58,per=6);mel(FLT,hi,s('a4')-.1,'d6:2 c6 b5:2 bb5 a5:2 g5 eb5:4',.2,64,1,loop=False)
d=s('a4')-.05;nw=w('a4','now')-.1;lul(d,nw,'C G Am D7',.18,60,'e6:2 d6 c6:2 e6 d6:2 b5 g5:3 c6:2 b5 a5:2 c6 a5:6');back(nw,s('a5')-.1,'Cm G',.2,'pad',VC,ST,52,per=6);mel(MB,nw,s('a5')-.1,'eb6:2 d6 c6:2 g5 b5:4',.17,60,loop=False)
e=s('a5')-.05;so=w('a5','so')-.08;mel(9 if 0 else BS,e,so,'g2:2 r f#2:2 r e2:2 r',.13,72,.6);mel(FLT,e+.1,so,'g4:2 f#4:2 r:2 e4:3',.17,60)
def bossa(a,b,ch,u=.125,v=66):
    i=0;t=a;cs=ch.split()
    while t<b-.05:
        x_=cs[(i//8)%len(cs)];p=voic(x_,62);R_=bass(x_)
        if i%8 in(0,3,4,7):n(BS,t,R_ if i%8 in(0,7) else R_+7 if R_<43 else R_-5,u*1.4,v+10)
        if i%16 in(0,3,6,10,13):[n(NG,t,q,u*1.3,v) for q in p];n(9,t,37,.05,v)
        n(9,t,70,.05,v-12+(8 if i%2 else 0))
        if i%8==0:n(9,t,36,.1,v)
        t+=u;i+=1
f=s('a6')-.05;bossa(so,f-.05,'GM7 Am7 D7',v=72);mel(FLT,so,f-.05,'b5 d6 r b5 a5 r g5 a5:2 c6 r e6 d6:2 r:1 f#6 g6 r d6 b5:2',.125,82,.8)
back(f,s('a7')-.1,'Em',.2,'pad',VC,ST,60,per=8);n(CH_,f,64,1.7,40)
g=s('a7')-.05;lul(g,s('a8')-.1,'C G D7 G',.18,60,'g5:2 a5 b5:2 d6 c6:2 b5 a5:2 b5 g5:6')
h=s('a8')-.05
t=h;i=0
while t<s('a9')-.15:
    q=[pit(z) for z in('d6','b5','g5','e6','c6','a5','d#6','c6','g#5','f6','b5','f#5')][i%12];n(MB,t,q,.3,70);n(MB,t+.012*i*.5,q+1,.2,20+i*2);t+=.16+.05*np.sin(i*1.1)*min(1,i/10);i+=1
back(h,s('a9')-.1,'Em Eb+ D+ C#d7',.23,'pad',VC,ST,56,per=4)
k=s('a9')-.05;j=w('a9','jungle')-.45;back(k,j,'Am',.17,'hab',BS,NG,58);mel(FLT,k,j,'e6 r c6 e6 r a5',.16,64,.6);mel(MB,j,s('a10')-.1,'g#6 b6 e7 g#6 b6 d#7',.15,56);back(j,s('a10')-.1,'E+',.2,'pad',VC,ST,52)
z=s('a10')-.05;m2=w('a10','its')-.1 if 0 else w('a10','holding')-.3;lul(z,m2,'C D7',.18,60,'e6:2 d6 c6:3 a5:2 b5 c6:3');back(m2,D-.1,'G',.2,'arp',VC,HP_,60,per=6,c0=62);n(CH_,m2,67,1.9,46);n(CH_,m2,71,1.9,42);mel(MB,m2,D-.1,'d6:2 b5 g5:2 d5 g5:4',.18,74,1,loop=False)
mus=render_score()
put(x,plink(1700),.3);put(x,fade(bp(noise(.35),2000,8000),.005,.3),.14);put(b,wind(2.6,260),.10);put(b+.2,tones([1800],.03),.2);rep(b,s('a3'),.42,lambda:tones([4300,4300,4300],.018,.012),.035,.7)
put(c,waves(hi-c,.5),.24);put(hi,waves(s('a4')-hi,.3),.13);put(hi+.4,plink(700),.25);put(w('a3','less')+.1,thunk(140),.35)
put(d,waves(nw-d,.35),.14);rep(d,nw,.17,lambda:step(.05,420),.14,.5);rep(nw,s('a5')-.1,.13,lambda:step(.05,420),.16,.6)
for i in range(4):put(nw+.12+i*.08,plink(900+i*120),.16)
def hoot():return np.concatenate([fade(np.sin(2*np.pi*f_*tt(q)),.03,.08) for f_,q in((390,.16),(410,.1),(385,.38))])
put(e+.1,hoot(),.22);rep(so,f-.1,.16,lambda:squeak(S.uniform(1900,2700)),.10,.6);put(w('a5','party')-.05,vox(900,1300,.3,.5,700,4000,.1),.10);put(so,clack(),.3)
put(f,boom(1.4,50,2),.25);put(w('a7','tipping')-.15,fade(vox(130,90,.7,.6,80,700,.02),.1,.3),.2);put(h,wind(3.4,320),.13);rep(h+.4,s('a9')-.2,.5,lambda:whoosh(.45),.14,.6)
rep(k,j,.35,lambda:tones([1500,2100,1700],.05,.02),.05,.6);put(j,wind(s('a10')-j,600),.22);put(j+.05,clang(3000,.4),.10);rep(j+.2,s('a10')-.1,.07,clack,.07,.2)
rep(z,D-.5,.42,lambda:tones([4300,4300,4300],.018,.012),.035,.7);put(w('a10','moon')-.1,chime(1175),.08)
finish(mus,.05,.4)
