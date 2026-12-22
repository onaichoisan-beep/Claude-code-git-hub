"""Voices every line with Kokoro (offline), joins them, and writes timing.json (line + word times)."""
import json,sys,os,subprocess,difflib,re
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.join(here,'../assets/vo')
m=sys.argv[1]; k=Kokoro(m+'/kokoro-v1.0.onnx',m+'/voices-v1.0.bin')
def blend(*vs): return sum(k.get_voice_style(v)*w for v,w in vs)
V={'N':(blend(('am_puck',.55),('am_michael',.45)),1.0,'en-us',1.0),
   'E':(blend(('am_puck',.55),('am_michael',.45)),.9,'en-us',1.0),
   'W':(blend(('af_heart',.6),('af_sky',.4)),1.0,'en-us',1.05),
   'B':(blend(('bm_george',.6),('bm_lewis',.4)),.86,'en-gb',.93),
   'R':(blend(('bf_emma',.6),('bf_isabella',.4)),.84,'en-gb',.9)}
SR=24000; pos=.05; track=[]; T=[]
def trim(a):
    i=np.where(np.abs(a)>.012)[0]; return a[max(0,i[0]-300):i[-1]+1400]
for id,who,text,gap,*say in json.load(open(here+'/script.json')):  # optional 5th item = phonetic spelling
    st,sp,lang,pitch=V[who]
    a,_=k.create(say[0] if say else text,voice=st,speed=sp/pitch,lang=lang)
    a=trim(a)
    if pitch!=1: a=np.interp(np.arange(0,len(a),pitch),np.arange(len(a)),a)
    rms=np.sqrt(np.mean(a[np.abs(a)>.02]**2)); a=a*(.13/rms)
    a[-600:]*=np.linspace(1,0,600)
    T.append(dict(id=id,who=who,text=text,start=round(pos,3),end=round(pos+len(a)/SR,3)))
    track.append((int(pos*SR),a.astype('float32'))); pos+=len(a)/SR+gap
mix=np.zeros(int(pos*SR)+1,'float32')
for i,a in track: mix[i:i+len(a)]+=a
sf.write(out+'/vo.wav',np.clip(mix,-1,1),SR)
json.dump(dict(duration=round(pos,3),lines=T),open(here+'/timing.json','w'),indent=1)
print(pos); [print(l['id'],l['start'],l['end'],l['text']) for l in T]
