import subprocess,os,glob,sys
from PIL import Image
S='/tmp/claude-0/s/046934335451/scratchpad/c5'; CB=S+'/clientbroll/'
A=CB+'1g3j-qNlTVMm36tbLrkPbfaToWCoTtaXl.bin'; B=CB+'1IBdn-a5W_lughtL5TwsfQqk3H8SHrCHj.bin'
def shot(name,src,t0,t1,dur,r0,r1,speed=1.0):
    # play src t0..t1 at speed, then hold last frame; crop keyframes (cx,cy,w) eased over dur
    tmp=f'{S}/pip4/_f_{name}'; os.makedirs(tmp,exist_ok=True); [os.remove(f) for f in glob.glob(tmp+'/*')]
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(t0),'-t',str(t1-t0),'-i',src,'-vf',f'setpts=PTS/{speed},fps=30','-q:v','1',tmp+'/%04d.png'],check=True)
    fr=sorted(glob.glob(tmp+'/*.png')); n=round(dur*30)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x720','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{S}/pip4/{name}.mp4'],stdin=subprocess.PIPE)
    cache={}
    for i in range(n):
        f=fr[min(i,len(fr)-1)]
        if f not in cache: cache.clear(); cache[f]=Image.open(f).convert('RGB')
        im=cache[f]; t=i/max(n-1,1); t=t*t*(3-2*t)
        cx,cy,w=[a+(b-a)*t for a,b in zip(r0,r1)]; h=w*2/3
        x0=min(max(cx-w/2,0),im.width-w); y0=min(max(cy-h/2,0),im.height-h)
        p.stdin.write(im.transform((1080,720),Image.EXTENT,(x0,y0,x0+w,y0+h),Image.BICUBIC).tobytes())
    p.stdin.close(); p.wait()
only=sys.argv[1:]
SH=[
 ('c01_splash',B,2.40,3.85,1.433,(603,1311,1000),(603,1311,860),1.0),   # download this app called Nansen
 ('c04_lbtop', A,46.9,47.9,1.034,(603,560,1206),(603,580,1150),1.0),   # go to the leaderboard
 ('c05_rows',  A,46.9,48.2,3.200,(603,900,1206),(603,1250,1206),1.0),  # wallets that consistently win
 ('c06_kool',  A,47.0,47.9,0.933,(603,1190,1150),(450,1190,780),1.0),  # this guy right here
 ('c07_197m',  A,47.0,48.2,2.600,(930,1175,620),(960,1175,500),1.0),   # he made 2 million dollars in 30 days
 ('c08_follow',A,47.0,48.2,1.233,(420,1210,620),(400,1225,470),1.0),   # hit the follow button on him
 ('c09_notif', A,57.80,58.97,2.334,(603,560,1206),(603,540,1100),1.0), # you get notified
 ('c10_ollie', B,33.45,33.75,1.700,(603,1000,1150),(603,1000,1000),1.0),# tap into the token he's buying
 ('c11_nano',  A,14.0,20.8,2.300,(603,1150,1206),(603,1200,1150),2.96),# ask its AI Nano
 ('c12_buy',   B,33.25,33.70,2.466,(603,1100,1206),(603,1640,1150),1.0),# trade alongside him (slide to buy)
]
for s in SH:
    if not only or s[0] in only: shot(*s)
