import sys, json
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2] if len(sys.argv)>2 else "medium.en", device="cpu", compute_type="int8")
import soundfile as sf
audio,_=sf.read(sys.argv[1],dtype="float32")
segs, info = m.transcribe(audio, word_timestamps=True, beam_size=5, vad_filter=False)
out=[]
for s in segs:
    for w in s.words: out.append({"w":w.word.strip(),"s":round(w.start,3),"e":round(w.end,3),"p":round(w.probability,3)})
json.dump(out, open(sys.argv[3],"w"), indent=0)
print(" ".join(x["w"] for x in out))
