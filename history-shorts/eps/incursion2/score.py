import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# Original slow 12/8 ballad in F, cut to six long shots. Radio alone, then the drop when the second city appears.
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

def big(t,c,k,v):
    comp(t,c,k,v);pad(ST,t,k*q*.98,c,v+6);pad(ST,t,k*q*.98,c,v-6,12);pad(CHO,t,k*q*.98,c,v+10);pad(HN,t,k*q*.98,c,v-8,-12);n(TI,t,CH[c][0],1.6,min(v+26,120));n(DR,t,36,.4,min(v+22,120))
A1=[(72,5),(69,1),(65,3),(67,2),(69,1)]
# 1: radio
comp(0,'F',4,54);pad(CHO,0,4*q,'F',44);brush(0,4,44);mel((VB,GT),0,A1,74)
comp(B,'Dm',2,54);mel((VB,GT),B,[(69,6)],70)
# 2-3: the drop
t=1.5*B
for c,k in(('Bb',2),('C7',2),('F',2),('Dm',2)):big(t,c,k,80);t+=k*q
n(DR,1.5*B,49,3,118);n(DR,2.5*B,49,2.4,100)
mel((ST,VB),1.5*B,[(70,4),(74,2),(72,3),(70,3)],100,12);mel((ST,VB),2.5*B,A1,102,12);mel((HN,),1.5*B,[(70,4),(74,2),(72,3),(70,3),(72,5),(69,1),(65,3),(67,2),(69,1)],84)
# 4: two girls. Music box, strings creep in
t=3.5*B
mel((MB,),t,A1,76,12);mel((MB,VB),t+B,[(69,3),(74,3)],72,12);pad(ST,t,B,'F',42);pad(ST,t+B,1.8,'Bbm',62);n(BS,t,41,3.4,50);n(BS,t+B,46,1.7,58)
# 5: contact
hit=5*B+.95
for i in range(22):
    for p in(46+i//2,53+i//2,58+i//2,65+i//2,70+i//2):n(ST,hit+1.0+i*.11,p,.14,62+i*2.6)
    n(TI,hit+1.0+i*.11,38,.12,60+i*2.8)
for p in(34,46,53,58,61,65,70):n(HN,hit,p,3.3,112);n(CHO,hit,p+12,3.4,106)
n(DR,hit,49,3,122);n(DR,hit,36,.6,125);n(TI,hit,34,2.4,124)
# 6: what is left
mel((MB,),6.5*B+1.0,[(72,5),(69,1),(65,4)],66,12)
mus=render_score();x=np.arange(N)/SR
rad=mus.mean(1);wow=np.interp(x+.0016*np.sin(2*np.pi*.55*x),x,rad);rad=bp(wow,260,3300,2);rad=np.tanh(rad*5/np.abs(rad).max())*np.abs(rad).max()*.55
k=np.clip((x-(1.5*B-.02))/.03,0,1)[:,None];mus=mus*k+np.stack([rad,rad],1)*1.15*(1-k)
def hush(y,t0,t1,r=.02):
    a,b=int(t0*SR),int(t1*SR);w=int(r*SR);y[a-w:a]*=np.linspace(1,0,w)[:,None];y[a:b]=0
hush(mus,1.5*B-.4,1.5*B-.03);hush(mus,5*B,hit-.01,.3);hush(mus,6.5*B-.05,6.5*B+.9)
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

# 1
put(0,sub(3,64,28),.5);put(0,wind(1.5*B,180,700),.22);put(0,rumble(1.5*B-.4,25,80),.22)
for t0,p in((1.0,-.5),(2.5,.4),(3.7,-.2)):put(t0,creak(.7,60),.16,p)
put(3.3,rise(1.7),.45)
# 2: the drop
put(1.5*B,boom(3.6,34,1.1),.9);put(1.5*B,sub(3.4,90,26),.75);put(1.5*B,horn(2.6,58),.55);put(1.5*B,horn(2.6,87),.4);put(1.5*B,wind(2*B,150,1500),.4);put(1.5*B,rumble(2*B,24,120),.42)
for i in range(7):put(1.5*B+.4+i*.5,clang(R.uniform(90,200),1.1),.12,R.uniform(-.7,.7))
# 3
put(2.5*B,boom(2.2,38,1.2),.5);put(2.5*B,siren(B),.09,-.4);put(2.5*B,crowd(B,250,900),.2);put(2.5*B+.2,gasp(.9),.3)
# 4
put(3.5*B,wind(1.5*B,200,600),.14);put(3.5*B,rumble(1.5*B,25,70),.16)
for i in range(6):put(3.5*B+.2+i*.85,heart(),.4)
put(4.45*B,rise(1.9),.3)
# 5: silence, then contact
put(hit,boom(3.6,32,1.0),1.0);put(hit,sub(3.6,95,22),.8);put(hit+.02,clang(70,2.8),.5);put(hit+.1,rumble(3.4,22,150),.5);d=6.5*B-hit;u=tt(d);put(hit,bp(noise(d),150,6000)*(u/d)**2.5,.8)
fx=fx[:N].copy();hush(fx,1.5*B-.12,1.5*B-.005);hush(fx,6.5*B-.05,6.5*B+.9)
for i in range(3):
    j=int((6.5*B+.5+i*1.7)*SR);c=thunk(80)*.16
    if j+len(c)<N:fx[j:j+len(c)]+=c[:,None]
rms=lambda y:np.sqrt(np.mean(y**2))
env=np.interp(x,[0,1.5*B-.1,1.5*B,3.5*B-.1,3.5*B+.1,5*B,hit,6.5*B,6.5*B+.8,D],[1.0,1.0,1.25,1.25,2.4,2.4,1.3,1.4,4,3.5]);mus=mus*(.062/rms(mus))*env[:,None]
f=int(.5*SR)
def out(m,name,I):
    m=m.copy();m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('/tmp/inc2-pre.wav',m*.6,SR)
    r=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/inc2-pre.wav','-af',f'loudnorm=I={I}:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):])
    g=I-float(j['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/inc2-pre.wav','-af',f'volume={g}dB,alimiter=limit=0.82:attack=3:release=80:level=false','-ar',str(SR),f'{EP}/{name}'],check=True);print(name,'gain',round(g,1),'in peak',j['input_tp'])
fx*=.62;out(mus+fx,'mix.wav',-14);out(fx,'mix-sfx.wav',-19)
seg=[0,1.5,2.5,3.5,5,5.27,6.5,8]
for s0,s1 in zip(seg,seg[1:]):
    i,j=int(s0*B*SR),int(s1*B*SR);print(s0,'music %.1f fx %.1f'%tuple(20*np.log10(rms(v[i:j])+1e-6) for v in(mus,fx)))
