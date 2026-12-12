import cv2,numpy as np,json
cap=cv2.VideoCapture('aroll/rough.mp4')
fd=cv2.FaceDetectorYN.create('_tools/yunet.onnx','',(360,640),0.6,0.3,50)
R=[];i=0
while True:
    ok,im=cap.read()
    if not ok: break
    s=cv2.resize(im,(360,640)); _,f=fd.detect(s)
    if f is not None and len(f): x,y,w,h=max(f[:,:4],key=lambda r:r[2]*r[3]); R.append([y*3,(y+h+0.05*h)*3,x*3,(x+w)*3])
    else: R.append(None)
    i+=1
n=len(R); out=[]
for k in range(n):
    win=[R[j] for j in range(max(0,k-3),min(n,k+4)) if R[j]]
    out.append([round(min(w[0] for w in win)),round(max(w[1] for w in win)),round(min(w[2] for w in win)),round(max(w[3] for w in win))] if win else None)
json.dump(out,open('spec/faces.json','w'))
open('web/faces.js','w').write('window.FACES='+json.dumps(out)+';')
print(n,'frames, detected',sum(1 for r in R if r),'; none-runs:')
run=None
for k,r in enumerate(out):
    if r is None and run is None: run=k
    if r is not None and run is not None: print(f'  {run}-{k-1}',end=''); run=None
if run is not None: print(f'  {run}-{n-1}')
print(); print('top range',min(r[0] for r in out if r),max(r[0] for r in out if r),'chin range',min(r[1] for r in out if r),max(r[1] for r in out if r))
# QC image every 30 frames
cap=cv2.VideoCapture('aroll/rough.mp4'); tiles=[];k=0
while True:
    ok,im=cap.read()
    if not ok: break
    if k%30==0:
        t=cv2.resize(im,(180,320)); r=out[k]
        if r: cv2.rectangle(t,(r[2]//6,r[0]//6),(r[3]//6,r[1]//6),(0,255,0),1); cv2.line(t,(0,r[1]//6),(180,r[1]//6),(0,0,255),2)
        cv2.putText(t,str(k),(3,14),0,0.45,(0,255,255),1); tiles.append(t)
    k+=1
while len(tiles)%14: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite('an/faces_qc.jpg',np.vstack([np.hstack(tiles[i:i+14]) for i in range(0,len(tiles),14)]))
