import cv2,numpy as np,mediapipe as mp,subprocess,time
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
opt=vision.ImageSegmenterOptions(base_options=mpt.BaseOptions(model_asset_path='_tools/selfie_multiclass.tflite'),running_mode=vision.RunningMode.VIDEO,output_confidence_masks=True)
seg=vision.ImageSegmenter.create_from_options(opt)
cap=cv2.VideoCapture('aroll/rough_edit.mp4');W,H=720,1280
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H*2),'-r','30','-i','-','-i','aroll/rough_edit.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','23','-preset','medium','-g','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','builder/aroll.mp4'],stdin=subprocess.PIPE)
prev=None;i=0;t=time.time()
while True:
    ok,f=cap.read()
    if not ok: break
    rgb=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
    r=seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb),int(i*1000/30))
    m=1-r.confidence_masks[0].numpy_view()
    m=cv2.resize(m,(W,H))
    if prev is not None: m=0.6*m+0.4*prev
    prev=m
    a=np.clip((m-0.35)/0.3,0,1); a=cv2.GaussianBlur(a,(0,0),1.2)
    out=np.vstack([f,np.repeat((a*255).astype(np.uint8)[...,None],3,2)])
    ff.stdin.write(out.tobytes()); i+=1
    if i==300: print('300 frames in %.1fs'%(time.time()-t),flush=True)
    if i%200==0: cv2.imwrite('an/matte_%04d.jpg'%i,cv2.resize(out,(360,1280)))
ff.stdin.close();ff.wait();print('frames',i,'time %.1fs'%(time.time()-t))
