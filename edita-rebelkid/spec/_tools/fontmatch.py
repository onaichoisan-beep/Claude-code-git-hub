import cv2, numpy as np, asyncio, base64, json, sys
from playwright.async_api import async_playwright
# (frame, word, mask kind, bbox at 720 res approx y0,y1,x0,x1 at 1080 scale)
TESTS=[(900,'specific','pink',(820,1150,30,1050)),(2085,'change','pink',(1110,1440,40,1040)),(345,'milestones','pink',(350,480,200,890)),(135,'Need','white',(840,1100,190,890))]
SANS=[('Inter',600),('Inter',500),('Inter',700),('Inter Tight',600),('Inter Tight',500),('Instrument Sans',600),('Hanken Grotesk',600),('Archivo',600),('Helvetica',700),('Arial',700)]
def refmask(f,kind,b):
    im=cv2.imread('ref/P/f/%05d.jpg'%f); im=cv2.resize(im,(1080,1920))
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); y0,y1,x0,x1=b; h=hsv[y0:y1,x0:x1]
    if kind=='pink': m=(h[...,0]>135)&(h[...,0]<172)&(h[...,1]>30)&(h[...,1]<120)&(h[...,2]>200)
    else: m=(h[...,2]>238)&(h[...,1]<22)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    ys,xs=np.where(m>0); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
def crop(m):
    ys,xs=np.where(m>0); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
def ncc(a,b):
    b=cv2.resize(b.astype(np.float32),(a.shape[1],a.shape[0])); a=a.astype(np.float32)
    a=(a-a.mean())/(a.std()+1e-6); b=(b-b.mean())/(b.std()+1e-6); return float((a*b).mean())
FACES={'Inter':'Inter-600-normal.woff2','Inter Tight':'InterTight-600-normal.woff2','Instrument Sans':'InstrumentSans-600-normal.woff2','Hanken Grotesk':'HankenGrotesk-600-normal.woff2','Archivo':'Archivo-600-normal.woff2'}
async def main():
    css=''.join("@font-face{font-family:'%s';src:url(fonts/%s);font-weight:100 900}"%(k,v) for k,v in FACES.items())
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=await br.new_page(viewport={'width':1400,'height':500})
        res={}
        for f,word,kind,b in TESTS:
            R=refmask(f,kind,b)
            for fam,w in SANS:
                best=(-1,0)
                for ls in [-0.08,-0.06,-0.04,-0.02,0]:
                    html="<html><head><style>%s body{margin:0;background:#000}</style></head><body><div style=\"font-family:'%s';font-weight:%d;font-size:300px;letter-spacing:%sem;color:#fff;padding:40px;white-space:nowrap;display:inline-block\">%s</div></body></html>"%(css,fam,w,ls,word)
                    open('web/_fm.html','w').write(html); await pg.goto('file://'+__import__('os').path.abspath('web/_fm.html')); await pg.wait_for_timeout(80)
                    png=await pg.screenshot(); im=cv2.imdecode(np.frombuffer(png,np.uint8),0)
                    s=ncc(R,crop((im>128).astype(np.uint8))); 
                    if s>best[0]: best=(s,ls)
                res.setdefault('%s %d'%(fam,w),[]).append(best)
        await br.close()
    for k,v in sorted(res.items(),key=lambda kv:-np.mean([x[0] for x in kv[1]])):
        print('%-22s mean NCC %.3f  per-word %s'%(k,np.mean([x[0] for x in v]),' '.join('%.3f@%s'%x for x in v)))
asyncio.run(main())
