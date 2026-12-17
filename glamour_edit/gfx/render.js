// Render gfx.html frame by frame (transparent) into a ProRes 4444 overlay with alpha.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [, , out, total = '40.6', only] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'gfx.html'));
  await p.evaluate(() => document.fonts.ready);
  if (only) { // single still for checking
    for (const t of only.split(',')) { await p.evaluate(x => setT(x), +t);
      await p.screenshot({ path: `${out}_${t}.png`, omitBackground: true }); }
    await b.close(); return;
  }
  const n = Math.round(+total * 30);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-',
    '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    await p.evaluate(x => setT(x), i / 30);
    const buf = await p.screenshot({ omitBackground: true });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
})();
