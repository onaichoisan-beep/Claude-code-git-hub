import cv2,numpy as np
shots=[(68,105),(138,194),(218,286),(287,356),(394,429),(430,478),(479,543),(544,565),(657,780)]
orb=cv2.ORB_create(3000); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def g(n): return cv2.cvtColor(cv2.imread(f'ref/f/{n:05d}.jpg'),cv2.COLOR_BGR2GRAY)
for a,b in shots:
    ref=g(a); k0,d0=orb.detectAndCompute(ref,None); out=[]
    for n in range(a,b+1,6):
        k1,d1=orb.detectAndCompute(g(n),None); m=bf.match(d0,d1)
        p0=np.float32([k0[x.queryIdx].pt for x in m]); p1=np.float32([k1[x.trainIdx].pt for x in m])
        M,inl=cv2.estimateAffinePartial2D(p0,p1,method=cv2.RANSAC,ransacReprojThreshold=3)
        s=np.hypot(M[0,0],M[1,0]); out.append(f"{n}:{s:.3f}")
    print(a,b,' '.join(out))
