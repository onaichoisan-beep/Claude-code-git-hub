import sys,json
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[3] if len(sys.argv)>3 else 'small',device='cpu',compute_type='int8')
import soundfile as sf
a,_=sf.read(sys.argv[1],dtype="float32")
segs,info=m.transcribe(a,language=(sys.argv[4] if len(sys.argv)>4 else None),word_timestamps=True,vad_filter=False)
out=[]
for s in segs:
  for w in s.words: out.append({'w':w.word.strip(),'s':round(w.start,2),'e':round(w.end,2),'p':round(w.probability,2)})
print(info.language, len(out))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
