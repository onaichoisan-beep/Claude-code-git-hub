# Before/after showcase reels: CSS layout -> bg/fg PNGs (Playwright), then ffmpeg composites the two videos into rounded panels.
import asyncio,os,subprocess,json,numpy as np,cv2,sys
from playwright.async_api import async_playwright
F='file://'+os.path.abspath('web/fonts')+'/'
import base64
def ff(n,f): return "@font-face{font-family:%s;src:url(data:font/woff2;base64,%s)}"%(n,base64.b64encode(open('web/fonts/'+f,'rb').read()).decode())
FONTS=ff('I','Inter-700-normal.woff2')+ff('AB','ArchivoBlack-400-normal.woff2')+ff('DS','DMSerifDisplay-400-normal.woff2')
def star(x,y,s,c,rot=0,o=1):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;transform:rotate(%ddeg);opacity:%s" width="%d" height="%d" viewBox="0 0 24 24"><path d="M12 1.8l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.7-6.2 3.7 1.6-7L2 9l7.1-.6z" fill="%s" stroke="#00000018" stroke-width=".6" stroke-linejoin="round"/></svg>'%(x,y,rot,o,s,s,c)
def ostar(x,y,s,c,rot=0):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;transform:rotate(%ddeg)" width="%d" height="%d" viewBox="0 0 24 24"><path d="M12 2.5l2.7 6.3 6.8.5-5.2 4.5 1.6 6.7L12 17l-5.9 3.5 1.6-6.7L2.5 9.3l6.8-.5z" fill="none" stroke="%s" stroke-width="1.5" stroke-linejoin="round"/></svg>'%(x,y,rot,s,s,c)
import random
random.seed(11)
V={}
# 1 cream stars, equal panels
cols=['#E07BB5','#5FAF7E','#9C6B43','#7DB6E8','#E5605E']
st=''.join(star(x,y,random.choice([56,64,72]),random.choice(cols),random.randint(-25,25)) for x,y in [(250,90),(520,210),(110,260),(640,420),(980,280),(1000,700),(-10,940),(990,1180),(300,1470),(560,1460),(60,1580),(820,1600),(240,1760),(610,1780),(980,1500)])
V['cream_stars']=dict(
 bg='<div style="position:absolute;inset:0;background:#FBF5EA"></div>'+st+
 '<div style="position:absolute;left:84px;width:816px;top:478px;text-align:center;font:700 64px I;letter-spacing:-.06em;color:#3b3536;text-shadow:5px 6px 0 #c9c2c4">The difference editing makes</div>'+
 '<div style="position:absolute;left:84px;width:400px;top:1330px;text-align:center;font:700 92px I;letter-spacing:-.06em;color:#3b3536;text-shadow:5px 6px 0 #c9c2c4">Before</div>'+
 '<div style="position:absolute;left:500px;width:400px;top:1330px;text-align:center;font:700 92px I;letter-spacing:-.06em;color:#3b3536;text-shadow:5px 6px 0 #c9c2c4">After</div>',
 fg='', panels=[('before',84,590,400,711,6),('after',500,590,400,711,6)])
# 2 blush wavy stripes, overlapping, After bigger
waves=''.join('<path d="M%d 0 q14 60 0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120 t0 120" fill="none" stroke="#E79AB8" stroke-width="5"/>'%x for x in range(20,1100,62))
V['blush_stripes']=dict(
 bg='<div style="position:absolute;inset:0;background:#FCEFE6"></div><svg style="position:absolute;inset:0" width="1080" height="1920">'+waves+'</svg>'+
 '<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font:52px AB;letter-spacing:-.01em;color:#1b1416">THE DIFFERENCE EDITING MAKES</div>'+
 '<div style="position:absolute;left:84px;top:560px;font:56px AB;color:#1b1416">Before</div>'+
 '<div style="position:absolute;left:560px;top:420px;font:56px AB;color:#1b1416">After</div>'+
 '<div style="position:absolute;left:0;right:0;top:1470px;text-align:center;font:44px AB;color:#1b1416">DM for edits like this</div>',
 fg='', panels=[('before',40,650,400,711,34),('after',372,510,520,924,40)])
