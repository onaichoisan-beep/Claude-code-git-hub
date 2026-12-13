import sys,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); page=sys.argv[1]; frames=[int(x) for x in sys.argv[2].split(',')]
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
  pg=br.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+D+'/'+page); pg.evaluate('window.ready')
  for f in frames:
    pg.evaluate(f'window.go({f})'); pg.wait_for_timeout(150); pg.screenshot(path=f'{D}/../an/{page[:-5]}_{f}.jpg',type='jpeg',quality=93)
  br.close()
