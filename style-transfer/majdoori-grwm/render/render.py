import sys,os
from playwright.sync_api import sync_playwright
a,b=int(sys.argv[1]),int(sys.argv[2])
D=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
  pg=br.new_page(viewport={'width':1080,'height':1920})
  errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+D+'/render.html'); n=pg.evaluate('window.ready')
  b=min(b,n)
  for f in range(a,b):
    pg.evaluate(f'window.go({f})')
    pg.screenshot(path=f'{D}/out/f_{f+1:05d}.jpg',type='jpeg',quality=93)
  print('done',a,b,'total',n,'errors',errs[:3])
  br.close()
