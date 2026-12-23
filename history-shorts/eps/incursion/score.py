import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# Original slow 12/8 ballad in F, early-60s style. Plays through an old radio, then opens up to full orchestra on the last day.
# Writes mix.wav (music + effects) and mix-sfx.wav (effects only, for adding a licensed song in the app).
B=3.6;q=.9;e8=.3
PN,BS,CHO,ST,VB,GT,HN,TI,MB,DR=0,1,2,3,4,5,6,7,8,9
for c,p,r in((PN,0,60),(BS,32,30),(CHO,52,95),(ST,48,85),(VB,53,80),(GT,26,75),(HN,60,75),(TI,47,80),(MB,10,95),(DR,0,45)):prog(c,p,r)
CH={'F':(41,(60,65,69)),'Dm':(38,(62,65,69)),'Bb':(46,(62,65,70)),'Bbm':(46,(61,65,70)),'C7':(36,(58,64,67)),'Gm':(43,(62,67,70)),'A7':(45,(61,64,67)),'Db':(37,(61,65,68)),'Fs':(41,(60,65,69))}
def comp(t,c,beats,v,bass=True):
    r,tr=CH[c]
    for b in range(beats):
        for k in range(3):
            for p in tr:n(PN,t+b*q+k*e8,p,.26,v+(8 if k==0 else -4),.004)
        if bass:n(BS,t+b*q,r if b%2==0 else r+7,.82,v+16)
def brush(t,beats,v):
    for b in range(beats):
        n(DR,t+b*q,42,.05,v-10);n(DR,t+b*q+2*e8,42,.05,v-20)
        n(DR,t+b*q,38 if b%2 else 36,.1,v)
def pad(c,t,d,name,v,o=0):
    for p in CH[name][1]:n(c,t,p+o,d,v)
def mel(cs,t,nt,v,o=0,u=e8):
    for p,l in nt:
        if p:
            for c in cs:n(c,t,p+o,l*u*.97,v)
        t+=l*u
# A: bars 0-5 (radio)
prg=[[('F',4)],[('Dm',4)],[('Bb',4)],[('Gm',2),('C7',2)],[('F',2),('A7',2)],[('Dm',2),('Bbm',2)]]
for i,bar in enumerate(prg):
    t=i*B
    for c,k in bar:comp(t,c,k,54);pad(CHO,t,k*q*.97,c,44);t+=k*q
    brush(i*B,4,46)
M_=[ [(72,5),(69,1),(65,3),(67,2),(69,1)], [(69,6),(0,1),(65,1),(67,1),(69,3)], [(70,4),(74,2),(72,3),(70,2),(69,1)], [(67,6),(70,3),(67,2),(64,1)],
     [(72,5),(69,1),(73,3),(76,2),(73,1)], [(77,6),(73,4),(70,2)] ]
for i,m in enumerate(M_):mel((VB,GT),i*B,m,70 if i else 74)
for i in(1,3):mel((ST,),i*B+1.8,[(77,2),(76,1),(74,3)],46)
# B: the last day, minor, whole orchestra
last=[('Dm',4,6),('Bb',2,7),('Gm',2,7.5),('Dm',2,8),('A7',2,8.5)]
for c,k,b in last:
    t=b*B;comp(t,c,k,70);pad(ST,t,k*q*.98,c,72);pad(CHO,t,k*q*.98,c,70);pad(HN,t,k*q*.98,c,56,-12);n(TI,t,CH[c][0],1.4,98)
    for b2 in range(k):
        for x in range(3):n(TI,t+b2*q+x*e8,CH[c][0],.25,58+x*6)
mel((ST,VB),6*B,[(69,3),(74,3),(77,5),(76,1),(74,3),(70,2),(69,1),(67,3),(70,3),(74,6),(73,6)],88);mel((ST,),6*B,[(69,3),(74,3),(77,5),(76,1),(74,3),(70,2),(69,1),(67,3),(70,3),(74,6),(73,6)],74,12)
n(DR,6*B,49,2,96);n(DR,6*B,36,.3,110)
# C: through the lens. Music box alone, then strings creep in
t=9*B
mel((MB,),t,[(72,5),(69,1),(65,3),(67,2),(69,1)],74,12);mel((MB,),t+B,[(69,3),(70,3)],70,12)
pad(ST,t+1.8,1.8,'Fs',40);pad(ST,t+B,1.8,'Bbm',48);n(BS,t+B,46,1.6,50)
t=10.5*B;pad(ST,t,1.8,'F',56);pad(CHO,t,1.8,'F',52);mel((MB,VB),t,[(72,3),(77,3)],66);n(BS,t,41,1.7,62)
# D: contact (hit at 11 bars + 1.2 s)
t=11*B;hit=t+1.2
for i in range(12):
    for p in(46+i,53+i,58+i,65+i):n(ST,t+i*.1,p,.13,60+i*5)
    n(TI,t+i*.1,38,.12,60+i*5)
