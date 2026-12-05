import subprocess, os, sys
sys.path.insert(0,'.')
from edl import *
os.makedirs('segs',exist_ok=True)
lst=[]
for i,(t,src,sin) in enumerate(SHOTS):
    end = SHOTS[i+1][0] if i+1<len(SHOTS) else T_END
    n = round(end*30)-round(t*30)
    if src=='G':
        vf="crop=584:1038:68:0,scale=1080:1920:flags=lanczos,fps=30,setsar=1"
        path=G
    else:
        vf="scale=1080:1920:flags=lanczos,fps=30,setsar=1"; path=src
    out=f"segs/{i:02d}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(sin),'-i',path,'-vf',vf+",tpad=stop_mode=clone:stop_duration=2",'-frames:v',str(n),'-an','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p',out],check=True)
    lst.append(f"file '{out}'")
    print(i, t, n, os.path.basename(path), sin, 'avail', end-t)
open('list.txt','w').write("\n".join(lst))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','base.mp4'],check=True)
