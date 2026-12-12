import asyncio,os
from playwright.async_api import async_playwright
M=[('are your',285,'small caption f330'),('the roadmap',None,''),('milestones',651,'two-tier accent f345'),('specific',986,'big stack f900'),('change',956,'big stack f2085'),('LOCK IT',831,'caps accent f150'),('Need',670,'big stack f135'),('you',470,'big stack red f135'),('visionboard',728,'corkboard label f465'),('ridiculosly',458,'tilted word f465 (rotated, approx)'),('Step 1:',183,'step label f570')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=await b.new_page()
    await pg.set_content("<style>@font-face{font-family:I;src:url(file://%s/web/fonts/Inter-600-normal.woff2);font-weight:100 900}span{font-family:I;font-weight:600;font-size:100px;letter-spacing:-0.08em;white-space:nowrap}</style><span id=s></span>"%os.getcwd())
    for t,w,n in M:
      if not w: continue
      ww=await pg.evaluate("t=>{const s=document.getElementById('s');s.textContent=t;return s.getBoundingClientRect().width}",t)
      ww-= -0.08*100  # trailing tracking
      print('%-12s ref w %4d -> font %.0f px  (%s)'%(t,w,100*w/ww,n))
    await b.close()
asyncio.run(main())
