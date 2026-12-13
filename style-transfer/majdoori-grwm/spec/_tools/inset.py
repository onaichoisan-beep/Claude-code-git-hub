import cv2,numpy as np,json
def bbox(n):
  im=cv2.imread('ref/f/%05d.jpg'%n).astype(np.float32)
  g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
  # background stripes: vertical, so pixel ~ equals pixel 6 rows below; video differs
  d=np.abs(g[6:]-g[:-6]); d=np.vstack([d,np.zeros((6,g.shape[1]))])
  m=(cv2.blur(d,(9,9))>6).astype(np.uint8)
  cols=m.mean(0); rows=m.mean(1)
  xs=np.where(cols>0.35)[0]; ys=np.where(rows>0.35)[0]
  if len(xs)==0: return None
  return [int(xs[0]),int(ys[0]),int(xs[-1]),int(ys[-1])]
out={}
for n in range(1,781):
  out[n]=bbox(n)
json.dump(out,open('an/inset.json','w'))
prev=None
for n in range(1,781):
  b=out[n]
  if b!=prev: print(n,b)
  prev=b
