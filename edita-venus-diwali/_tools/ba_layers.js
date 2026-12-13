// Before/after reels, three original designs built from this edit's own look.
// Renders per design: bg.png (behind the videos), fg.png (over them), masks/handle, and geometry in layouts.json.
// ba_build.py composites them with ffmpeg.
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = process.argv[2] || '/home/user/proj/ba2';
const F = '/home/user/proj/ba/fonts';
const H = w => Math.round(w * 16 / 9);
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// the edit's palette
const C = { cream: '#FEF9F8', lemon: '#FAF8AD', lilac: '#F6D3ED', pill: '#EFCD49', ink: '#1E1B1A', paper: '#F8F0E0', line: '#A9B2CF' };
const sparkle = (s, col) => `<svg width=${s} height=${s} viewBox="-10 -10 20 20" style="display:inline-block;vertical-align:middle">
  <path d="M0,-10 C1,-2 2,-1 10,0 C2,1 1,2 0,10 C-1,2 -2,1 -10,0 C-2,-1 -1,-2 0,-10Z" fill="${col}"/></svg>`;
// a box with the same centre and angle as a rotated video panel, for shadows, tape and captions
const box = (p, inner, extra = '') => `<div style="position:absolute;left:${p.cx - p.fw / 2}px;top:${p.cy - p.fh / 2}px;width:${p.fw}px;height:${p.fh}px;transform:rotate(${p.a}deg);${extra}">${inner}</div>`;
const tape = (x, y, w, a, col) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:46px;background:${col};opacity:.82;transform:rotate(${a}deg);box-shadow:0 1px 3px rgba(0,0,0,.12)"></div>`;

function panel(id, cx, cy, w, side, bottom, a) { // a photo panel: video w x H(w) inside a border
  const h = H(w); return { id, cx, cy, w, h, side, bottom, a, fw: w + 2 * side, fh: h + side + bottom };
}

const D = {};

// 1) Diwali night polaroids
{
  const raw = panel('raw', 262, 806, 372, 20, 92, -6), edit = panel('edit', 714, 1046, 532, 24, 112, 3.5);
  let bokeh = '';
  for (let i = 0; i < 34; i++) {
    const r = 14 + rnd() * 70, col = ['255,181,71', '255,138,61', '255,214,130'][i % 3];
    bokeh += `<div style="position:absolute;left:${rnd() * 1080 - r}px;top:${200 + rnd() * 1720 - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;
      background:radial-gradient(rgba(${col},${(.25 + rnd() * .45).toFixed(2)}),rgba(${col},0) 70%);filter:blur(${(2 + rnd() * 6).toFixed(1)}px)"></div>`;
  }
  let garland = '';
  for (const [y0, sag, off] of [[18, 110, 0], [-6, 70, 17]]) {
    for (let x = -20 + off; x < 1110; x += 34) {
      const y = y0 + sag * (1 - ((x - 540) / 570) ** 2), c = (x / 34 | 0) % 2 ? '#F28C1E' : '#FFC227';
      garland += `<circle cx=${x} cy=${y.toFixed(1)} r=19 fill="${c}"/><circle cx=${x} cy=${y.toFixed(1)} r=11 fill="none" stroke="rgba(150,60,0,.35)" stroke-width=3 stroke-dasharray="3 4"/>`;
      if ((x / 34 | 0) % 5 === 0) garland += `<ellipse cx=${x + 17} cy=${(y + 16).toFixed(1)} rx=14 ry=6 fill="#4E8A3A" transform="rotate(35 ${x + 17} ${y + 16})"/>`;
    }
  }
  D.polaroid = {
    kind: 'rot', panels: [raw, edit], frame: '#FBFAF6',
    bg: `<div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,#4A1E3A,#24102A)"></div>${bokeh}
      <svg width=1080 height=1920 style="position:absolute;left:0;top:0">${garland}</svg>
      ${box(raw, '', 'background:#fff;box-shadow:0 18px 40px rgba(0,0,0,.55)')}${box(edit, '', 'background:#fff;box-shadow:0 22px 50px rgba(0,0,0,.6)')}`,
    fg: `<div class=t style="left:0;width:1080px;text-align:center;top:176px;font:700 64px IT;letter-spacing:-.04em;color:${C.cream}">same footage,</div>
      <div class=t style="left:0;width:1080px;text-align:center;top:236px;font:128px LC;letter-spacing:-.06em;color:${C.lemon};text-shadow:0 4px 18px rgba(255,190,90,.45)">different glow${sparkle(54, C.lemon)}</div>
      ${box(raw, `${tape(raw.fw / 2 - 80, -22, 160, -4, C.lilac)}<div class=t style="left:0;width:100%;text-align:center;bottom:6px;font:76px GV;color:#3A2A2A">before</div>`)}
      ${box(edit, `${tape(edit.fw / 2 - 90, -24, 180, 3, C.pill)}<div class=t style="left:0;width:100%;text-align:center;bottom:10px;font:92px GV;color:#3A2A2A">after ${sparkle(40, '#D9A520')}</div>`)}
      <div class=t style="left:44px;top:1330px;padding:14px 26px;background:${C.pill};font:700 44px IT;letter-spacing:-.04em;color:${C.ink};box-shadow:0 6px 18px rgba(0,0,0,.4)">DM for edits →</div>`,
  };
}

