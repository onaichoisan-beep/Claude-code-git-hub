import subprocess, sys
LOGO=sys.argv[1] if len(sys.argv)>1 else 'gfx/logo_placeholder.png'
OUT=sys.argv[2] if len(sys.argv)>2 else 'final.mp4'
DUR=76.8
UW=open('gfx/ticker_unit.txt').read().strip()
OV=[('title',0.25,3.15),('name',12.45,14.6),('saree',26.95,27.6),('suit',27.62,28.4),('coatpant',28.42,29.2),
('lehenga',29.22,29.9),('sherwani',29.92,30.8),('daily',30.82,32.05),('pro',32.35,35.45),('exp',43.25,46.7),
('trust',47.05,51.6),('brand',57.35,61.5),('contact',61.7,68.1),('address',68.25,72.5),('end',72.7,76.8)]
args=['ffmpeg','-v','error','-stats','-y','-i','base.mp4','-i','fx.mp4','-i','audio/mix_nobgm.wav',
      '-loop','1','-framerate','30','-t',str(DUR),'-i','gfx/ticker_text.png',
      '-loop','1','-framerate','30','-t',str(DUR),'-i',LOGO]
fc=["[0:v]format=gbrp[b0];[1:v]format=gbrp[f0];[b0][f0]blend=all_mode=screen,format=yuv420p,"
    "drawbox=x=0:y=1436:w=1080:h=108:color=0xD91A14@1:t=fill,drawbox=x=0:y=1436:w=1080:h=5:color=0xFFD34D@1:t=fill,drawbox=x=0:y=1539:w=1080:h=5:color=0xFFD34D@1:t=fill[v0]",
    "[3:v]format=rgba[tk]","[v0][tk]overlay=x='-mod(t*140\\,"+UW+")':y=1440[v1]"]
cur='v1'; idx=5
for k,(name,a,b) in enumerate(OV):
    d=b-a
    args+=['-loop','1','-framerate','30','-t',f'{d:.3f}','-i',f'gfx/{name}.png']
    fo = f",fade=t=out:st={d-0.2:.3f}:d=0.2:alpha=1" if b<DUR-0.01 else ""
    fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.2:alpha=1{fo},setpts=PTS+{a}/TB[o{k}]")
    fc.append(f"[{cur}][o{k}]overlay=x=0:y='if(lt(t-{a},0.25),36*(1-(t-{a})/0.25),0)':eof_action=pass[c{k}]")
    cur=f'c{k}'; idx+=1
# logo: scale to fit 220x220 box, top-right
fc.append("[4:v]format=rgba[lg]")
fc.append(f"[lg]scale=w=230:h=230:force_original_aspect_ratio=decrease[lg2]")
fc.append(f"[{cur}][lg2]overlay=x=W-w-30:y=30,format=yuv420p[vout]")
args+=['-filter_complex',';'.join(fc),'-map','[vout]','-map','2:a','-t',str(DUR),
       '-c:v','libx264','-preset','medium','-crf','19','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT]
subprocess.run(args,check=True)
