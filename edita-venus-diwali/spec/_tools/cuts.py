import cv2,glob,numpy as np,json
fs=sorted(glob.glob('ref/f/*.jpg'))
prev=None;rows=[]
def h(im):
    hs=cv2.calcHist([cv2.cvtColor(im,cv2.COLOR_BGR2HSV)],[0,1],None,[30,32],[0,180,0,256]);return cv2.normalize(hs,hs)
for i,f in enumerate(fs):
    im=cv2.resize(cv2.imread(f),(180,320));
    if prev is not None:
        d=np.abs(im.astype(int)-prev.astype(int)).mean()
        # mid band (excluding top text zone y<25% and border)
        mid=np.abs(im[90:300,20:160].astype(int)-prev[90:300,20:160].astype(int)).mean()
        c=cv2.compareHist(h(im),h(prev),0)
        rows.append((i+1,round(d,1),round(mid,1),round(c,3)))
    prev=im
json.dump(rows,open('spec/_tools/diff.json','w'))
for r in rows:
    if r[2]>18 or r[3]<0.8: print(r)
