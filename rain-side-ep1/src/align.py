"""Word timings: whisper on the finished voice track, matched back to the known script."""
import json,re,os,difflib,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
h=os.path.dirname(os.path.abspath(__file__)); a,sr=sf.read(h+'/../assets/vo/vo.wav',dtype='float32')
b=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype('float32')
T=json.load(open(h+'/timing.json')); m=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
s,_=m.transcribe(b,word_timestamps=True,condition_on_previous_text=False,beam_size=1)
H=[(re.sub(r'[^a-z0-9]','',w.word.lower()),w.start,w.end) for x in s for w in x.words]
print(' '.join(w for w,_,_ in H))
for l in T['lines']:
    ws=l['text'].split(); n=[re.sub(r'[^a-z0-9]','',w.lower()) for w in ws]
    h_=[x for x in H if l['start']-.25<(x[1]+x[2])/2<l['end']+.25]
    # fallback: spread by length, then pin matches
    c=np.cumsum([0]+[len(w)+1.5+(2.5 if w[-1] in '.,!?' else 0) for w in ws]); st=l['start']+(l['end']-l['start'])*c/c[-1]; st=list(st)
    pins={0:l['start']}
    for i,j,k in difflib.SequenceMatcher(None,n,[x[0] for x in h_],False).get_matching_blocks():
        for q in range(k): pins[i+q]=max(l['start'],h_[j+q][1])
    pins[len(ws)]=l['end']; ks=sorted(pins); o=[0]*(len(ws)+1)
    for x,y in zip(ks,ks[1:]):
        for q in range(x,y+1): o[q]=pins[x]+(pins[y]-pins[x])*(c[q]-c[x])/(c[y]-c[x])
    for q in range(1,len(o)): o[q]=max(o[q],o[q-1]+.04)
    l['words']=[[w,round(o[i],3)] for i,w in enumerate(ws)]
T['env']=[round(float(np.sqrt(np.mean(a[int(i/30*sr):int((i+1)/30*sr)]**2)+1e-12)),3) for i in range(int(T['duration']*30))]
json.dump(T,open(h+'/timing.json','w'))
