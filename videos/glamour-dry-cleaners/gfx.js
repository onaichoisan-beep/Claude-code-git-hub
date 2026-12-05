const { chromium } = require('playwright');
const F='/tmp/claude-0/s/582187147400/scratchpad/fonts/fontsource-poppins-5.3.0/files/';
const css=`
@font-face{font-family:P;font-weight:800;src:url(file://${F}poppins-latin-800-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(file://${F}poppins-latin-700-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(file://${F}poppins-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
@font-face{font-family:P;font-weight:800;src:url(file://${F}poppins-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
html,body{margin:0;background:transparent}
.stage{position:relative;width:1080px;height:1920px;font-family:P,'Noto Color Emoji';color:#fff}
.c{position:absolute;left:60px;right:60px;text-align:center}
.big{font-weight:800;font-size:92px;line-height:1.12;text-shadow:0 6px 24px rgba(0,0,0,.85),0 2px 4px rgba(0,0,0,.9)}
.mid{font-weight:800;font-size:66px;line-height:1.2;text-shadow:0 5px 18px rgba(0,0,0,.85),0 2px 4px rgba(0,0,0,.9)}
.gold{color:#FFD34D}
.shade{padding:60px 0;background:radial-gradient(ellipse at center,rgba(0,0,0,.55) 0%,rgba(0,0,0,.35) 45%,rgba(0,0,0,0) 72%)}
.pill{display:inline-block;background:#E0201B;color:#fff;font-weight:800;padding:14px 46px 10px;border-radius:999px;box-shadow:0 8px 28px rgba(0,0,0,.45);border:4px solid #FFD34D}
.card{display:inline-block;background:rgba(0,0,0,.62);border:4px solid #FFD34D;border-radius:36px;padding:34px 46px 28px}
`;
const items={
 title:`<div class="c shade big" style="top:500px">गया का <span class="gold">76 साल</span><br>पुराना भरोसा!</div>`,
 name:`<div class="c" style="top:1150px"><span class="pill mid" style="font-size:58px">GLAMOUR DRY CLEANERS</span></div>`,
 saree:`<div class="c" style="top:1150px"><span class="pill mid">साड़ी</span></div>`,
 suit:`<div class="c" style="top:1150px"><span class="pill mid">सूट</span></div>`,
 coatpant:`<div class="c" style="top:1150px"><span class="pill mid">कोट-पैंट</span></div>`,
 lehenga:`<div class="c" style="top:1150px"><span class="pill mid">लहंगा</span></div>`,
 sherwani:`<div class="c" style="top:1150px"><span class="pill mid">शेरवानी</span></div>`,
 daily:`<div class="c" style="top:1150px"><span class="pill mid">रोज़मर्रा के कपड़े</span></div>`,
 pro:`<div class="c shade mid" style="top:540px">Professional<br><span class="gold" style="font-size:80px">Dry Cleaning</span><br>Service</div>`,
 exp:`<div class="c shade big" style="top:560px"><span class="gold" style="font-size:150px">76</span><br>साल का अनुभव</div>`,
 trust:`<div class="c shade mid" style="top:580px">ग्राहकों का<br><span class="gold" style="font-size:84px">अटूट विश्वास</span></div>`,
 brand:`<div class="c shade" style="top:500px"><div class="big" style="font-size:96px">GLAMOUR<br>DRY CLEANERS</div><div class="mid gold" style="margin-top:18px;font-size:60px">गया में 76 साल का भरोसा!</div></div>`,
 contact:`<div class="c" style="top:620px"><div class="card"><div class="mid" style="font-size:58px"><span style="font-family:'Noto Color Emoji'">📞</span> संपर्क करें</div><div class="big gold" style="font-size:88px;margin-top:6px">+91 915 588 4401</div></div></div>`,
 address:`<div class="c" style="top:560px"><div class="card"><div class="mid" style="font-size:56px"><span style="font-family:'Noto Color Emoji'">📍</span> पता</div><div class="mid" style="font-size:52px;margin-top:10px;line-height:1.3">Near Prem Talkies,<br>Beside Petrol Pump,<br><span class="gold">56 Shaheed Road, Gaya</span></div></div></div>`,
 end:`<div class="c shade" style="top:540px"><div class="big" style="font-size:96px">GLAMOUR<br>DRY CLEANERS</div><div class="c" style="position:static;margin-top:30px"><span class="pill mid" style="font-size:54px">Clean Clothes, Happy You!</span></div></div>`,
 logo_placeholder:`<div style="position:absolute;right:36px;top:36px;width:200px;height:200px;border-radius:50%;background:radial-gradient(#2a0d0d,#120404);border:6px solid #FFD34D;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 20px rgba(0,0,0,.5)"><div style="font-weight:800;font-size:34px;color:#FFD34D;letter-spacing:0px">GLAMOUR</div><div style="font-weight:700;font-size:21px;color:#fff;margin-top:-4px">DRY CLEANERS</div><div style="font-weight:700;font-size:20px;color:#FFD34D">• GAYA •</div></div>`,
};
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const [k,v] of Object.entries(items)){
  require('fs').writeFileSync('gfx/_page.html',`<meta charset=utf-8><style>${css}</style><div class="stage">${v}</div>`); await p.goto('file://'+process.cwd()+'/gfx/_page.html'); await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(150);
  if(k==='logo_placeholder') await p.screenshot({path:`gfx/${k}.png`,omitBackground:true,clip:{x:1080-36-200-8,y:28,width:216,height:216}});
  else await p.screenshot({path:`gfx/${k}.png`,omitBackground:true,clip:{x:0,y:0,width:1080,height:1920}});
 }
 // ticker unit
 const unit=`<span style="white-space:nowrap;font-weight:800;font-size:50px;color:#fff;padding:0 34px"><span style="font-family:'Noto Color Emoji'">📞</span> आज ही कॉल करें&nbsp;&nbsp;<span style="color:#FFE45C">+91 915 588 4401</span></span><span style="color:#FFE45C;font-size:40px">★</span>`;
 await p.setViewportSize({width:8000,height:100});
 require('fs').writeFileSync('gfx/_t.html',`<meta charset=utf-8><style>${css} body{margin:0}</style><div id=u style="display:inline-flex;align-items:center;height:100px;font-family:P,'Noto Color Emoji'">${unit}</div>`); await p.goto('file://'+process.cwd()+'/gfx/_t.html');
 await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(150);
 const w=await p.evaluate(()=>document.getElementById('u').getBoundingClientRect().width);
 const reps=Math.ceil(1080/w)+2;
 require('fs').writeFileSync('gfx/_t.html',`<meta charset=utf-8><style>${css} body{margin:0}</style><div id=u style="display:inline-flex;align-items:center;height:100px;font-family:P,'Noto Color Emoji'">${unit.repeat(reps)}</div>`); await p.goto('file://'+process.cwd()+'/gfx/_t.html');
 await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(150);
 const W=Math.ceil(await p.evaluate(()=>document.getElementById('u').getBoundingClientRect().width));
 await p.screenshot({path:'gfx/ticker_text.png',omitBackground:true,clip:{x:0,y:0,width:W,height:100}});
 require('fs').writeFileSync('gfx/ticker_unit.txt',String(w));
 await b.close();
})();
