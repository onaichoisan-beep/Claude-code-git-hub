import subprocess,json
# (start, end, picture_end) — picture_end < end: hold that frame to the end (hides a 4-frame wide shot)
PIECES=[(0.0,13.0,None),(14.7,19.8,None),(22.7667,35.5333,35.4),(54.6333,61.5667,None)]
fc=[]
for i,(a,b,pe) in enumerate(PIECES):
  d=b-a
  if pe: fc.append(f"[0:v]trim={a}:{pe},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={b-pe:.4f}[v{i}]")
  else: fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
  fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={d-0.005}:d=0.005[a{i}]")
fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(PIECES)))+f"concat=n={len(PIECES)}:v=1:a=1[vc][a];[vc]delogo=x=200:y=158:w=316:h=132:enable='lte(t,3.05)'[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','src/B.mp4','-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','v2/rough.mp4'],check=True)
edl=[];t=0
for a,b,pe in PIECES: edl.append({'o0':a,'o1':b,'e0':round(t,4)}); t+=b-a
json.dump({'EDL':edl,'EDIT_DUR':round(t,4)},open('v2/edl.json','w'),indent=1)
print('dur',t)
