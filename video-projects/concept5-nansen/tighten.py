import wave,numpy as np,json,sys
w=wave.open('raw.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
def db(t): i=int(t*16000); return 20*np.log10(np.sqrt(np.mean(a[i:i+320]**2))+1)
THR=40; MIN=0.14; KEEP=0.07
pieces=[];lines=[]
for li,l in enumerate(open('edl2.txt').read().split('\n')):
    if not l.strip(): continue
    s,e=map(float,l.split()); ts=np.arange(s,e,0.01); q=[db(t)<THR for t in ts]
    qe=[db(t)<34 for t in ts]
    k=0
    while k<len(qe) and qe[k]: k+=1
    s=max(s,ts[k]-0.05) if k<len(qe) else s
    k=len(qe)-1
    while k>0 and qe[k]: k-=1
    e=min(e,ts[k]+0.01+0.08) if li<len(open('edl2.txt').read().strip().split(chr(10)))-1 else e
    ts=np.arange(s,e,0.01); q=[db(t)<THR for t in ts]
    lines.append(f'line{li+1}: {s:.2f}-{e:.2f}')
    cur=s; i=0; sub=[]
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            g0,g1=ts[i],ts[j-1]+0.01
            if g1-g0>=MIN and i>0 and j<len(q):
                sub.append((cur,g0+KEEP)); cur=g1-KEEP; lines.append(f"line{li+1}: pause {g0:.2f}-{g1:.2f} ({g1-g0:.2f}s) tightened")
            i=j
        else: i+=1
    sub.append((cur,e)); pieces.append(sub)
json.dump(pieces,open('pieces.json','w')); print('\n'.join(lines))
