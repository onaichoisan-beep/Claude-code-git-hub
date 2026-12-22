# hear.py file[:start:end] ...   what a speech recogniser hears through the final mix
import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8',cpu_threads=3)
for q in sys.argv[1:]:
    f,*r=q.split(':');a=np.frombuffer(subprocess.run(['ffmpeg','-v','error',*(['-ss',r[0],'-to',r[1]] if r else []),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    print(q,'|',' '.join(s.text.strip() for s in m.transcribe(a,beam_size=1)[0]),flush=True)
