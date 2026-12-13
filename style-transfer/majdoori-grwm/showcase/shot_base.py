import sys,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__))
src=open(D+'/sbs_base.html').read()
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
  pg=br.new_page(viewport={'width':1080,'height':1920})
  for bg,out in [('bows.jpg',sys.argv[1]),('stars.jpg',sys.argv[2])]:
    open(D+'/_t.html','w').write(src.replace('url(BG)',f'url({bg})'))
    pg.goto('file://'+D+'/_t.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.locator('#c').screenshot(path=out,type='jpeg',quality=92)
  br.close()