for p in(34,46,53,58,61,65,70):n(HN,hit,p,2.2,112);n(CHO,hit,p+12,2.3,108)
n(DR,hit,49,3,122);n(DR,hit,36,.6,125);n(TI,hit,34,2.4,124)
for p in(60,64,67,70):n(ST,hit+1.3,p,1.1,84)
# E: the light. Biggest statement of the tune
t=12*B
for c,k in(('F',2),('Dm',1),('Bb',1)):
    comp(t,c,k,82);pad(ST,t,k*q,c,86);pad(CHO,t,k*q,c,92);pad(CHO,t,k*q,c,80,12);pad(HN,t,k*q,c,70,-12);n(TI,t,CH[c][0],.9,104);t+=k*q
mel((ST,VB),12*B,[(72,5),(69,1),(65,3),(67,2),(69,1)],104,12);mel((HN,),12*B,[(72,5),(69,1),(65,3),(67,2),(69,1)],84);brush(12*B,4,80);n(DR,12*B,49,2.4,108)
# F: what is left
t=13*B+1.1
mel((MB,),t,[(72,5),(69,1),(65,3),(67,1.5),(65,4)],66,12)
mus=render_score()
x=np.arange(N)/SR
# old radio until the last day; the very end is thin too
rad=mus.mean(1);wow=np.interp(x+.0016*np.sin(2*np.pi*.55*x),x,rad);rad=bp(wow,260,3300,2);rad=np.tanh(rad*5/np.abs(rad).max()*1.0)*np.abs(rad).max()*.55
k=np.clip((x-(6*B-.35))/.4,0,1)[:,None];mus=mus*k+np.stack([rad,rad],1)*1.15*(1-k)
cut=np.ones(N);a=int((13*B-.06)*SR);b=int((13*B+.95)*SR);cut[a:b]=0;cut[a-900:a]=np.linspace(1,0,900);mus*=cut[:,None]
crk=np.zeros(N)
for _ in range(620):
    t=R.uniform(0,D-1)
    if t>6*B and t<13*B:continue
    i=int(t*SR);m=np.exp(-np.arange(90)/R.uniform(5,18))*R.uniform(.1,1)**3*R.choice([-1,1]);crk[i:i+90]+=m
crk=bp(crk,500,7000)*.5
# ---- effects ----
def crowd(d,lo=350,hi=1500):
    y=np.zeros(int(d*SR));u=np.arange(len(y))/SR
    for i in range(14):
        f=R.uniform(110,240)*(1+.1*np.sin(2*np.pi*R.uniform(2,4.5)*u+i));p=np.cumsum(f)/SR;y+=bp((p%1)-.5,lo,hi)*np.clip(np.sin(2*np.pi*R.uniform(1.2,3)*u+i*2),0,1)
    return fade(y/5,.25,.4)
