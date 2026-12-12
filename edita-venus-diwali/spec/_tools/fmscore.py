import cv2,glob,numpy as np,collections
res=collections.defaultdict(list)
for f in glob.glob('spec/_tools/fm/*.png'):
    wid,font,ls=f.split('/')[-1][:-4].split('__')
    im=cv2.imread(f,0); ys,xs=np.nonzero(im>128)
    c=(im[ys.min():ys.max()+1,xs.min():xs.max()+1]>128).astype(np.float32)
    r=(cv2.imread(f'an/ink/{wid}.png',0)>128).astype(np.float32)
    ar=r.shape[1]/r.shape[0]; ac=c.shape[1]/c.shape[0]
    c=cv2.resize(c,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA)
    a=r-r.mean(); b=c-c.mean(); ncc=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
    pen=abs(np.log(ar/ac))
    res[wid].append((round(ncc-pen,3),round(ncc,3),round(ar/ac,2),font,ls))
for k,v in res.items():
    v.sort(reverse=True); print(k, v[:4])
