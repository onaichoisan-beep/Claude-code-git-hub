import cv2, numpy as np, sys
S=1.5  # 720->1080
def masks(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    white=((hsv[...,2]>238)&(hsv[...,1]<22)).astype(np.uint8)
    pink=((hsv[...,0]>135)&(hsv[...,0]<172)&(hsv[...,1]>30)&(hsv[...,1]<120)&(hsv[...,2]>200)).astype(np.uint8)
    red=(((hsv[...,0]<6)|(hsv[...,0]>172))&(hsv[...,1]>170)&(hsv[...,2]>120)).astype(np.uint8)
    return dict(white=white,pink=pink,red=red)
for fn in sys.argv[1:]:
    im=cv2.imread('ref/P/f/%05d.jpg'%int(fn))
    print('=== frame',fn)
    for k,m in masks(im).items():
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
        rows=m.sum(1); on=rows>3
        # line segments
        y=0;H=len(on)
        while y<H:
            if on[y]:
                y0=y
                while y<H and on[y]: y+=1
                if y-y0>=8:
                    seg=m[y0:y]; cols=np.where(seg.sum(0)>0)[0]
                    x0,x1=cols.min(),cols.max()
                    if x1-x0>20:
                        px=im[y0:y,x0:x1+1][seg[:,x0:x1+1]>0]
                        col='#%02x%02x%02x'%tuple(int(v) for v in np.median(px,0)[::-1])
                        print('  %-5s y %4.0f-%4.0f h %3.0f  x %4.0f-%4.0f w %4.0f cx %4.0f  col %s'%(k,y0*S,y*S,(y-y0)*S,x0*S,x1*S,(x1-x0)*S,(x0+x1)/2*S,col))
            else: y+=1
