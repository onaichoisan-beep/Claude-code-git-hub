import cv2, numpy as np, sys, json, glob
fs = sorted(glob.glob(sys.argv[1]+'/*.jpg')); out=[]
prev=None
for i,f in enumerate(fs):
    im=cv2.resize(cv2.imread(f),(180,320)); g=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    h=cv2.calcHist([g],[0,1],None,[30,16],[0,180,0,256]); cv2.normalize(h,h)
    if prev is not None:
        pim,ph=prev
        mad=float(np.abs(im.astype(int)-pim.astype(int)).mean())
        mt=float(np.abs(im[:160].astype(int)-pim[:160].astype(int)).mean()); mb=float(np.abs(im[160:].astype(int)-pim[160:].astype(int)).mean())
        hc=float(cv2.compareHist(h,ph,cv2.HISTCMP_CORREL))
        out.append([i,round(mad,2),round(mt,2),round(mb,2),round(hc,3)])
    prev=(im,h)
json.dump(out,open(sys.argv[2],'w'))
a=np.array(out); med=np.median(a[:,1])
cuts=[r for r in out if r[1]>max(12,4*med) and r[4]<0.9]
dup=sum(1 for r in out if r[1]<0.3)
print('frames',len(fs),'median mad',med,'dup frames',dup)
for r in cuts: print('CUT f%d t=%.2f mad=%.1f top=%.1f bot=%.1f hc=%.2f'%(r[0],r[0]/30,r[1],r[2],r[3],r[4]))
