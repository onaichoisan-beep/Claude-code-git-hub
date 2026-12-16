# render_b.py plan.json segdir  -> renders only B-roll segments, card items at 1080x1350
import json,subprocess,sys,os
S=os.environ.get('WORK','.'); FPS=50
plan=sorted(json.load(open(sys.argv[1])),key=lambda x:x['start']); SEG=sys.argv[2]; os.makedirs(SEG,exist_ok=True)
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,"
def tr(p):
    return subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=color_transfer','-of','csv=p=0',p],capture_output=True,text=True).stdout
jobs=[]
for k,it in enumerate(plan):
    W=1080; H=1350 if it.get('card') else 1920
    a=round(it['start']*FPS); b=round(it['end']*FPS); n=b-a; out=f"{SEG}/{k:03d}.mp4"
    src=it['src']; img=src.lower().endswith(('.png','.jpg','.jpeg','.heic'))
    cx=it.get('cx',0.5); cy=it.get('cy',0.5); z0=it.get('z0',1.0); z1=it.get('z1',1.08 if img else 1.0)
    if img:
        pre=f"{SEG}/img_{k:03d}.png"
        subprocess.run([sys.executable,'-I','-c',f"""
import pillow_heif; pillow_heif.register_heif_opener()
from PIL import Image,ImageOps
ImageOps.exif_transpose(Image.open({src!r})).convert('RGB').save({pre!r})"""],check=True)
        inp=['-loop','1','-framerate',str(FPS),'-i',pre]; tm=''
    else:
        inp=['-ss',f"{it.get('in',0):.3f}",'-i',src]; t=tr(src); tm=TM if ('b67' in t or '2084' in t) else ''
    zx=f"({z0}+({z1}-{z0})*(0.5-0.5*cos(PI*on/{max(n-1,1)})))"
    vf=(f"{tm}fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{cx}:(ih-{H})*{cy},"
        f"scale={W*2}:{H*2}:flags=bicubic,zoompan=z='{zx}':x='(iw-iw/zoom)*{it.get("fx",0.5)}':y='(ih-ih/zoom)*{it.get("fy",0.5)}':d=1:s={W}x{H}:fps={FPS},format=yuv420p")
    jobs.append((k,['ffmpeg','-v','error','-y',*inp,'-frames:v',str(n),'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','14','-r',str(FPS),out],out,n,it['label']))
from concurrent.futures import ThreadPoolExecutor
def run(j):
    k,cmd,out,n,lab=j
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: return f'FAIL {k} {lab} {r.stderr[-500:]}'
    got=int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip())
    return f"{k} {n} {got} {'OK' if got==n else 'MISMATCH'} {lab}"
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(run,jobs): print(r,flush=True)
