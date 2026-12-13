import cv2,numpy as np,glob,json,sys
fs=sorted(glob.glob(sys.argv[1]+'/*.jpg'))
prev=None;rows=[]
for i,f in enumerate(fs):
  im=cv2.resize(cv2.imread(f),(180,320)); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
  hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
  h=cv2.calcHist([hsv],[0,1],None,[30,32],[0,180,0,256]); cv2.normalize(h,h)
  if prev is not None:
    d=np.abs(g.astype(float)-prev[0]).mean()
    dm=np.abs(g[60:260].astype(float)-prev[0][60:260]).mean()
    c=cv2.compareHist(h,prev[1],cv2.HISTCMP_CORREL)
    rows.append((i+1,round(d,1),round(dm,1),round(c,3)))
  prev=(g.astype(float),h)
json.dump(rows,open(sys.argv[2],'w'))
for r in rows:
  if r[2]>14 or r[3]<0.8: print(r)
