import cv2,numpy as np,sys,json
# usage: frame x0 y0 x1 y1 mode(white|cream|lilac)
def ink(n,x0,y0,x1,y1,mode):
    im=cv2.imread(f'ref/f/{n:05d}.jpg')[y0:y1,x0:x1]
    b,g,r=[im[...,i].astype(int) for i in range(3)]
    if mode=='white': m=(r>215)&(g>215)&(b>205)
    elif mode=='cream': m=(r>220)&(g>210)&(b<200)&(r-b>45)
    else: m=(r>200)&(b>200)&(g<200)
    m=m.astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    ys,xs=np.nonzero(m)
    if len(xs)==0: return None
    # largest component cluster bbox via percentiles
    bb=(xs.min(),ys.min(),xs.max(),ys.max())
    col=np.median(im[m>0],0)[::-1].astype(int)
    return m[bb[1]:bb[3]+1,bb[0]:bb[2]+1],(bb[0]+x0,bb[1]+y0,bb[2]+x0,bb[3]+y0),'#%02x%02x%02x'%tuple(col)
if __name__=='__main__':
    a=sys.argv; r=ink(int(a[1]),*map(int,a[2:6]),a[6]); m,bb,c=r
    cv2.imwrite(a[7],m*255); print(bb,c, 'w',bb[2]-bb[0],'h',bb[3]-bb[1])
