# Render the chosen edit frame by frame from the builder engine at 1080x1920 (headless Chromium).
import asyncio,sys,os,json,threading,functools,http.server,io
from playwright.async_api import async_playwright
PORT=int(sys.argv[3]) if len(sys.argv)>3 else 8770
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def handle(self):
        try: super().handle()
        except (ConnectionResetError,BrokenPipeError): pass
    def send_head(self):
        rng=self.headers.get('Range');path=self.translate_path(self.path)
        if not rng or not os.path.isfile(path): return super().send_head()
        size=os.path.getsize(path);a,b=rng.split('=')[1].split('-');a=int(a);b=int(b) if b else size-1
        f=open(path,'rb');f.seek(a);data=f.read(b-a+1)
        self.send_response(206);self.send_header('Content-Type',self.guess_type(path));self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Range','bytes %d-%d/%d'%(a,b,size));self.send_header('Content-Length',str(len(data)));self.end_headers()
        return io.BytesIO(data)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(Q,directory='edit/hq'));threading.Thread(target=srv.serve_forever,daemon=True).start()
F0,F1=int(sys.argv[1]),int(sys.argv[2])
CH=open('edit/choices.json').read()
os.makedirs('edit/frames',exist_ok=True)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('rsb.v1',%s)"%json.dumps(CH))
    await pg.goto('http://127.0.0.1:%d/index.html'%PORT);await pg.wait_for_timeout(2500)
    await pg.add_style_tag(content="header,#side,#tl,.notes,#bigplay{display:none!important}main{padding:0!important;display:block!important}#stageWrap{position:fixed!important;left:0;top:0;width:1080px!important;height:1920px!important;border-radius:0!important;box-shadow:none!important}body{margin:0;overflow:hidden}")
    await pg.wait_for_timeout(500)
    await pg.evaluate("window.__hold=1;document.getElementById('st').style.transform='scale(1)'")
    gl=await pg.evaluate("!!document.getElementById('cut').getContext('webgl')")
    print('webgl',gl,flush=True)
    for f in range(F0,F1):
        await pg.evaluate("f=>new Promise(r=>{const v=document.getElementById('vid');v.addEventListener('seeked',()=>r(),{once:true});v.currentTime=(f+0.5)/30})",f)
        await pg.evaluate("f=>{window.__draw();window.__frame(f)}",f)
        await pg.screenshot(path='edit/frames/f_%05d.jpg'%f,type='jpeg',quality=95,clip={'x':0,'y':0,'width':1080,'height':1920})
        if f%200==0: print(f,flush=True)
    print('errors',errs[:5]); await b.close()
asyncio.run(main())
