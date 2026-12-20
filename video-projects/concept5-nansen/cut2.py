import subprocess,json
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
P=json.load(open('pieces.json')); L=open('list2.txt','w'); n_=0; meta=[]; T=0
for li,sub in enumerate(P):
  for k,(a,b) in enumerate(sub):
    n=round((b-a)*30); d=n/30; f=f"segs2/p{n_:02d}.mov"; n_+=1
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",f"{a:.3f}","-i","raw.mov","-t",f"{d+0.1:.3f}","-map","0:0","-map","0:1","-vf",TM+",scale=1080:1920,fps=30","-frames:v",str(n),
      "-af",(f"atrim=0:{d:.4f},afade=t=in:d=0.012,afade=t=out:st={d-0.35:.4f}:d=0.35" if (li==len(P)-1 and k==len(sub)-1) else f"atrim=0:{d:.4f},afade=t=in:d=0.012,afade=t=out:st={d-0.025:.4f}:d=0.025"),"-c:v","libx264","-crf","16","-preset","fast","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","pcm_s16le","-ar","48000",f],check=True)
    L.write(f"file '{f}'\n"); meta.append(dict(line=li+1,src=[a,b],start=round(T/30,4),dur=round(d,4))); T+=n
json.dump(meta,open('cut2_meta.json','w'),indent=0); print('total',T/30)
