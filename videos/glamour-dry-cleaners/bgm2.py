import numpy as np, wave, sys
SR=44100; DUR=float(sys.argv[2]); N=int(SR*DUR)
rng=np.random.default_rng(11)
L=np.zeros(N+SR*5); R=np.zeros(N+SR*5)
def hz(m): return 440*2**((m-69)/12)
def ks(f,dur,damp=0.996,bright=0.5,seed=0):
    # Karplus-Strong plucked string
    n=int(dur*SR); p=int(SR/f); r=np.random.default_rng(seed)
    buf=r.uniform(-1,1,p)
    # brightness: lowpass initial burst
    for _ in range(int((1-bright)*4)): buf=(buf+np.roll(buf,1))/2
    out=np.zeros(n); 
    out[:p]=buf
    # vectorised-ish recursion in blocks of p
    i=p
    while i<n:
        j=min(n,i+p)
        prev=out[i-p:j-p]; prev2=out[i-p-1:j-p-1] if i-p-1>=0 else np.concatenate([[0],out[i-p:j-p-1]])
        out[i:j]=damp*0.5*(prev+prev2)
        i=j
    return out
def put(x,t0,g,pan=0.5):
    a=int(t0*SR); b=a+len(x)
    if a>=N: return
    L[a:b]+=x*g*(1-pan)*2; R[a:b]+=x*g*pan*2
BPM=96; beat=60/BPM; bar=4*beat
# tanpura: Pa Sa Sa Sa (sustained KS with jawari-like buzz via soft clipping)
seq=[45,50,50,38]; k=0; t=0
while t<DUR:
    s=ks(hz(seq[k%4]),4.5,damp=0.9995,bright=0.9,seed=k)
    s=np.tanh(s*2.5)/2.5
    put(s,t,0.10,0.3 if k%2 else 0.7); t+=beat; k+=1
# bass on chord roots (KS low)
prog=[50,55,57,50,47,55,57,50]
for ci in range(int(DUR/(2*bar))+1):
    root=prog[ci%8]-12
    for bt in (0,1.5,2,3.5,4,5.5,6,7.5):
        tt=ci*2*bar+bt*beat
        put(ks(hz(root),1.0,damp=0.993,bright=0.3,seed=int(tt*10)),tt,0.22,0.5)
# santoor melody: KS bright, D major pentatonic, motif-based
scale=[62,64,66,69,71,74,76,78,81,83]
motifs=[[4,5,6,5,4,3,4,None],[6,7,8,7,6,5,4,None],[3,4,5,4,3,2,3,4],[5,None,4,3,4,None,2,None]]
t=2*bar; mi=0
while t<DUR-2:
    m=motifs[[0,1,0,2,0,1,3,2][mi%8]]
    for j,n in enumerate(m):
        if n is None: continue
        tt=t+j*beat/2
        s=ks(hz(scale[n]),1.4,damp=0.9975,bright=1.0,seed=mi*10+j)
        s2=ks(hz(scale[n])*1.004,1.4,damp=0.9975,bright=1.0,seed=mi*10+j+5)
        put(s+s2,tt,0.07*(1.0 if j%2==0 else 0.75),0.35+0.3*(j%2))
        if j%4==3: put((s+s2)*0.5,tt+beat/4,0.04,0.6)  # santoor tremolo
    t+=4*beat; mi+=1
# tabla keherwa
def bayan(g=1):
    n=int(0.7*SR); tt=np.arange(n)/SR
    f=65+75*np.exp(-tt/0.06); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+0.2*np.sin(2*ph))*np.exp(-tt/0.22)+rng.standard_normal(n)*np.exp(-tt/0.003)*0.3
def dayan(f=hz(62),dec=0.14):
    n=int(0.6*SR); tt=np.arange(n)/SR
    s=np.sin(2*np.pi*f*tt)+0.6*np.sin(2*np.pi*f*2.0*tt)*np.exp(-tt/0.05)+0.4*np.sin(2*np.pi*f*3.01*tt)*np.exp(-tt/0.03)
    s+=rng.standard_normal(n)*np.exp(-tt/0.003)*0.8
    return s*np.exp(-tt/dec)
def ka():
    n=int(0.12*SR); tt=np.arange(n)/SR
    x=rng.standard_normal(n); x=np.convolve(x,np.ones(6)/6,'same')
    return x*np.exp(-tt/0.015)*1.5
pat=['dha','ge','na','ti','na','ka','dhi','na']
t=bar
while t<DUR-1:
    for j,b_ in enumerate(pat):
        tt=t+j*beat/2
        if b_=='dha': put(bayan(),tt,0.25); put(dayan(dec=0.3),tt,0.13)
        elif b_=='dhi': put(bayan(),tt,0.2); put(dayan(dec=0.12),tt,0.11)
        elif b_=='ge': put(bayan(),tt,0.17)
        elif b_=='na': put(dayan(),tt,0.12,0.55)
        elif b_=='ti': put(dayan(hz(66),0.05),tt,0.08,0.45)
        elif b_=='ka': put(ka(),tt,0.09,0.4)
        if j in (3,7) and rng.random()<0.4: put(dayan(hz(64),0.04),tt+beat/4,0.06,0.6)
    t+=bar
# manjira (small cymbals) on beats 2 & 4
def manjira():
    n=int(0.9*SR); tt=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*tt) for f in (2637,3520,4186,5274))*np.exp(-tt/0.35)
    return s/4
t=bar
while t<DUR-1:
    put(manjira(),t+beat,0.035,0.7); put(manjira(),t+3*beat,0.035,0.7); t+=bar
L=L[:N];R=R[:N]; tt=np.arange(N)/SR
env=np.minimum(1,tt/1.2)*np.minimum(1,(DUR-tt)/2.5); L*=env; R*=env
def verb(x):
    y=x.copy()
    for d,g in ((0.029,0.3),(0.043,0.26),(0.067,0.22),(0.101,0.18),(0.157,0.13),(0.211,0.1)):
        k=int(d*SR); z=np.zeros_like(x); z[k:]=x[:-k]*g; y+=z
    return y
L=verb(L);R=verb(R)
m=max(np.abs(L).max(),np.abs(R).max()); L/=m*1.1; R/=m*1.1
out=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close()
