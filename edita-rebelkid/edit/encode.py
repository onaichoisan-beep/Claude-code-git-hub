import subprocess,sys,os
if sys.argv[1]=='sheet':
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','edit/frames/f_%05d.jpg','-vf',"select='not(mod(n\\,12))',scale=135:240,drawtext=text='%{n}':x=3:y=3:fontsize=12:fontcolor=yellow:box=1:boxcolor=black,tile=12x9",'-vsync','vfr','an/video_sheet_%02d.jpg'],check=True)
else:
    os.makedirs('Video',exist_ok=True); out='Video/rebelkid reel%s.mp4'%sys.argv[2]
    if os.path.exists(out): sys.exit('exists, will not overwrite: '+out)
    subprocess.run(['ffmpeg','-v','error','-framerate','30','-i','edit/frames/f_%05d.jpg','-i','audio/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p',
      '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',out],check=True)
    print(out)
