import cv2,numpy as np,asyncio,os
from playwright.async_api import async_playwright
im=cv2.resize(cv2.imread('ref/P/f/01050.jpg'),(1080,1920)); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
# find serif line rows inside y 380-520
reg=hsv[380:520,60:1020]; m=((reg[...,2]>215)&(reg[...,1]<45)).astype(np.uint8)
rows=m.sum(1); print('rows on', np.where(rows>5)[0][[0,-1]]+380)
cv2.imwrite('an/serif_ref.png',m*255)
def crop(m):
    ys,xs=np.where(m>0); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
# take first text line only
on=rows>5; y=np.argmax(on); y1=y
while y1<len(on) and (on[y1] or on[min(len(on)-1,y1+1)] or on[min(len(on)-1,y1+2)]): y1+=1
R=crop(m[max(0,y-2):y1+2]); print('line h',R.shape)
cv2.imwrite('an/serif_refline.png',R*255)
F={'DM Serif Display':'DMSerifDisplay-400-italic.woff2','Cormorant Garamond':'CormorantGaramond-500-italic.woff2','Libre Bodoni':'LibreBodoni-400-italic.woff2','Newsreader':'Newsreader-400-italic.woff2','Fraunces':'Fraunces-400-italic.woff2','Instrument Serif':'InstrumentSerif-400-italic.woff2','Playfair Display':'PlayfairDisplay-400-italic.woff2','Bodoni Moda':'BodoniModa-400-italic.woff2','Libre Caslon Text':'LibreCaslonText-400-italic.woff2'}
def ncc(a,b):
    b=cv2.GaussianBlur(cv2.resize(b.astype(np.float32),(a.shape[1],a.shape[0])),(0,0),2.5);a=cv2.GaussianBlur(a.astype(np.float32),(0,0),2.5)
    a=(a-a.mean())/(a.std()+1e-6);b=(b-b.mean())/(b.std()+1e-6);return float((a*b).mean())
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=await br.new_page(viewport={'width':2400,'height':300})
    for fam,fn in F.items():
      best=(-1,0)
      for ls in [-0.05,-0.035,-0.02,-0.01,0]:
        open('web/_fm.html','w').write("<style>@font-face{font-family:X;src:url(fonts/%s)}body{margin:0;background:#000}</style><div style='font-family:X;font-style:italic;font-size:120px;letter-spacing:%sem;color:#fff;padding:30px;white-space:nowrap;display:inline-block'>Break these goals into achievable</div>"%(fn,ls))
        await pg.goto('file://'+os.path.abspath('web/_fm.html')); await pg.wait_for_timeout(100)
        g=cv2.imdecode(np.frombuffer(await pg.screenshot(),np.uint8),0)
        s=ncc(R,crop((g>128).astype(np.uint8)))
        if s>best[0]: best=(s,ls)
      print('%-18s NCC %.3f @ %s'%(fam,*best))
    await br.close()
asyncio.run(main())
