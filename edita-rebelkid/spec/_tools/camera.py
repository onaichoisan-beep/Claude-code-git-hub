import cv2,numpy as np,glob,json
fs=sorted(glob.glob('ref/P/f/*.jpg')); orb=cv2.ORB_create(1500); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
prev=None; out=[]
for i,f in enumerate(fs):
    g=cv2.cvtColor(cv2.resize(cv2.imread(f),(360,640)),cv2.COLOR_BGR2GRAY)
    k,d=orb.detectAndCompute(g,None)
    if prev is not None and d is not None and prev[1] is not None:
        m=bf.match(prev[1],d)
        if len(m)>30:
            a=np.float32([prev[0][x.queryIdx].pt for x in m]); b=np.float32([k[x.trainIdx].pt for x in m])
            M,inl=cv2.estimateAffinePartial2D(a,b,ransacReprojThreshold=2)
            if M is not None and inl.sum()>25:
                s=float(np.hypot(M[0,0],M[1,0])); out.append([i,round(s,4),round(float(M[0,2]),1),round(float(M[1,2]),1),int(inl.sum())]); prev=(k,d); continue
        out.append([i,None,None,None,0])
    prev=(k,d)
json.dump(out,open('an/ref_camera.json','w'))
# summarise: cuts where scale jumps, and slow zoom runs
jumps=[r for r in out if r[1] and abs(r[1]-1)>0.03]
print('scale jumps (punch in/out at cut):'); [print('  f%d t=%.2f s=%.3f'%(r[0],r[0]/30,r[1])) for r in jumps]
# run-length of continuous small zoom
run=[];cum=1;start=None
for r in out:
    if r[1] and abs(r[1]-1)<0.03:
        if start is None: start=r[0];cum=1
        cum*=r[1]
    else:
        if start is not None and r[0]-start>20: run.append((start,r[0],cum))
        start=None
print('continuous shots: start end cumulative-scale (>1 = zooming in)')
for a,b,c in run: print('  f%d-f%d (%.1fs) cum %.3f  %.2f%%/s'%(a,b,(b-a)/30,c,(c-1)*100/((b-a)/30)))
