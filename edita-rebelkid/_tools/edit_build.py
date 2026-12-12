import subprocess,re,json,numpy as np,soundfile as sf
SRC='src/rebelkid.mp4'; FPS=30
out=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','aroll/voice.wav','-af','silencedetect=noise=-30dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',SRC],capture_output=True,text=True).stdout)
cuts=[]  # removed intervals
for s,e in zip(st,en):
    d=e-s
    if d>0.16:
        rm=d-0.10; mid=(s+e)/2
        a=round((mid-rm/2)*FPS)/FPS; b=round((mid+rm/2)*FPS)/FPS
        if b-a>=1/FPS: cuts.append((a,b))
# leading silence at 0: trim to 0.03
keep=[];t=0
for a,b in cuts:
    if a<=0.05: t=b; continue
    keep.append((t,a)); t=b
keep.append((t,round(dur*FPS)/FPS))
keep=[(round(a,4),round(b,4)) for a,b in keep if b-a>0.05]
fc=[];n=len(keep)
for i,(a,b) in enumerate(keep):
    fc.append(f"[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={b-a-0.005:.4f}:d=0.005[a{i}]")
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','aroll/rough_edit.mp4'],check=True)
# EDL mapping
edl=[];acc=0
for a,b in keep: edl.append([a,b,round(acc,4)]); acc+=b-a
def o2e(t):
    for a,b,e0 in edl:
        if t<a: return e0
        if t<=b: return e0+(t-a)
    return acc
W=json.load(open('aroll/words_raw.json'))
words=[{'w':x['w'],'s':round(o2e(x['s']),3),'e':round(o2e(x['e']),3)} for x in W]
json.dump({'EDL':edl,'EDIT_DUR':round(acc,3),'WORDS':words},open('aroll/edit.json','w'))
open('web/edl.js','w').write('window.EDL=%s;window.EDIT_DUR=%.3f;\n'%(json.dumps(edl),acc))
open('web/words.js','w').write('window.WORDS=%s;\n'%json.dumps(words))
print('segments',n,'orig',round(dur,2),'edit',round(acc,2),'cuts at (edit s):',[round(e0,2) for a,b,e0 in edl[1:]])
