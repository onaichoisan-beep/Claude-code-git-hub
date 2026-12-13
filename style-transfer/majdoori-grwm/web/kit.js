// kit.js — "Blinkit hack" reel style engine. Every number comes from spec/S_ALL.md + STYLE.md.
// Canvas 1080x1920, 30 fps. Text = HARD pop (no tween), +1 f after the word starts. Inset = linear ramp.
{
const FPS = 30, W = 1080, H = 1920, LEAD = 1;           // measured: text appears +1.0 f after word start
const IG = { x0: 84, x1: 900, y1: 1520 };                // Instagram safe zone
const INSET_CY = 954;                                     // 636 @720 x1.5
const C = {
  white: '#FAF9F8', yellow: '#F9F7AE', pink: '#F3C9E9', chip: '#F8CB46', chipGreen: '#2E9E3C',
  stripeL: '#E4E1DE', stripeB: '#BBC5CF', paper: '#F9F1E3', pen: '#A7AECE', star: '#B3242E'
};
// kinds: w = plain Inter 800 white, y = Inter 800 yellow, a = rounded heavy yellow, aw = rounded heavy white,
//        d = Didone yellow + sparkle, dw = Didone white, s = script white, t1/t2 = title serif/heavy
const KIND = {
  w:  { ff: "'Inter X', Inter, Arial, sans-serif", fw: 800, ls: '-0.04em', col: C.white },
  y:  { ff: "'Inter X', Inter, Arial, sans-serif", fw: 800, ls: '-0.04em', col: C.yellow },
  a:  { ff: "'Paytone X', 'Arial Rounded MT Bold', sans-serif", fw: 400, ls: '-0.03em', col: C.yellow },
  aw: { ff: "'Paytone X', 'Arial Rounded MT Bold', sans-serif", fw: 400, ls: '-0.03em', col: C.white },
  d:  { ff: "'Didone X', Georgia, serif", fw: 400, ls: '-0.01em', col: C.yellow, didone: 1 },
  dw: { ff: "'Didone X', Georgia, serif", fw: 400, ls: '-0.01em', col: C.white, didone: 1 },
  s:  { ff: "'Script X', cursive", fw: 400, ls: '0', col: C.white },
  t1: { ff: "'Playfair X', Georgia, serif", fw: 700, ls: '0', col: C.pink },
  t2: { ff: "'Rubik X', Arial, sans-serif", fw: 800, ls: '-0.01em', col: C.yellow }
};
const SHADOW = '4px 10px 9px rgba(0,0,0,.5)';            // measured dx+4 dy+10 @1080, ~60/255 darkening

const el = (tag, cls, css, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (css) Object.assign(e.style, css); if (html != null) e.innerHTML = html; return e; };
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const sparkle = (sz, col) => `<svg viewBox="-10 -10 20 20" width="${sz}" height="${sz}"><path d="M0-10C1-3 3-1 10 0C3 1 1 3 0 10C-1 3-3 1-10 0C-3-1-1-3 0-10Z" fill="${col}"/></svg>`;
const starSVG = sz => `<svg viewBox="-55 -55 110 110" width="${sz}" height="${sz}"><path d="M0-50L12-16 48-16 19 6 30 41 0 20-30 41-19 6-48-16-12-16Z" fill="${C.star}" stroke="#7d1a20" stroke-width="3" stroke-linejoin="round"/><path d="M0-38L9-12 36-12 14 4 22 31 0 15-22 31-14 4-36-12-9-12Z" fill="none" stroke="#fff" stroke-width="2.2" stroke-dasharray="5 4" stroke-linejoin="round"/></svg>`;

// ---------- frame helpers ----------
const wf = i => Math.round(WORDS[i].s * FPS) + LEAD;          // pop frame for word i
const linear = (f, f0, f1, a, b) => f <= f0 ? a : f >= f1 ? b : a + (b - a) * (f - f0) / (f1 - f0);

// ---------- Beat builder context ----------
class Ctx {
  constructor(stage, beat, opts) {
    this.stage = stage; this.beat = beat; this.o = opts; this.items = []; this.groups = []; this.inset = null;
    this.f0 = beat.f0; this.f1 = beat.f1;
  }
  txt(i0, i1) { const o = this.o.text || {}; let r = []; for (let i = i0; i <= (i1 ?? i0); i++) r.push(o[i] ?? WORDS[i].w); return r.join(' '); }
  // a line: words [i0..i1] of kind k at size sz; pos {x,y,al} or stacked by the group
  L(i0, i1, k, sz, pos = {}) { return Object.assign({ i0, i1: i1 ?? i0, k, sz }, pos); }
  // group = several lines that build up (each line pops on its first word) and swap out together
  G(lines, opt = {}) { this.groups.push({ lines, opt }); return this; }
  // decorations bound to a group's line
  setInset(o) { this.inset = o; return this; }
}

// ---------- layout + DOM for one beat/design ----------
function build(stage, beat, design, opts) {
  const c = new Ctx(stage, beat, opts);
  design.build(c);
  const fx = stage.querySelector('.fx');
  const nodes = [];
  const sc = opts.scale || 1;
  c.groups.forEach((g, gi) => {
    const box = el('div', 'grp', { position: 'absolute', left: 0, top: 0, width: W + 'px', height: H + 'px' });
    fx.appendChild(box);
    let cursorY = g.opt.y ?? 132, lastBottom = null;
    const xDefault = g.opt.x ?? 540, alDefault = g.opt.al ?? 'c';
    g.lines.forEach((ln, li) => {
      const K = KIND[ln.k];
      const sz = Math.round(ln.sz * sc);
      const text = ln.text ?? c.txt(ln.i0, ln.i1);
      const al = ln.al ?? alDefault;
      const x = ln.x ?? xDefault;
      const y = ln.y != null ? ln.y : (li === 0 ? cursorY : lastBottom + (ln.gap ?? -0.12) * sz);
      const d = el('div', 'ln', {
        position: 'absolute', top: y + 'px', whiteSpace: 'nowrap', lineHeight: K.didone ? '0.95' : '1',
        fontFamily: K.ff, fontWeight: K.fw, letterSpacing: K.ls, color: ln.col ?? K.col, fontSize: sz + 'px',
        textShadow: SHADOW
      });
      if (K.didone) {   // condensed bouncy Didone: scaleX .82 + per-letter baseline jitter (ref letters bounce ±4 px)
        d.innerHTML = [...text].map((ch, j) => `<span style="display:inline-block;transform:translateY(${(Math.sin(j * 2.3 + ln.i0) * 0.035 * sz).toFixed(1)}px)">${ch === ' ' ? '&nbsp;' : esc(ch)}</span>`).join('');
        d.style.transform = 'scaleX(.82)';
        d.style.transformOrigin = al === 'l' ? 'left' : al === 'r' ? 'right' : 'center';
        if (ln.spark !== false) {
          d.insertAdjacentHTML('beforeend', `<span style="position:absolute;right:${-0.18 * sz}px;top:${-0.05 * sz}px;filter:drop-shadow(2px 4px 4px rgba(0,0,0,.4))">${sparkle(0.3 * sz, ln.col ?? K.col)}</span><span style="position:absolute;left:${0.02 * sz}px;top:${-0.22 * sz}px">${sparkle(0.2 * sz, ln.col ?? K.col)}</span>`);
        }
      } else d.textContent = text;
      box.appendChild(d);
      // anchor
      const wpx = d.offsetWidth * (K.didone ? 0.82 : 1);
      let maxW = IG.x1 - IG.x0, fit = 1;
      if (wpx > maxW) { fit = maxW / wpx; d.style.fontSize = Math.floor(sz * fit) + 'px'; }
      const ww = d.offsetWidth * (K.didone ? 0.82 : 1);
      let left = al === 'l' ? x : al === 'r' ? x - ww : x - ww / 2;
      left = Math.max(IG.x0, Math.min(IG.x1 - ww, left));
      d.style.left = (K.didone && al !== 'l' ? left - (d.offsetWidth - ww) * (al === 'r' ? 1 : 0.5) : left) + 'px';
      lastBottom = y + d.offsetHeight;
      const pop = ln.at != null ? wf(ln.at) : wf(ln.i0);
      const item = { node: d, f0: pop, g: gi, box: [left, y, left + ww, y + d.offsetHeight] };
      nodes.push(item);
      // decorations
      if (ln.star) {
        const s = el('div', '', { position: 'absolute', left: (left - 0.55 * sz) + 'px', top: (y - 0.25 * sz) + 'px', filter: 'drop-shadow(3px 6px 6px rgba(0,0,0,.35))' }, starSVG(1.15 * sz));
        box.insertBefore(s, d); nodes.push({ node: s, f0: pop, g: gi, box: [left - 0.55 * sz, y - 0.25 * sz, left + 0.6 * sz, y + 0.9 * sz] });
      }
      if (ln.chip) {   // brand chip next to/under the line
        const ch = ln.chip, csz = ch.sz || 64;
        const cx = ch.x ?? (left + ww + 24), cy = ch.y ?? (y + (d.offsetHeight - csz * 1.5) / 2);
        const n = el('div', '', { position: 'absolute', left: cx + 'px', top: cy + 'px', background: C.chip, borderRadius: (csz * 0.18) + 'px', padding: `${csz * 0.22}px ${csz * 0.32}px`, fontFamily: KIND.w.ff, fontWeight: 800, fontSize: csz + 'px', letterSpacing: '-0.04em', lineHeight: 1, color: '#111', boxShadow: '3px 8px 14px rgba(0,0,0,.35)' },
          esc(ch.text) + (ch.green ? `<span style="color:${C.chipGreen}">${esc(ch.green)}</span>` : ''));
        box.appendChild(n);
        nodes.push({ node: n, f0: ch.at != null ? wf(ch.at) : pop, g: gi, box: [cx, cy, cx + n.offsetWidth, cy + n.offsetHeight] });
      }
      if (ln.arrow) {   // hand-drawn dashed arrow from the line to a point
        const a = ln.arrow, sx = a.from === 'l' ? left - 10 : a.from === 'b' ? left + ww * 0.5 : left + ww + 10, sy = a.from === 'b' ? y + d.offsetHeight + 8 : y + d.offsetHeight * 0.55;
        const ex = a.x, ey = a.y, mx = (sx + ex) / 2 + (a.bend ?? 60), my = (sy + ey) / 2 - (a.bend ?? 60) * 0.6;
        const ang = Math.atan2(ey - my, ex - mx), hl = 26;
        const svg = `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0;overflow:visible"><g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" style="filter:drop-shadow(2px 5px 4px rgba(0,0,0,.45))"><path d="M${sx} ${sy}Q${mx} ${my} ${ex} ${ey}" stroke-dasharray="14 11"/><path d="M${ex - hl * Math.cos(ang - 0.5)} ${ey - hl * Math.sin(ang - 0.5)}L${ex} ${ey}L${ex - hl * Math.cos(ang + 0.5)} ${ey - hl * Math.sin(ang + 0.5)}"/></g></svg>`;
        const n = el('div', '', { position: 'absolute', left: 0, top: 0}, svg);
        box.appendChild(n);
        nodes.push({ node: n, f0: a.at != null ? wf(a.at) : pop, g: gi, box: null });
        if (a.chip) {
          const csz = a.chip.sz || 58;
          const m = el('div', '', { position: 'absolute', left: (ex + (a.chip.dx ?? 10)) + 'px', top: (ey + (a.chip.dy ?? 0)) + 'px', background: C.chip, borderRadius: (csz * 0.18) + 'px', padding: `${csz * 0.22}px ${csz * 0.32}px`, fontFamily: KIND.w.ff, fontWeight: 800, fontSize: csz + 'px', letterSpacing: '-0.04em', lineHeight: 1, color: '#111', boxShadow: '3px 8px 14px rgba(0,0,0,.35)' }, esc(a.chip.text));
          box.appendChild(m);
          nodes.push({ node: m, f0: a.at != null ? wf(a.at) : pop, g: gi, box: [ex, ey, ex + m.offsetWidth, ey + m.offsetHeight] });
        }
      }
    });
    if (g.opt.card) {   // UI card (ref S06: white app card bottom-centre, under the face)
      const k = g.opt.card, cw = 620;
      const n = el('div', 'card', { position: 'absolute', left: (540 - cw / 2) + 'px', top: (k.y ?? 1180) + 'px', width: cw + 'px', background: '#fff', borderRadius: '22px', padding: '26px 28px', boxShadow: '0 14px 34px rgba(0,0,0,.35)', fontFamily: KIND.w.ff, color: '#111'},
        k.kind === 'dm'
          ? `<div style="font:700 26px/1.2 Inter,Arial;color:#888;margin-bottom:14px">Message request · now</div><div style="display:flex;gap:16px;align-items:flex-end"><div style="width:58px;height:58px;border-radius:50%;background:linear-gradient(135deg,#f6c3a8,#c9a3e8);flex:none"></div><div style="background:#efefef;border-radius:28px;padding:18px 26px;font:600 38px/1.15 Inter,Arial;letter-spacing:-.02em">${esc(k.text)}</div></div>`
          : `<div style="display:flex;gap:18px;align-items:flex-start"><div style="width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,#f6c3a8,#c9a3e8);flex:none"></div><div style="flex:1"><div style="font:800 28px/1.2 Inter,Arial;letter-spacing:-.02em">${esc(k.user || 'well.wisher_22')} <span style="font-weight:500;color:#8e8e8e">2m</span></div><div style="font:600 38px/1.2 Inter,Arial;letter-spacing:-.02em;margin-top:6px">${esc(k.text)}</div><div style="font:600 24px/1.2 Inter,Arial;color:#8e8e8e;margin-top:12px">Reply · See translation</div></div><svg width="40" height="40" viewBox="0 0 24 24" style="flex:none;margin-top:14px"><path d="M12 21s-7.5-4.6-9.6-9.1C.9 8.6 3 5 6.4 5c2 0 3.6 1.2 5.6 3.4C14 6.2 15.6 5 17.6 5 21 5 23.1 8.6 21.6 11.9 19.5 16.4 12 21 12 21z" fill="none" stroke="#8e8e8e" stroke-width="2"/></svg></div>`);
      box.appendChild(n);
      const f0 = wf(k.at);
      nodes.push({ node: n, f0, g: gi, box: [540 - cw / 2, k.y ?? 1180, 540 + cw / 2, (k.y ?? 1180) + n.offsetHeight] });
    }
    // per-beat nudge
    if (opts.dy) box.style.transform = `translateY(${opts.dy}px)`;
    g.box = box;
  });
  nodes.forEach(n => { n.node.style.display = 'none'; });
  // group lifetimes: from its first pop until the next group's first pop (hard swap), or beat end
  const firstPop = c.groups.map((g, gi) => Math.min(...nodes.filter(n => n.g === gi).map(n => n.f0)));
  c.groups.forEach((g, gi) => {
    g.f0 = Math.max(c.f0, firstPop[gi]);
    g.f1 = g.opt.until != null ? wf(g.opt.until) : gi + 1 < c.groups.length ? firstPop[gi + 1] : c.f1;
    if (gi === 0 && g.opt.fromStart) g.f0 = c.f0;
  });
  nodes.forEach(n => { if (c.groups[n.g].opt.fromStart && n.f0 <= firstPop[n.g]) n.f0 = c.f0; });
  // FACE SAFE: if a group's boxes hit the face in any frame it's on screen, move the group (above head, else under chin)
  c.faceMoves = [];
  if (opts.faceSafe !== false) c.groups.forEach((g, gi) => {
    if (g.opt.noFace) return;
    const bs = nodes.filter(n => n.g === gi && n.box).map(n => n.box);
    if (!bs.length) return;
    const bb = [Math.min(...bs.map(b => b[0])), Math.min(...bs.map(b => b[1])) + (opts.dy || 0), Math.max(...bs.map(b => b[2])), Math.max(...bs.map(b => b[3])) + (opts.dy || 0)];
    let top = 1e9, chin = -1e9, hit = false;
    for (let f = g.f0; f < g.f1; f++) {
      const fc = FACES[Math.min(FACES.length - 1, f)]; if (!fc) continue;
      const s = insetScale(c.inset, f, c);
      const ft = INSET_CY + (fc[0] - INSET_CY) * s, fb = INSET_CY + (fc[1] - INSET_CY) * s, fx0 = 540 + (fc[2] - 540) * s, fx1 = 540 + (fc[3] - 540) * s;
      top = Math.min(top, ft); chin = Math.max(chin, fb);
      if (bb[1] < fb && bb[3] > ft && bb[0] < fx1 && bb[2] > fx0) hit = true;
    }
    if (!hit) return;
    const h = bb[3] - bb[1];
    let ny;
    if (top - 24 - h >= 96) ny = top - 24 - h;              // fits above the head
    else ny = Math.min(chin + 24, IG.y1 - h);              // under the chin (skill rule), clamped to IG zone
    const dy = ny - bb[1] + (opts.dy || 0);
    g.box.style.transform = `translateY(${dy}px)`;
    c.faceMoves.push({ g: gi, dy: Math.round(dy - (opts.dy || 0)) });
  });
  return { c, nodes };
}

function insetScale(ins, f, c) {
  if (!ins) return 1;
  const f0 = ins.at != null ? wf(ins.at) : c.f0;             // ramp start (absolute frame)
  const end = ins.until != null ? wf(ins.until) : c.f1;
  if (f < (ins.from0 ?? f0) || f >= end) return 1;
  if (ins.mode === 'static') {
    if (ins.grow != null) return linear(f, wf(ins.grow), wf(ins.grow) + 41, ins.s, 1);   // S11: grow back 41 f
    return ins.s;
  }
  return linear(f, f0, f0 + (ins.dur ?? 19), 1, ins.s);     // linear shrink, measured 19–31 f
}

// ---------- renderer ----------
class Reel {
  constructor(stage, video) {
    this.stage = stage; this.video = video; this.built = null; this.lastF = -1;
    this.bg = stage.querySelector('.bg'); this.vw = stage.querySelector('.vw'); this.fx = stage.querySelector('.fx');
  }
  load(beats, choice, opts) {
    this.fx.innerHTML = ''; this.beats = beats;
    this.built = beats.map((b, bi) => {
      const ch = choice[b.id] || {};
      const d = b.designs[ch.d ?? 0];
      return build(this.stage, b, d, Object.assign({}, opts, ch));
    });
    this.lastF = -1;
  }
  beatAt(f) { return this.beats.findIndex(b => f >= b.f0 && f < b.f1); }
  render(f) {
    if (f === this.lastF) return; this.lastF = f;
    const bi = Math.max(0, this.beatAt(f));
    const B = this.built[bi];
    // groups/nodes
    this.built.forEach((bb, i) => bb.c.groups.forEach(g => { g.box.style.display = i === bi && f >= g.f0 && f < g.f1 ? '' : 'none'; }));
    B.nodes.forEach(n => { n.node.style.display = f >= n.f0 ? '' : 'none'; });
    // inset
    const ins = B.c.inset, s = insetScale(ins, f, B.c);
    this.vw.style.transform = s === 1 ? '' : `scale(${s})`;
    this.bg.className = 'bg ' + (s < 1 && ins ? ins.bg : '');
    this.stage.dataset.beat = bi;
  }
}
window.KIT = { Reel, wf, FPS, W, H, IG, C };
}
