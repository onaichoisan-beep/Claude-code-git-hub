import asyncio,sys,os,subprocess,http.server,threading,functools
from playwright.async_api import async_playwright
PORT=8765
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='builder')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def send_head(self):
        rng=self.headers.get('Range');path=self.translate_path(self.path)
        if not rng or not os.path.isfile(path): return super().send_head()
        size=os.path.getsize(path);a,b=rng.split('=')[1].split('-');a=int(a);b=int(b) if b else size-1
        f=open(path,'rb');f.seek(a);data=f.read(b-a+1)
        self.send_response(206);self.send_header('Content-Type',self.guess_type(path));self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Range','bytes %d-%d/%d'%(a,b,size));self.send_header('Content-Length',str(len(data)));self.end_headers()
        import io;return io.BytesIO(data)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(Q,directory='builder'));threading.Thread(target=srv.serve_forever,daemon=True).start()
FR=float(sys.argv[1]) if len(sys.argv)>1 else 0.85
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':1300,'height':1000})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto('http://127.0.0.1:%d/index.html'%PORT);await pg.wait_for_timeout(2500);await pg.evaluate('window.__hold=1;document.getElementById("bigplay").style.display="none"')
    os.makedirs('an/qc',exist_ok=True)
    nb=await pg.evaluate('BEATS.length')
    for bi in range(nb):
      for di in range(3):
        f=await pg.evaluate('(a)=>{const B=BEATS[a[0]];return Math.round(B.f0+(B.f1-B.f0)*a[1])}',[bi,FR])
        await pg.evaluate('(a)=>{window.__sel(a[0],a[1]);const v=document.getElementById("vid");v.pause();v.currentTime=a[2]/30+0.001}',[bi,di,f])
        await pg.wait_for_function('!document.getElementById("vid").seeking',timeout=5000)
        await pg.wait_for_timeout(150);await pg.evaluate('window.__draw()')
        await pg.evaluate('f=>window.__frame(f)',f)
        bb=await pg.locator('#stageWrap').bounding_box();await pg.screenshot(path='an/qc/b%02d_%d.png'%(bi+1,di),clip=bb)
    print('errors:',errs[:10])
    await b.close()
asyncio.run(main())
