import cv2,glob,numpy as np,json
fs=sorted(glob.glob('ref/f/*.jpg'))
res=[]
for i,f in enumerate(fs):
    im=cv2.imread(f); H,W=im.shape[:2]
    # stripe signature: strong periodic horizontal gradient & light & low sat along column bands
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    light=(hsv[...,2]>175)&(hsv[...,1]<70)
    # left margin width: for rows 400-900, count consecutive light-ish columns from left using column mean
    colL=light[300:1000].mean(0); rowL=light[:,60:660].mean(1)
    def run(a,th=0.8):
        n=0
        for v in a:
            if v>th: n+=1
            else: break
        return n
    l=run(colL); r=run(colL[::-1]); t=run(rowL,0.75); b=run(rowL[::-1],0.75)
    res.append((i+1,l,r,t,b))
json.dump(res,open('spec/_tools/framebox.json','w'))
last=None
for x in res:
    k=x[1:]
    if last is None or max(abs(a-b) for a,b in zip(k,last))>3: print(x)
    last=k
