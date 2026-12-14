import cv2, numpy as np, json, subprocess, librosa
SRC="../media/aroll_dl/A roll/roughcut.mp4"
# small frames at 25fps for cut + face detection
W,H=270,480
p=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-vf",f"fps=25,scale={W}:{H}","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
cas=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
prev=None; diffs=[]; faces=[]; i=0
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    f=np.frombuffer(b,np.uint8).reshape(H,W)
    diffs.append(0 if prev is None else float(np.mean(np.abs(f.astype(int)-prev))))
    prev=f.astype(int)
    if i%5==0:
        r=cas.detectMultiScale(f,1.1,5,minSize=(30,30))
        if len(r): x,y,w,h=max(r,key=lambda r:r[2]*r[3]); faces.append([i/25,(x+w/2)/W,(y+h/2)/H,w/W,h/H])
    i+=1
d=np.array(diffs); med=np.median(d)
cuts=[k/25 for k in range(1,len(d)-1) if d[k]>max(4*med,3) and d[k]==d[max(0,k-3):k+4].max()]
y,sr=librosa.load("/root/.claude/uploads/5fc17ff5-78cc-5c2c-b2ff-090df44894d6/e06a916e-nastelbom-hiphop-409090.mp3",sr=22050)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units="time")
onset=librosa.onset.onset_strength(y=y,sr=sr); 
rms=librosa.feature.rms(y=y)[0]; rt=librosa.frames_to_time(np.arange(len(rms)),sr=sr)
json.dump({"cuts":cuts,"faces":faces,"tempo":float(np.atleast_1d(tempo)[0]),"beats":[float(b) for b in beats],
  "music_rms":[[float(a),float(b)] for a,b in zip(rt[::22],rms[::22])],"diff_median":float(med)},open("analysis.json","w"))
print("frames",i,"cuts",len(cuts),cuts); print("tempo",tempo,"beats",len(beats),beats[:12]); print("faces",len(faces))
