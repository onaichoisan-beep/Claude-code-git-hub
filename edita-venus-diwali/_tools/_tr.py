import sys,json
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[3],device='cpu',compute_type='int8')
import soundfile as sf; a,_=sf.read(sys.argv[1],dtype="float32"); segs,info=m.transcribe(a,word_timestamps=True,language=(sys.argv[4] if len(sys.argv)>4 else None))
out=[];txt=[]
for s in segs:
    txt.append(f"[{s.start:.2f}-{s.end:.2f}] {s.text}")
    for w in s.words: out.append(dict(w=w.word.strip(),s=round(w.start,3),e=round(w.end,3),p=round(w.probability,3)))
json.dump(dict(lang=info.language,words=out),open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(info.language); print("\n".join(txt))
