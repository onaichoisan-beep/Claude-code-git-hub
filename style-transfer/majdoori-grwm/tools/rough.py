import subprocess,json
PIECES=[(0.0,13.0667),(14.2,19.8),(22.7667,35.5333),(54.4,61.5667)]
fc=[];ins=[]
for i,(a,b) in enumerate(PIECES):
  d=b-a
  fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={d-0.005}:d=0.005[a{i}]")
fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(PIECES)))+f"concat=n={len(PIECES)}:v=1:a=1[v][a]")
subprocess.run(['ffmpeg','-v','error','-y','-i','src/B.mp4','-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','aroll/rough.mp4'],check=True)
# EDL
edl=[];t=0
for a,b in PIECES: edl.append({'o0':a,'o1':b,'e0':round(t,4)}); t+=b-a
json.dump({'EDL':edl,'EDIT_DUR':round(t,4)},open('aroll/edl.json','w'),indent=1)
print('dur',t)
