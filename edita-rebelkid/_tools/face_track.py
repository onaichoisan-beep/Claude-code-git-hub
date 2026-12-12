import cv2,numpy as np,json
cap=cv2.VideoCapture('aroll/rough_edit.mp4'); det=cv2.FaceDetectorYN.create('_tools/yunet.onnx','',(360,640),0.6)
raw=[];S=1080/360
while True:
    ok,f=cap.read()
    if not ok: break
    _,fs=det.detect(cv2.resize(f,(360,640)))
    if fs is not None and len(fs): x,y,w,h=max(fs[:,:4].tolist(),key=lambda r:r[2]*r[3]); raw.append([y*S,(y+h*1.05)*S,x*S,(x+w)*S])
    else: raw.append(None)
n=len(raw); arr=np.array([r if r else [np.nan]*4 for r in raw],float)
# fill gaps by interpolation
for k in range(4):
    v=arr[:,k]; idx=np.arange(n); good=~np.isnan(v)
    arr[:,k]=np.interp(idx,idx[good],v[good])
chin=np.array([arr[max(0,i-3):i+4,1].max() for i in range(n)])
top=np.array([arr[max(0,i-3):i+4,0].min() for i in range(n)])
out=[[int(top[i]),int(chin[i]),int(arr[i,2]),int(arr[i,3])] for i in range(n)]
open('web/faces.js','w').write('window.FACES=%s;\n'%json.dumps(out))
print('frames',n,'detected',sum(r is not None for r in raw),'top range',int(top.min()),int(top.max()),'chin range',int(chin.min()),int(np.median(chin)),int(chin.max()))
# QC sheet
cap=cv2.VideoCapture('aroll/rough_edit.mp4'); tiles=[];i=0
while True:
    ok,f=cap.read()
    if not ok: break
    if i%45==0:
        f=cv2.resize(f,(1080,1920)); t,c,x0,x1=out[i]
        cv2.line(f,(0,c),(1080,c),(0,0,255),6); cv2.line(f,(0,t),(1080,t),(0,255,0),6)
        cv2.putText(f,'%d'%i,(20,80),0,2.5,(0,255,255),5); tiles.append(cv2.resize(f,(180,320)))
    i+=1
while len(tiles)%10: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite('an/faces_qc.jpg',np.vstack([np.hstack(tiles[r:r+10]) for r in range(0,len(tiles),10)]))
