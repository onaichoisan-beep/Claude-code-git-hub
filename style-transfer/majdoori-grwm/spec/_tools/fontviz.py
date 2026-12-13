import cv2,numpy as np,base64,os
from playwright.sync_api import sync_playwright
B64=lambda f: base64.b64encode(open('web/fonts/%s.woff2'%f,'rb').read()).decode()
def render(word,f,ls,color='#F9F7AE'):
  return f"<div style=\"font-family:'{f}';font-size:90px;color:{color};letter-spacing:{ls};text-shadow:4px 8px 10px rgba(0,0,0,.5);line-height:1.1\">{word} <span style='font:14px sans-serif;color:#aaa'>{f}</span></div>"
fonts=['Rammetto','Urbanist-900','Lexend-900','RethinkSans-800','Chewy','Grandstander-900','Fredoka-700','PaytoneOne','DMSerifDisplay','Gloock','AbrilFatface','Birthstone','GreatVibes','Ephesis']
css=''.join(f"@font-face{{font-family:'{f}';src:url(data:font/woff2;base64,{B64(f)})}}" for f in fonts)
rows=''.join(render('goodness telling',f,'-0.03em') for f in fonts[:8])+''.join(render('disappears',f,'-0.02em') for f in fonts[8:11])+''.join(render('obsession.',f,'0','#fff') for f in fonts[11:])
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':900,'height':1500})
  pg.set_content(f"<style>{css}body{{background:#3a352a;margin:10px}}</style>{rows}"); pg.wait_for_timeout(400)
  pg.screenshot(path='an/fontviz.png',full_page=True); br.close()
ref=np.vstack([cv2.imread('ref/f/00620.jpg')[150:270,130:600],cv2.imread('ref/f/00100.jpg')[150:290,130:600],cv2.imread('ref/f/00130.jpg')[110:260,130:600],cv2.imread('ref/f/00645.jpg')[200:310,130:600]])
cv2.imwrite('an/fontref.png',ref)