// 2) Scrapbook on the edit's notebook paper
{
  const raw = panel('raw', 286, 704, 392, 12, 12, -2.5), edit = panel('edit', 760, 1088, 524, 12, 12, 2);
  let lines = '';
  for (let y = 96; y < 1920; y += 64) {
    let d = `M0,${y}`; const ph = rnd() * 6;
    for (let x = 20; x <= 1080; x += 20) d += ` L${x},${(y + 2.2 * Math.sin(x / 90 + ph)).toFixed(1)}`;
    lines += `<path d="${d}" fill="none" stroke="${C.line}" stroke-width=3/>`;
  }
  D.scrapbook = {
    kind: 'rot', panels: [raw, edit], frame: '#FFFFFF',
    bg: `<div style="position:absolute;inset:0;background:${C.paper}"></div>
      <svg width=1080 height=1920 style="position:absolute;left:0;top:0">${lines}<line x1=46 y1=0 x2=46 y2=1920 stroke="#E7A3A0" stroke-width=3/></svg>
      ${box(raw, '', 'background:#fff;box-shadow:0 8px 22px rgba(60,40,20,.28)')}${box(edit, '', 'background:#fff;box-shadow:0 10px 26px rgba(60,40,20,.3)')}`,
    fg: `<div class=t style="left:0;width:1080px;text-align:center;top:70px;font:100px SG;letter-spacing:-.03em;color:${C.ink}">raw <span style="color:#E0453A">→</span> reel-ready</div>
      <div class=t style="left:96px;top:236px;font:58px SG;letter-spacing:-.03em;color:${C.ink};background:linear-gradient(transparent 55%,${C.lilac} 55%,${C.lilac} 92%,transparent 92%)">before</div>
      <div class=t style="left:504px;top:452px;font:58px SG;letter-spacing:-.03em;color:${C.ink};background:linear-gradient(transparent 55%,${C.lilac} 55%,${C.lilac} 92%,transparent 92%)">after ${sparkle(40, '#D9A520')}</div>
      ${box(raw, `${tape(-40, -10, 150, -38, C.lilac)}${tape(raw.fw - 110, -10, 150, 38, C.lilac)}`)}
      ${box(edit, `${tape(-44, -12, 160, -36, C.pill)}${tape(edit.fw - 116, -12, 160, 36, C.pill)}`)}
      <svg width=1080 height=1920 style="position:absolute;left:0;top:0" fill="none" stroke="#E0453A" stroke-width=7 stroke-linecap="round" stroke-linejoin="round">
        <path d="M250,1110 C230,1260 330,1330 470,1290"/><path d="M438,1258 L478,1290 L432,1318"/>
      </svg>
      <div class=t style="left:64px;top:1410px;font:78px GV;color:#E0453A;transform:rotate(-4deg)">DM for edits</div>`,
  };
  // the same scrapbook over the user's own background images (cover-fit, with a cream glow so text reads on busy patterns)
  for (const name of ['gingham', 'knit', 'journal', 'bows', 'stars']) {
    // straight panels on these (user note): same geometry, angle 0
    const r0 = { ...raw, a: 0 }, e0 = { ...edit, a: 0 }, flat = h => h.replace('transform:rotate(-2.5deg)', 'transform:rotate(0deg)').replace('transform:rotate(2deg)', 'transform:rotate(0deg)');
    D['scrap_' + name] = { ...D.scrapbook, panels: [r0, e0],
      bg: `<img src="file://${OUT}/bgimg/${name}.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover">
        ${box(r0, '', 'background:#fff;box-shadow:0 10px 26px rgba(40,20,10,.38)')}${box(e0, '', 'background:#fff;box-shadow:0 12px 30px rgba(40,20,10,.4)')}`,
      fg: `<div class=ol>${flat(D.scrapbook.fg)}</div>` };
  }
  // the Instagram-post frame image: both panels side by side inside its maroon post area (x 80-997, y 340-1579)
  {
    const r1 = panel('raw', 104 + 215, 970, 418, 6, 6, 0), e1 = panel('edit', 554 + 215, 970, 418, 6, 6, 0);
    D.scrap_post = { ...D.scrapbook, panels: [r1, e1],
      bg: `<img src="file://${OUT}/bgimg/post.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover">
        ${box(r1, '', 'background:#fff;box-shadow:0 8px 22px rgba(0,0,0,.4)')}${box(e1, '', 'background:#fff;box-shadow:0 8px 22px rgba(0,0,0,.4)')}`,
      fg: `<div class=ol>
        <div class=t style="left:0;width:1080px;text-align:center;top:40px;font:100px SG;letter-spacing:-.03em;color:${C.ink}">raw <span style="color:#E0453A">→</span> reel-ready</div>
        <div class=t style="left:${r1.cx - 140}px;width:280px;text-align:center;top:462px;font:58px SG;letter-spacing:-.03em;color:${C.ink}"><span style="background:linear-gradient(transparent 55%,${C.lilac} 55%,${C.lilac} 92%,transparent 92%)">before</span></div>
        <div class=t style="left:${e1.cx - 140}px;width:280px;text-align:center;top:462px;font:58px SG;letter-spacing:-.03em;color:${C.ink}"><span style="background:linear-gradient(transparent 55%,${C.lilac} 55%,${C.lilac} 92%,transparent 92%)">after ${sparkle(40, '#D9A520')}</span></div>
        <div class=t style="left:0;width:1080px;text-align:center;top:1385px;font:84px GV;color:#E0453A">DM for edits</div></div>
        ${box(r1, `${tape(-40, -10, 150, -38, C.lilac)}${tape(r1.fw - 110, -10, 150, 38, C.lilac)}`)}
        ${box(e1, `${tape(-40, -10, 150, -38, C.pill)}${tape(e1.fw - 110, -10, 150, 38, C.pill)}`)}` };
  }
}

