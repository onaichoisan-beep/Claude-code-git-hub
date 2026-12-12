import cv2,numpy as np,glob,json
W=json.load(open('ref/P/words.json')); ws=np.array([x['s']*30 for x in W])
fs=sorted(glob.glob('ref/P/f/*.jpg')); cnt=[]
for f in fs:
    im=cv2.imread(f); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=(((hsv[...,2]>240)&(hsv[...,1]<15))|((hsv[...,0]>135)&(hsv[...,0]<172)&(hsv[...,1]>30)&(hsv[...,1]<120)&(hsv[...,2]>200))).astype(np.uint8)
    m[int(1280*0.78):]=0  # ignore pillow
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); cnt.append(int(m.sum()))
cnt=np.array(cnt); d=np.diff(cnt)
ev=[i+1 for i in range(len(d)) if d[i]>max(250,0.25*cnt[i]) and (i==0 or d[i-1]<=max(250,0.25*cnt[i-1]))]
leads=[]
for e in ev:
    later=ws[(ws>=e-3)&(ws<=e+15)]
    if len(later): leads.append(later[0]-e)
leads=np.array(leads)
print('appear events',len(ev),'matched',len(leads)); print('lead frames (word onset - text appear): median %.1f mean %.1f p25 %.1f p75 %.1f'%(np.median(leads),leads.mean(),np.percentile(leads,25),np.percentile(leads,75)))
print('caption change interval median frames', np.median(np.diff(ev)))
json.dump({'events':ev,'leads':leads.tolist()},open('an/ref_lead.json','w'))
