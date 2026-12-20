import subprocess,sys
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
L=open('list.txt','w')
for i,l in enumerate(open('edl.txt').read().split('\n')):
    if not l.strip(): continue
    a,b=map(float,l.split()); n=round((b-a)*30); d=n/30; f=f"segs/s{i+1:02d}.mov"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(a),"-i","raw.mov","-t",str(d+0.1),"-map","0:0","-map","0:1","-vf",TM+",scale=1080:1920,fps=30","-frames:v",str(n),
      "-af",f"atrim=0:{d},afade=t=in:d=0.015,afade=t=out:st={d-0.03:.3f}:d=0.03","-c:v","libx264","-crf","16","-preset","fast","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","pcm_s16le","-ar","48000",f],check=True)
    L.write(f"file '{f}'\n")