// 3) Wipe reveal on the edit's stripes
{
  const P = { x: 150, y: 262, w: 780, h: H(780), r: 40 };
  D.wipe = {
    kind: 'wipe', panel: P, period: 9, amp: 0.38,
    bg: `<div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,#C0CED8 0 48px,#F8F5F3 48px 72px)"></div>
      <div style="position:absolute;left:${P.x - 12}px;top:${P.y - 12}px;width:${P.w + 24}px;height:${P.h + 24}px;border-radius:${P.r + 12}px;background:${C.cream};box-shadow:0 14px 34px rgba(40,50,70,.35)"></div>`,
    fg: `<div class=t style="left:0;width:1080px;text-align:center;top:70px;font:132px LC;letter-spacing:-.07em;color:${C.ink}">before ${sparkle(46, '#D9A520')} after</div>
      <div class=t style="left:${P.x + 26}px;top:${P.y + 26}px;padding:10px 24px;background:${C.cream};font:700 40px IT;letter-spacing:-.03em;color:${C.ink};box-shadow:0 3px 12px rgba(0,0,0,.35)">raw</div>
      <div class=t style="right:${1080 - P.x - P.w + 26}px;top:${P.y + 26}px;padding:10px 24px;background:${C.pill};font:700 40px IT;letter-spacing:-.03em;color:${C.ink};box-shadow:0 3px 12px rgba(0,0,0,.35)">edited ${sparkle(30, '#B8860B')}</div>`,
    handle: `<div style="position:absolute;left:47px;top:0;width:6px;height:${P.h}px;background:#fff;box-shadow:0 0 10px rgba(0,0,0,.35)"></div>
      <div style="position:absolute;left:4px;top:${P.h / 2 - 46}px;width:92px;height:92px;border-radius:50%;background:#fff;box-shadow:0 4px 16px rgba(0,0,0,.4);
        font:700 44px IT;color:${C.ink};display:flex;align-items:center;justify-content:center;letter-spacing:.05em">‹›</div>`,
  };
}

const css = `@font-face{font-family:IT;src:url(file://${F}/intertightwght700.woff2);font-weight:700}
@font-face{font-family:SG;src:url(file://${F}/sigmar.woff2)} @font-face{font-family:LC;src:url(file://${F}/librecaslondisplay.woff2)}
@font-face{font-family:GV;src:url(file://${F}/greatvibes.woff2)}
*{margin:0;padding:0;box-sizing:border-box} body{position:relative;overflow:hidden} .t{position:absolute;white-space:nowrap}\n.ol .t,.ol>svg{filter:drop-shadow(0 0 2.5px #FEF9F8) drop-shadow(0 0 2.5px #FEF9F8) drop-shadow(0 0 3px #FEF9F8)}`;

(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const shot = async (html, file, w, h, transparent) => {
    await p.setViewportSize({ width: w, height: h });
    fs.writeFileSync(OUT + '/_tmp.html', `<!doctype html><style>${css}</style><body style="width:${w}px;height:${h}px;background:${transparent ? 'transparent' : '#000'}">${html}</body>`);
    await p.goto('file://' + OUT + '/_tmp.html'); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: file, omitBackground: !!transparent });
  };
  const meta = {};
  for (const [k, d] of Object.entries(D)) {
    fs.mkdirSync(`${OUT}/${k}`, { recursive: true });
    await shot(d.bg, `${OUT}/${k}/bg.png`, 1080, 1920);
    await shot(d.fg, `${OUT}/${k}/fg.png`, 1080, 1920, true);
    if (d.kind === 'wipe') {
      const P = d.panel;
      await shot(`<div style="width:${P.w}px;height:${P.h}px;background:#fff;border-radius:${P.r}px"></div>`, `${OUT}/${k}/mask.png`, P.w, P.h);
      await shot(d.handle, `${OUT}/${k}/handle.png`, 100, P.h, true);
      meta[k] = { kind: 'wipe', panel: P, period: d.period, amp: d.amp };
    } else meta[k] = { kind: 'rot', frame: d.frame, panels: d.panels };
  }
  fs.writeFileSync(OUT + '/layouts.json', JSON.stringify(meta, null, 1));
  await b.close(); console.log('layers ok', Object.keys(meta).join(', '));
})();
