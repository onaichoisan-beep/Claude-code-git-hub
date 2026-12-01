import sys,json,re,torch,torchaudio
wav,phr,out=sys.argv[1:4]
words=[w for l in open(phr) for w in l.split()]
clean=[re.sub(r"[^a-z']","",w.lower()).replace("'","") or "a" for w in words]
b=torchaudio.pipelines.MMS_FA
model=b.get_model(with_star=False).eval(); tok=b.get_tokenizer(); aligner=b.get_aligner()
import numpy as np,subprocess
raw=subprocess.run(["ffmpeg","-v","error","-i",wav,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
x=torch.from_numpy(np.frombuffer(raw,dtype=np.float32).copy())[None]
with torch.inference_mode():
    em,_=model(x)
    spans=aligner(em[0],tok(clean))
r=x.shape[1]/em.shape[1]/b.sample_rate
res=[dict(text=w,start=round(s[0].start*r,3),end=round(s[-1].end*r,3)) for w,s in zip(words,spans)]
json.dump(res,open(out,'w'),indent=0)
print(' '.join(f"{d['text']}@{d['start']:.2f}" for d in res))
