import asyncio,sys
sys.argv=['x'];exec(open('_tools/qc_builder.py').read().split('FR=')[0])
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w,h,n in [(1300,900,'desk'),(390,844,'phone')]:
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
      await pg.goto('http://127.0.0.1:8765/index.html#beat-3');await pg.wait_for_timeout(2500)
      await pg.evaluate('window.__hold=1;const v=document.getElementById("vid");v.currentTime=4.9');await pg.wait_for_timeout(600);await pg.evaluate('window.__draw();window.__frame(147)')
      await pg.screenshot(path='an/ui_%s.png'%n,full_page=(n=='phone'))
    await b.close()
asyncio.run(main())
