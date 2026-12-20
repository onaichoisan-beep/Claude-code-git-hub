import subprocess
from PIL import Image
S='/tmp/claude-0/s/046934335451/scratchpad/c5'
im=Image.open(S+'/shots/full.png').convert('RGB')
def ken(name,r0,r1,dur):
    n=round(dur*30)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x720','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{S}/pip2/{name}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/max(n-1,1); t=t*t*(3-2*t)
        cx,cy,w=[a+(b-a)*t for a,b in zip(r0,r1)]; h=w*2/3
        p.stdin.write(im.transform((1080,720),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC).tobytes())
    p.stdin.close(); p.wait()

ken('b06_cbb',(1318,2745,540),(1318,2745,500),0.933)
