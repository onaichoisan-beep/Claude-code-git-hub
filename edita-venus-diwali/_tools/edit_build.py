import json,soundfile as sf,numpy as np,subprocess
W=json.load(open('spec/aroll_words_hi.json'))['words']
a,sr=sf.read('aroll/voice.wav'); FPS=30; END=42.20
def quiet(t,span=0.07):
    # quietest frame boundary within +-span
    best=None
    for f in range(round((t-span)*FPS),round((t+span)*FPS)+1):
        tt=f/FPS; x=a[int((tt-0.01)*sr):int((tt+0.01)*sr)]; e=np.mean(x**2)
        if best is None or e<best[0]: best=(e,tt)
    return best[1]
keep=[];s=0.0
for i in range(len(W)-1):
    g0,g1=W[i]['e'],W[i+1]['s']
    if g1-g0>0.16:
        mid=(g0+g1)/2
        c0=quiet(g0+0.05); c1=quiet(g1-0.05)
        if c1-c0>0.05: keep.append((s,c0)); s=c1
keep.append((s,END))
keep=[(round(x*FPS)/FPS,round(y*FPS)/FPS) for x,y in keep]
print('segments',len(keep),'removed',round(sum(b-a for a,b in zip([k[1] for k in keep[:-1]],[k[0] for k in keep[1:]])),2),'s')
# filter graph
fc=[];n=len(keep)
for i,(x,y) in enumerate(keep):
    fc.append(f"[0:v]trim=start={x}:end={y},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos[v{i}]")
    fc.append(f"[0:a]atrim=start={x}:end={y},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={max(0,y-x-0.005):.3f}:d=0.005[a{i}]")
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y','-i','src/aroll.mp4','-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart','aroll/rough.mp4'],check=True)
# o2e mapping + words in edit time
EDL=[];acc=0
for x,y in keep: EDL.append([x,y,acc]); acc+=y-x
def o2e(t):
    for x,y,e in EDL:
        if t<x: return e
        if t<=y: return e+t-x
    return acc
json.dump(dict(EDL=EDL,EDIT_DUR=acc),open('spec/edl.json','w'))
print('edit dur',round(acc,2))