def gasp(d=.7):u=tt(d);return bp(noise(d),900,4200)*np.sin(np.pi*np.clip(u/d,0,1))**2*.8
def horn(d,f):u=tt(d);return fade(sum(np.sin(2*np.pi*f*r*u)/k for k,r in((1,1),(1.3,1.26),(2,2),(3,3))),.02,.06)*.3
def siren(d):u=tt(d);f=560+210*np.sin(2*np.pi*.32*u-1.5);return fade(lp(np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR),1500),.4,.6)
def wind(d,lo=180,hi=900):u=tt(d);return fade(bp(noise(d),lo,hi)*(.6+.4*np.sin(2*np.pi*.35*u)),.4,.4)
def rise(d):u=tt(d);f=60*2**(u/d*3);return (np.sin(2*np.pi*np.cumsum(f)/SR)*.5+bp(noise(d),300,5000)*.6)*(u/d)**3
def sub(d,f0,f1):u=tt(d);return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-u*2.2))/SR)*np.exp(-u*(3/d))
def heart():u=tt(.5);return np.sin(2*np.pi*54*u)*np.exp(-u*18)+np.roll(np.sin(2*np.pi*48*u)*np.exp(-u*20),int(.2*SR))*.7*(u>.2)
put(0,sub(3.2,70,30),.55);put(0,crowd(B*1.5),.32);put(.25,gasp(.9),.3,-.4);put(.7,horn(.5,370),.16,-.5);put(1.5,horn(.9,415),.14,.5);put(2.3,siren(3.4),.05,.6);put(0,rumble(B*4.2,28,90),.12)
put(B+.05,gasp(.7),.34)
for i in range(16):put(1.5*B+.1+i*.105,plink(R.uniform(500,900),.08),.07,.1)
put(1.5*B,lp(noise(1.7),1400)*.3,.12);put(1.5*B,crowd(1.8),.16)
for i in range(6):put(2*B+.6+i*.11,paper(.25),.32,-.3)
put(2*B,plink(880,.3),.18);put(2*B+.16,plink(1175,.35),.18);put(2.5*B,crowd(1.8,250,800),.22);put(2.5*B+.2,thunk(90),.2)
put(3*B,crowd(B),.4)
for t,f,p in((.3,370,-.6),(1.0,330,.5),(1.9,440,-.2),(2.5,392,.6)):put(3*B+t,horn(.45,f),.15,p)
put(3*B+.4,siren(3.1),.07,-.5)
put(4*B,wind(B,300,1200),.08)
for i in range(9):put(4*B+.2+i*.36,np.sin(2*np.pi*4300*tt(.12))*(np.sin(2*np.pi*36*tt(.12))>0)*np.sin(np.pi*tt(.12)/.12),.03,R.uniform(-.6,.6))
put(4*B+1.2,creak(.6,95),.12);put(5*B,rumble(B,25,70),.12)
for i in range(3):put(5*B+.2+i*1.15,fade(bp(noise(.8),300,1500),.25,.35),.12)
# last day
put(6*B-.5,rise(.5),.25);put(6*B,boom(2.4,40,1.5),.7);put(6*B,wind(3*B+.05),.42);put(6*B,rumble(3*B,25,110),.42);put(6*B,siren(B*1.4),.08,-.4)
for t in(.7,1.4,2.2,2.9):put(6*B+t,creak(.7,60),.24,R.uniform(-.6,.6));put(6*B+t+.1,clang(R.uniform(110,220),.9),.12,R.uniform(-.6,.6))
for i in range(3):put(7*B+.75+i*.16,clang(620+i*70,.3),.16,(i-1)*.5);put(7*B+.8+i*.16,thunk(120),.35)
put(8.5*B+.5,gasp(.6),.34)
# lens: nearly silent, heartbeat
for i in range(6):put(9*B+.15+i*.9,heart(),.4)
put(9*B+.5,whoosh(.9,200,900),.14);put(9*B,wind(1.5*B,200,600),.07);put(10.5*B,wind(1.8),.2);put(10.5*B,rumble(1.8,25,90),.25)
# contact
put(11*B,rise(1.2),.7);hit=11*B+1.2
put(hit,boom(3.4,34,1.1),.85);put(hit,sub(3.0,85,24),.7);put(hit+.02,clang(75,2.6),.55);put(hit+.1,rumble(2.4,22,140),.4)
put(12*B,wind(B,150,1800),.6);put(12*B,rumble(B,25,150),.6);u=tt(B);put(12*B,bp(noise(B),200,6000)*(u/B)**3,.7);put(12*B+1.35,plink(520,.2),.16,-.4)
fx=fx[:N].copy();fx[a:b]*=0;fx[a-900:a]*=np.linspace(1,0,900)[:,None]
# after: the empty groove of a record
for i in range(3):
    j=int((13*B+.35+i*1.8)*SR);c=thunk(80)*.16
    if j+len(c)<N:fx[j:j+len(c)]+=c[:,None]
rms=lambda y:np.sqrt(np.mean(y**2))
env=np.interp(x,[0,6*B-.3,6*B,9*B,9*B+.05,10.5*B,11*B,11*B+1.2,13*B,13*B+1,D],[1.5,1.5,1.25,1.25,3.2,2.4,1.2,1.2,1.2,5.5,4.5]);mus=mus*(.062/rms(mus))*env[:,None]
f=int(.5*SR)
def out(m,name,I):
    m=m.copy();m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('/tmp/inc-pre.wav',m*.6,SR)
    r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/inc-pre.wav','-af',f'loudnorm=I={I}:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):])
    g=I-float(j['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/inc-pre.wav','-af',f'volume={g}dB,alimiter=limit=0.82:attack=3:release=80:level=false','-ar',str(SR),f'{EP}/{name}'],check=True);print(name,'gain',round(g,1),'in peak',j['input_tp'])
fx*=.62;out(mus+fx+crk[:,None]*.05,'mix.wav',-14);out(fx,'mix-sfx.wav',-19)
seg=[0,2,4,6,9,10.5,11,11.33,12,13,14.4]
for s0,s1 in zip(seg,seg[1:]):
    i,j=int(s0*B*SR),int(s1*B*SR);print(s0,'music %.1f fx %.1f'%tuple(20*np.log10(rms(v[i:j])+1e-6) for v in(mus,fx)))
