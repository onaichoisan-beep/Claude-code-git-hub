import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]; W,H=1080,1920
FONT=cfg.get('font','/usr/share/fonts/opentype/inter/Inter-Medium.otf')
F=ImageFont.truetype(FONT,cfg.get('cap_px',38))
FT=ImageFont.truetype(FONT,cfg.get('title_px',50))
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def emoji(ch,h):
    im=Image.new('RGBA',(160,160));ImageDraw.Draw(im).text((0,0),ch,font=EMO,embedded_color=True)
    im=im.crop(im.getbbox()); return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
def text_line(d,canvas,s,font,base):
    emo='‼️' in s; s2=s.replace('‼️','').rstrip()
    bb=d.textbbox((0,0),s2,font=font,anchor='ls'); w=bb[2]-bb[0]
    e=(Image.open(cfg['emoji_png']).convert('RGBA') if cfg.get('emoji_png') else emoji('‼',cfg.get('emoji_h',36))) if emo else None
    gap=cfg.get('emoji_gap',13.5)
    tw=w+(e.width+gap if e else 0); x=(W-tw)/2-bb[0]
    d.text((x,base),s2,font=font,fill='white',anchor='ls')
    if e: canvas.alpha_composite(e,(round(x+bb[2]+gap),round(base+cfg.get("emoji_dy",1.5)-e.height)))
caps=cfg['captions']; T=cfg['duration']; titles=cfg.get('titles',[])
cuts=sorted(set([0,T]+[c[0] for c in caps]+[t[0] for t in titles]+[t[1] for t in titles]))
cuts=[round(c*30)/30 for c in cuts if c<=T]; cuts=sorted(set(cuts))
d0=os.path.dirname(out)+'/txt_'+os.path.basename(out).split('.')[0]; os.makedirs(d0,exist_ok=True)
lst=open(d0+'/list.txt','w'); last=None
for i in range(len(cuts)-1):
    t=(cuts[i]+cuts[i+1])/2; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    cap=[c for c in caps if c[0]<=t+1e-6]; cap=cap[-1][1] if cap else None
    if cap and t>=caps[0][0]: text_line(d,im,cap,F,cfg.get('cap_base',1405.5))
    for a,b,s in titles:
        if a<=t<b: text_line(d,im,s,FT,cfg.get('title_base',498))
    p=f'{d0}/f{i:03d}.png'; im.save(p); lst.write(f"file '{p}'\nduration {cuts[i+1]-cuts[i]:.6f}\n"); last=p
lst.write(f"file '{last}'\n"); lst.close()
# filter graph
inp=['-i',cfg['head'],'-f','concat','-safe','0','-i',d0+'/list.txt']
fc=f"color=black:s={W}x{H}:r=30:d={T}[bg];[0:v]crop=1080:720:0:{cfg.get('crop_y',440)},setpts=PTS-STARTPTS[band];[bg][band]overlay=0:600:shortest=1[v0]"
k=0
for j,(a,b,f) in enumerate(cfg['pips']):
    a=round(a*30)/30; b=round(b*30)/30
    inp+=['-i',f]; n=j+2
    fc+=f";[{n}:v]trim=duration={b-a+0.05:.4f},tpad=stop_mode=clone:stop_duration=1,trim=duration={b-a+0.05:.4f},scale=540:360,setpts=PTS-STARTPTS+{a-0.01:.4f}/TB[p{j}];[v{k}][p{j}]overlay=270:240:eof_action=pass:enable='between(t,{a-0.016:.4f},{b-0.017:.4f})'[v{k+1}]"; k+=1
fc+=f";[1:v]fps=30,format=rgba,setpts=PTS-STARTPTS[tx];[v{k}][tx]overlay=0:0:format=auto,format=yuv420p[vout]"
cmd=['ffmpeg','-nostdin','-v','error','-y']+inp+['-filter_complex',fc,'-map','[vout]','-map','0:a','-t',str(T),'-r','30','-c:v','libx264','-crf','18','-preset','medium','-profile:v','high','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out]
subprocess.run(cmd,check=True)
