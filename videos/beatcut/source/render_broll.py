# render.py plan.json out.mp4 mix.wav
import json,subprocess,sys,os,math
S='/tmp/claude-0/s/363329874315/scratchpad'; FPS=50; W,H=1080,1920
plan=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MIX=sys.argv[3]
AROLL=f"{S}/aroll/A roll/roughcut.mp4"; TOT=round(float(os.environ.get("TEST_END","131.4"))*FPS)
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,"
def probe(p):
    j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,color_transfer:stream_side_data=rotation','-of','json',p],capture_output=True,text=True).stdout)
    s=j['streams'][0]; return s.get('color_transfer','')
def cover(zoom_expr=None):
    return f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
segs=[]; t=0
items=sorted(plan,key=lambda x:x['start'])
cuts=[]
for it in items:
    a=round(it['start']*FPS); b=round(it['end']*FPS)
    if a>t: cuts.append(('A',t,a,None))
    cuts.append(('B',a,b,it)); t=b
if t<TOT: cuts.append(('A',t,TOT,None))
lst=[]
for k,(kind,a,b,it) in enumerate(cuts):
    n=b-a; out=f"{S}/edit/seg/{k:03d}.mp4"; lst.append(out)
    if kind=='A':
        cmd=['ffmpeg','-v','error','-y','-ss',f"{a/FPS:.4f}",'-i',AROLL,'-frames:v',str(n),'-vf',f"scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p",'-an']
    else:
        src=it['src']; img=src.lower().rstrip().endswith(('.png','.jpg','.jpeg','.heic'))
        cx=it.get('cx',0.5); cy=it.get('cy',0.5); z0=it.get('z0',1.0); z1=it.get('z1',1.0 if not img else 1.08)
        # scale to cover with headroom then animated crop (push-in)
        if img:
            pre=f"{S}/edit/seg/img_{k:03d}.png"
            subprocess.run([sys.executable,'-I','-c',f"""
import pillow_heif; pillow_heif.register_heif_opener()
from PIL import Image,ImageOps
im=ImageOps.exif_transpose(Image.open({src!r})).convert('RGB'); im.save({pre!r})"""],check=True)
            inp=['-loop','1','-framerate',str(FPS),'-i',pre]; tm=''
        else:
            inp=['-ss',f"{it.get('in',0):.3f}",'-i',src]; tm=TM if 'b67' in probe(src) or 'smpte2084' in probe(src) else ''
        sp=it.get('speed',1.0)
        zx=f"({z0}+({z1}-{z0})*on/{max(n-1,1)})"
        vf=(f"{tm}setpts=PTS/{sp},fps={FPS},scale={W*2}:{H*2}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop=w='trunc(iw*{1}/{1})':h=ih,"  # no-op keep
            f"scale=w='{W*2}*{max(z0,z1)}':h=-2:eval=init,"
            )
        # simpler robust approach: zoompan on cover-scaled frames
        base=f"{tm}setpts=PTS/{sp},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos"
        if it.get('crop'):  # explicit crop of source before cover, fraction x0,y0,w,h
            x0,y0,cw,ch=it['crop']; base=f"{tm}crop=iw*{cw}:ih*{ch}:iw*{x0}:ih*{y0},setpts=PTS/{sp},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos"
        vf=(f"{base},crop={W}:{H}:(iw-{W})*{cx}:(ih-{H})*{cy},scale={W*2}:{H*2}:flags=bicubic,"
            f"zoompan=z='{zx}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},format=yuv420p")
        cmd=['ffmpeg','-v','error','-y',*inp,'-frames:v',str(n),'-vf',vf,'-an']
    cmd+=['-c:v','libx264','-preset','fast','-crf','16','-r',str(FPS),out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print('FAIL',k,kind,it,r.stderr[-800:]); sys.exit(1)
    got=int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip())
    print(k,kind,a/FPS,b/FPS,n,got,(it or {}).get('label',''),flush=True)
open(f"{S}/edit/list.txt",'w').write(''.join(f"file '{p}'\n" for p in lst))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f"{S}/edit/list.txt",'-i',MIX,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],check=True)
print('done',OUT)
