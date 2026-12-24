import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# Italian tarantella in A minor/major: tremolo mandolin, accordion, nylon guitar, string bass, tambourine
MD,AC,GT,BS,ST,CE=0,1,2,3,4,5
for c,p,r in((MD,25,40),(AC,21,45),(GT,24,35),(BS,32,25),(ST,48,60),(CE,8,60),(9,0,25)):prog(c,p,r)
U=.125
def tar(a,b,ch,u=U,v=66,tam=1):
    back(a,b,ch,u,'waltz',BS,GT,v,per=6)
    i=0;t=a
    while tam and t<b-.04:n(9,t,54,.05,v-10+(18 if i%3==0 else -12));t+=u;i+=1
def trem(c,a,b,txt,u,v=76,tr=0):
    t=a;k=[x.split(':') for x in txt.split()];i=0
    while t<b-.06:
        x=k[i%len(k)];L=(float(x[1]) if len(x)>1 else 1)*u;e=min(t+L,b)
        if x[0]!='r':
            q=t
            while q<e-.03:n(c,q,pit(x[0])+tr,.07,v+(8 if q==t else -10));q+=.065
        t+=L;i+=1
T1='e5 e5 e5 f5 e5 d5 | c5 c5 c5 d5 c5 b4 | a4 b4 c5 d5 c5 b4 | c5:2 a4 a4:3'.replace('| ','')
T2='c#5 e5 a5 c#6:2 a5 b5 a5 g#5 a5:3 f#5 a5 d6 c#6:2 a5 b5:2 g#5 a5:3'
a1=.02;pz=w('a1','pizza')-.05
back(a1,pz,'Am E7',.14,'pad',ST,None,62,per=5);trem(MD,a1,pz,'a4:3 c5:3 e5:4',.13,72);hit(pz,'A',(AC,ST),.5,88);tar(pz+.1,s('a2')-.1,'A E7');mel(AC,pz+.1,s('a2')-.1,T2,U,72,.8)
b=s('a2')-.05;tar(b,s('a3')-.1,'Am E7 Am Dm',v=60);mel(MD,b,s('a3')-.1,T1,U,78,.7)
c=s('a3')-.05;h=w('a3','hungry')-.3;tar(c,h,'Dm Am',v=58);mel(MD,c,h,'f5 e5 d5 a5 g5 f5 e5 f5 e5 c5:3',U,74,.7);trem(MD,h,s('a4')-.1,'e5:6 g#5:6',.1,72);back(h,s('a4')-.1,'E7',.15,'pad',BS,AC,54)
d=s('a4')-.05;tar(d,s('a5')-.1,'Am Dm E7 Am');mel(AC,d,s('a5')-.1,T1,U,72,.8)
e=s('a5')-.05;back(e,s('a6')-.1,'Dm Am',.24,'pad',BS,AC,50,per=4);mel(MD,e,s('a6')-.1,'a5 g5 f5 e5 d5 c5',.25,66,1,loop=False)
f=s('a6')-.05;su=w('a6','sure')-.05;back(f,su-.05,'E7',.12,'tick',BS,None,60);hit(su,'A',(AC,GT),.25,92)
g=s('a7')-.05;tar(g,s('a8')-.1,'A E7 A D',.12,74);mel(MD,g,s('a8')-.1,T2,.12,84,.8);mel(AC,g,s('a8')-.1,T2,.12,58,.8,-12)
k=s('a8')-.05;bl=w('a8','billion')-.05;roll(k,bl,54,30,90,.06);mel(AC,k,bl,'e4 g#4 b4 d5 e5 g#5 b5 d6 e6:4',.12,84,1,loop=False);hit(bl,'A',(AC,ST,MD),.7,98)
q=s('a9')-.05;x6=w('a9','60')-.1;trem(MD,q,x6,'e5:5',.13,70);hit(x6,'D',(AC,ST),.4,90);tar(x6+.05,s('a10')-.1,'D E7',.115,72);mel(MD,x6+.05,s('a10')-.1,'f#5 a5 d6 c#6 b5 a5 g#5 b5 e6:3',.115,82,.7)
r_=s('a10')-.05;no=w('a10','no')-.05;back(r_,no-.05,'Dm E7',.17,'pad',BS,GT,54,per=4);mel(MD,r_,no-.1,'f5 r e5 r d5 r e5 r',.16,66,.6);hit(no,'A',(AC,GT),.25,90)
t=s('a11')-.05;tar(t,s('a12')-.1,'D A E7 A',.125,72);mel(AC,t,s('a12')-.1,'a5:2 f#5 d5:2 f#5 e5:2 c#5 a4:3 b4 c#5 d5 e5 f#5 g#5 a5:3',.125,78,.85)
z=s('a12')-.05;tar(z,D-.75,'A E7 A D A E7',.112,82);mel(MD,z,D-.75,T2,.112,92,.8);mel(AC,z,D-.75,T2,.112,64,.8,-12);hit(D-.7,'A',(AC,GT,MD),.12,96);hit(D-.5,'A',(AC,GT,MD,ST),.45,100)
mus=render_score()
put(a1+.1,crowd(1.2),.10);put(pz,chime(1320),.12);put(w('a2','bitcoin')-.05,clang(1500,.4),.12);put(w('a2','penny')-.15,clang(2300,.4),.14);put(w('a2','worth')-.05,whoosh(.4),.2)
rep(c,h-.1,.11,clack,.14,.2);put(h+.05,growl(.9),.45);rep(d+.2,s('a5')-.2,.1,clack,.16,.2);put(w('a4','10000')-.08,tones([700,1050],.06),.14);put(w('a4','two')-.12,tones([700,1050],.06),.14)
for i in range(3):put(e+.03+i*.5,paper(.25),.4);put(e+.03+i*.5,thunk(260),.3)
rep(e,s('a6')-.2,.35,clack,.12,.2);put(su,tones([880,1320],.09),.16);rep(f,su-.1,.1,clack,.16,.2)
put(g+.05,thunk(300),.5);put(g+.25,thunk(300),.5);put(w('a7','show')-.1,laugh(.9),.28);put(w('a7','40')-.05,chime(880),.12)
rep(k+.2,s('a9')-.1,.055,lambda:clang(S.uniform(2000,3600),.25),.055,.6);put(bl,boom(1.4,60,2.4),.4);put(q+.1,clang(900,.8),.2);put(x6,chime(1175),.13);put(x6,gasp(),.2)
rep(r_,no-.15,.2,lambda:tones([2400],.012),.12,.5);put(r_,crowd(1.2),.12);put(t+.1,crowd(1.9),.2);put(z,crowd(D-z-.2),.22);put(w('a12','pizza')-.05,laugh(.8),.25)
finish(mus,.05,.35)
