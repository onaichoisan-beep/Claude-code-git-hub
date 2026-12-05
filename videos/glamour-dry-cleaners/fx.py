import numpy as np, subprocess
W,H=540,960; FPS=30; DUR=76.8; NF=round(DUR*FPS)
CUTS=[3.31,19.48,43.05,57.2]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
rng=np.random.default_rng(5)
burns=[]
for c in CUTS:
    side=rng.choice([-1,1])
    blobs=[]
    for k in range(5):
        blobs.append(dict(x0=W*(0.5-side*0.9)+rng.uniform(-80,80), y0=rng.uniform(0.1,0.9)*H,
            vx=side*rng.uniform(900,1500), vy=rng.uniform(-200,200), r=rng.uniform(160,320),
            col=np.array([[255,110,20],[255,45,15],[255,200,70],[255,150,40],[230,30,30]][k],np.float32)))
    burns.append((c,blobs))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',
    '-vf','scale=1080:1920:flags=bicubic','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv444p','fx.mp4'],stdin=subprocess.PIPE)
black=np.zeros((H,W,3),np.uint8).tobytes()
for f in range(NF):
    t=f/FPS
    img=None
    for c,blobs in burns:
        u=t-c
        if -0.45<u<0.6:
            if img is None: img=np.zeros((H,W,3),np.float32)
            env = np.exp(-((u)/0.22)**2) if u<0 else np.exp(-(u/0.28)**2)
            for b in blobs:
                bx=b['x0']+b['vx']*(u+0.45); by=b['y0']+b['vy']*(u+0.45)
                g=np.exp(-(((xx-bx)**2+(yy-by)**2)/(2*b['r']**2)))
                img+=g[...,None]*b['col']*env*0.8
            # film edge streak + grain
            streak=np.exp(-((xx-(W/2+np.sin(u*9)*W*0.4))**2)/(2*40**2))*env*0.5
            img+=streak[...,None]*np.array([255,170,90])
            img+=rng.uniform(0,25,(H,W,1))*env
            flash=np.exp(-(u/0.045)**2)
            img=img+(255-img)*flash
    if img is None: p.stdin.write(black)
    else: p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
