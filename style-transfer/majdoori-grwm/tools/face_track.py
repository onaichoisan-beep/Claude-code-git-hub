import cv2,numpy as np,glob,json
fs=sorted(glob.glob('aroll/fr/*.jpg'))
det=cv2.FaceDetectorYN.create('_tools/yunet.onnx','',(360,640),0.6,0.3,5000)
raw=[]
for f in fs:
  im=cv2.imread(f); _,r=det.detect(im)
  d=[] if r is None else [tuple(map(int,q[:4])) for q in r]
  if len(d): x,y,w,h=max(d,key=lambda r:r[2]*r[3]); raw.append([x*3,y*3,(x+w)*3,(y+h)*3])  # 1080 space
  else: raw.append(None)
n=len(raw); ok=sum(r is not None for r in raw); print('detected',ok,'/',n)
# interpolate gaps
idx=[i for i,r in enumerate(raw) if r]
arr=np.array([raw[i] for i in idx],float)
full=np.stack([np.interp(range(n),idx,arr[:,k]) for k in range(4)],1)
# head top ~ y0 - 0.35h ; chin = y1 + 5% h (+ beard margin): haar box ends ~ mouth/chin
out=[]
for i in range(n):
  lo,hi=max(0,i-3),min(n,i+4)
  x0=full[lo:hi,0].min(); x1=full[lo:hi,2].max(); y0=full[lo:hi,1].min(); y1=full[lo:hi,3].max(); h=y1-y0
  out.append([int(y0-0.35*h),int(y1+0.05*h),int(x0-0.1*h),int(x1+0.1*h)])
json.dump(out,open('aroll/faces.json','w'))
# QC sheet every 12th frame
ims=[]
for i in range(0,n,12):
  im=cv2.imread(fs[i]); t,c,x0,x1=[v/3 for v in out[i]]
  cv2.rectangle(im,(int(x0),int(t)),(int(x1),int(c)),(0,255,0),2); cv2.line(im,(0,int(c)),(360,int(c)),(0,0,255),2)
  if raw[i] is None: cv2.putText(im,'interp',(5,20),0,0.6,(0,255,255),2)
  cv2.putText(im,str(i),(5,630),0,0.6,(255,255,255),2)
  ims.append(cv2.resize(im,(120,213)))
while len(ims)%14: ims.append(np.zeros_like(ims[0]))
cv2.imwrite('an/faces_qc.jpg',np.vstack([np.hstack(ims[i:i+14]) for i in range(0,len(ims),14)]))