# 3 pink gingham scrapbook, After big left with white border, Raw small right
ging='background:repeating-linear-gradient(0deg,#F7C6DC55 0 60px,transparent 60px 120px),repeating-linear-gradient(90deg,#F7C6DC88 0 60px,#fff6fa 60px 120px)'
torn='<svg style="position:absolute;left:0;top:0" width="1080" height="1920"><path d="M0 360 L60 330 L120 372 L200 338 L270 380 L350 344 L430 386 L520 340 L600 378 L690 336 L770 382 L860 342 L940 376 L1020 338 L1080 360 L1080 1560 L1010 1590 L930 1552 L850 1596 L760 1558 L680 1600 L600 1560 L510 1598 L430 1556 L340 1594 L260 1554 L170 1596 L90 1558 L0 1590 Z" fill="#FBE3EE" opacity=".92"/></svg>'
V['pink_scrapbook']=dict(
 bg='<div style="position:absolute;inset:0;'+ging+'"></div>'+torn+
 '<div style="position:absolute;left:70px;top:236px;font:150px DS;color:#fff;text-shadow:6px 7px 0 #3a2430;letter-spacing:-.01em">Edited</div>'+
 '<div style="position:absolute;left:640px;top:520px;font:120px DS;color:#fff;text-shadow:5px 6px 0 #3a2430">Raw</div>'+
 '<div style="position:absolute;left:70px;top:430px;width:540px;height:960px;background:#fff;box-shadow:0 18px 40px #3a243040;transform:rotate(-1.5deg)"></div>'+
 '<div style="position:absolute;left:84px;width:816px;top:1408px;text-align:center;white-space:nowrap;font:56px DS;color:#fff;text-shadow:5px 6px 0 #3a2430">The difference editing makes</div>'+
 '<div style="position:absolute;left:84px;width:816px;top:1484px;text-align:center;font:600 30px I;letter-spacing:.08em;color:#3a2430">DM FOR EDITS LIKE THIS</div>',
 fg=star(590,410,110,'#F59BC4',14)+star(40,1300,90,'#FBE07A',-12)+ostar(880,1290,80,'#C9577F',10)+ostar(500,250,70,'#C9577F',-8),
 panels=[('after',90,450,500,889,0),('before',640,690,300,533,18)])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=await b.new_page(viewport={'width':1080,'height':1920})
    for k,v in V.items():
      for layer in ['bg','fg']:
        await pg.set_content('<html><head><style>%s body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:transparent}</style></head><body>%s</body></html>'%(FONTS,v[layer]))
        await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
        await pg.screenshot(path='ba/%s_%s.png'%(k,layer),omit_background=True)
    await b.close()
asyncio.run(main())
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 15
SUF=sys.argv[2] if len(sys.argv)>2 else ''
ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else list(V)
SRC={'before':'aroll/rough_edit.mp4','after':'Video/rebelkid reel v1.mp4'}
os.makedirs('Video',exist_ok=True)
for k,v in [(k,V[k]) for k in ONLY]:
    ins=['-loop','1','-i','ba/%s_bg.png'%k];fc=[];last='[0:v]';n=1
    for (src,x,y,w,h,r) in v['panels']:
        m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-1-r,h-1),255,-1);cv2.rectangle(m,(0,r),(w-1,h-1-r),255,-1)
        for cx,cy in [(r,r),(w-1-r,r),(r,h-1-r),(w-1-r,h-1-r)]:
            if r: cv2.circle(m,(cx,cy),r,255,-1,cv2.LINE_AA)
        mp='ba/mask_%s_%s.png'%(k,src);cv2.imwrite(mp,m)
        ins+=['-i',SRC[src],'-loop','1','-i',mp]
        fc.append('[%d:v]scale=%d:%d:flags=lanczos,fps=30,format=rgba[v%d];[%d:v]format=gray,scale=%d:%d[m%d];[v%d][m%d]alphamerge[p%d];%s[p%d]overlay=%d:%d:shortest=0[o%d]'%(n,w,h,n,n+1,w,h,n,n,n,n,last,n,x,y,n))
        last='[o%d]'%n;n+=2
    ins+=['-loop','1','-i','ba/%s_fg.png'%k]
    fc.append('%s[%d:v]overlay=0:0,format=yuv420p[out]'%(last,n))
    aidx=[i for i,pnl in enumerate(v['panels']) if pnl[0]=='after'][0]*2+1
    out='Video/before-after %s%s.mp4'%(k.replace('_',' '),SUF)
    if os.path.exists(out): print('exists, skip',out);continue
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','%d:a'%aidx,'-t',str(DUR),
      '-af','afade=t=out:st=%s:d=0.6'%(DUR-0.6),'-r','30','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',out],check=True)
    print(out)
