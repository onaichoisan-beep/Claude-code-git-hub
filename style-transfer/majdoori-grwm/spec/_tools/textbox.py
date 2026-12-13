import cv2,numpy as np,sys
def cmask(im,mode):
  c=im.astype(int); B,G,R=c[...,0],c[...,1],c[...,2]
  if mode=='w': m=(B>228)&(G>228)&(R>228)
  elif mode=='y': m=(R>225)&(G>220)&(B<205)&(B>120)&(R-B>35)
  elif mode=='p': m=(R>215)&(B>200)&(G<215)&(R-G>12)
  return m.astype(np.uint8)
def boxes(n,mode,region=(0,0,720,1280),minA=30):
  im=cv2.imread('ref/f/%05d.jpg'%n); x0,y0,x1,y1=region
  m=cmask(im[y0:y1,x0:x1],mode)
  m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
  n_,lab,st,_=cv2.connectedComponentsWithStats(m)
  bs=[(st[i,0]+x0,st[i,1]+y0,st[i,0]+st[i,2]+x0,st[i,1]+st[i,3]+y0,st[i,4]) for i in range(1,n_) if st[i,4]>=minA]
  return bs
if __name__=='__main__':
  n=int(sys.argv[1]); mode=sys.argv[2]; reg=tuple(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else (0,0,720,1280)
  bs=boxes(n,mode,reg)
  # cluster into lines by y overlap
  bs.sort(key=lambda b:b[1])
  lines=[]
  for b in bs:
    for L in lines:
      if b[1]<L[3]-5 and b[3]>L[1]+5: L[0]=min(L[0],b[0]);L[1]=min(L[1],b[1]);L[2]=max(L[2],b[2]);L[3]=max(L[3],b[3]);L[4]+=b[4];break
    else: lines.append(list(b))
  for L in lines:
    if L[4]>150: print(n,mode,L)
