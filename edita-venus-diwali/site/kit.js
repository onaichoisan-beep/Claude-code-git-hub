// kit.js: reference style engine (all numbers measured on the reference, see spec/STYLE.md)
// Stage = 1080x1920. Text hard-pops on the spoken word, no tweens, no exits (measured).
window.KIT = (() => {
  const FPS = 30;
  const C = { w: '#FEF9F8', c: '#FAF8AD', l: '#F6D3ED', d: '#151515' };
  const FONT = { sans: "'IT',sans-serif", chunky: "'SG',sans-serif", serif: "'LC',serif", script: "'GV',cursive", title: "'MS',sans-serif" };
  const LS = { sans: -0.05, chunky: -0.03, serif: -0.08, script: 0, title: -0.02 };
  const DZ = { sans: 110, chunky: 155, serif: 206, script: 190, title: 146 };
  const SHRINK = 0.0074;            // linear scale loss per frame (measured 2.65 px/side/frame at 720)
  const SAFE = { x0: 84, x1: 900, y1: 1520 };

  const W = () => window.WORDS;
  const ts = i => W()[Math.max(0, Math.min(W().length - 1, i))].s;
  const txt = r => W().slice(r[0], r[1] + 1).map(w => w.w).join(' ');
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // frame-shrink scale at time t for a design
  function frameScale(d, beat, t) {
    const f = d.frame;
    if (!f || f.m === 'none') return 1;
    const t0 = ts(f.at), t1 = f.until != null ? ts(f.until) : beat.t1;
    if (t < t0 || t >= t1) return 1;
    if (!f.tw) return f.hold;
    return Math.max(f.hold, 1 - SHRINK * Math.floor((t - t0) * FPS + 1));
  }

  // pages with resolved times
  function pageTimes(d, beat) {
    return d.pages.map((p, i) => {
      const t0 = Math.max(beat.t0, ts(p.at) - 0.001);
      const nx = d.pages[i + 1];
      const t1 = nx ? Math.max(beat.t0, ts(nx.at) - 0.001) : beat.t1;
      return { p, t0, t1 };
    });
  }

  // union of face boxes (in stage coords incl. frame scale) over [t0,t1)
  function faceUnion(d, beat, t0, t1) {
    const R = [];
    for (let f = Math.floor(t0 * FPS); f < Math.ceil(t1 * FPS); f++) {
      const b = window.FACES[f]; if (!b) continue;
      const s = frameScale(d, beat, f / FPS);
      const m = v => 960 + (v - 960) * s, mx = v => 540 + (v - 540) * s;
      R.push([m(b[0]), m(b[1]), mx(b[2]), mx(b[3])]);
    }
    if (!R.length) return null;
    // robust union: ignore the 10% most extreme frames (detector glitches)
    const q = (i, p) => { const a = R.map(r => r[i]).sort((x, y) => x - y); return a[Math.min(a.length - 1, Math.max(0, Math.round(p * (a.length - 1))))]; };
    return [q(0, 0.1), q(1, 0.9), q(2, 0.1), q(3, 0.9)]; // [top, chin, x0, x1]
  }

  const SPARK = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 0C54 38 62 46 100 50C62 54 54 62 50 100C46 62 38 54 0 50C38 46 46 38 50 0Z'/%3E%3C/svg%3E\")";

  function tokenHTML(k, t) {
    const st = k.s, col = C[k.c] || C.w, z = k.z || DZ[st];
    const base = `font-family:${FONT[st]};font-size:${z}px;letter-spacing:${LS[st]}em;color:${col};`;
    let words;
    if (k.t != null) words = [{ w: k.t, s: k.r ? ts(k.r[0]) : -1 }];
    else words = W().slice(k.r[0], k.r[1] + 1);
    const parts = words.map(w => {
      const vis = t >= w.s - 0.001;
      let h = esc(w.w);
      if (st === 'serif' && k.sp) {
        h = h.replace(/i/, '<span class="si">i</span>');
      }
      return `<span style="visibility:${vis ? 'visible' : 'hidden'}">${h}</span>`;
    }).join(' ');
    const trail = st === 'serif' && k.sp ? `<span class="sk" style="visibility:${t >= words[words.length - 1].s ? 'visible' : 'hidden'}"></span>` : '';
    return `<span class="tk ${st}" style="${base}">${parts}${trail}</span>`;
  }

  // extras: pill, star+brand, sticker, arrow, card, title
  function extrasHTML(p, t, prod) {
    let h = '';
    const vis = at => (at == null || t >= ts(at) - 0.001);
    const e = p.x_ || {};
    if (e.pill && e.pill.t && vis(e.pill.at)) {
      const z = e.pill.z || 100;
      h += `<div class="pill" style="left:${e.pill.x}px;top:${e.pill.y}px;font-size:${z}px;transform:translateX(-50%)">${esc(e.pill.t)}</div>`;
    }
    if (e.star && vis(e.star.at)) {
      const z = e.star.z || 150;
      h += `<div class="star" style="left:${e.star.x}px;top:${e.star.y}px;font-size:${z}px;transform:translateX(-50%)"><svg viewBox="0 0 100 100"><path d="M50 4l13 30 32 3-24 21 7 32-28-17-28 17 7-32L5 37l32-3z" fill="#D8343C" stroke="#FEF9F8" stroke-width="5" stroke-linejoin="round"/></svg><span>${esc(e.star.t)}</span></div>`;
    }
    if (e.stk && vis(e.stk.at)) {
      h += prod
        ? `<img class="stk" src="${prod}" style="left:${e.stk.x}px;top:${e.stk.y}px;height:${e.stk.h}px" alt="">`
        : `<div class="stk ph" style="left:${e.stk.x}px;top:${e.stk.y}px;height:${e.stk.h}px;width:${Math.round(e.stk.h * 0.55)}px"><span>product PNG</span></div>`;
    }
    if (e.arrow && vis(e.arrow.at)) {
      const a = e.arrow, mx = (a.x1 + a.x2) / 2 + (a.b || 0), my = (a.y1 + a.y2) / 2 - Math.abs(a.b || 0) * 0.4;
      const ang = Math.atan2(a.y2 - my, a.x2 - mx), L = 34;
      const h1 = [a.x2 - L * Math.cos(ang - 0.5), a.y2 - L * Math.sin(ang - 0.5)], h2 = [a.x2 - L * Math.cos(ang + 0.5), a.y2 - L * Math.sin(ang + 0.5)];
      h += `<svg class="arw" viewBox="0 0 1080 1920"><path d="M${a.x1} ${a.y1}Q${mx} ${my} ${a.x2} ${a.y2}M${h1} L${a.x2} ${a.y2} L${h2}" fill="none" stroke="#FEF9F8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
    }
    if (e.card) {
      const items = e.card.items.filter(it => vis(it.at));
      if (items.length) h += `<div class="card" style="left:${e.card.x}px;top:${e.card.y}px">${e.card.head ? `<b>${esc(e.card.head)}</b>` : ''}${items.map(it => `<div><i class="${it.ok ? 'ok' : 'no'}">${it.ok ? '✓' : '✕'}</i>${esc(it.t)}</div>`).join('')}</div>`;
    }
    return h;
  }

  function titleHTML(T) {
    return `<div class="title" style="top:${T.y || 150}px">
      <div style="font-family:${FONT.serif};color:${C.l};font-size:${T.z1 || 104}px;letter-spacing:-0.03em;margin-left:-260px;line-height:.9">${esc(T.a)}</div>
      <div style="font-family:${FONT.title};color:${C.c};font-size:${T.z2 || 146}px;letter-spacing:-0.02em;line-height:.85">${esc(T.b)}</div>
      <div style="font-family:${FONT.script};color:${C.w};font-size:${T.z3 || 170}px;line-height:.7;margin-left:300px;margin-top:-20px">${esc(T.c)}</div></div>`;
  }

  // layout + safety: returns transform for the text block
  function place(el, p, d, beat, pt, cache) {
    const key = JSON.stringify([p, pt.t0, pt.t1, d.frame]);
    if (cache[key]) { el.style.transform = cache[key]; return; }
    el.style.transform = 'none';
    const w = el.offsetWidth, h = el.offsetHeight;
    let x, y, s = 1;
    const an = p.an || 'top';
    if (an === 'side') { x = p.x ?? 600; y = p.y ?? 560; }
    else { x = (p.x ?? 540) - w / 2; y = p.y ?? (an === 'low' ? 1330 : 170); }
    // IG safe width
    if (w > SAFE.x1 - SAFE.x0) s = (SAFE.x1 - SAFE.x0) / w;
    const ww = w * s, hh = h * s;
    if (an !== 'side') x = (p.x ?? 540) - ww / 2;
    x = Math.max(SAFE.x0, Math.min(SAFE.x1 - ww, x));
    // face safety (union over the page's own frames)
    const fu = faceUnion(d, beat, pt.t0, pt.t1);
    if (fu) {
      const pad = 24, [ft, fc, fx0, fx1] = fu;
      const hits = (X, Y) => X < fx1 + pad && X + ww > fx0 - pad && Y < fc + pad && Y + hh > ft - pad;
      if (hits(x, y)) {
        if (an === 'side') {
          const nx = fx1 + pad;
          if (nx + ww <= SAFE.x1 + 1) x = nx;
          else { const room = SAFE.x1 - nx; if (room > 300) { s *= room / ww; x = nx; } else { x = Math.max(SAFE.x0, Math.min(SAFE.x1 - ww, 540 - ww / 2)); } }
        }
        if (hits(x, y) && an !== 'low') {
          const ny = ft - pad - hh;
          if (ny >= 110) y = ny;
          else {
            const s2 = (ft - pad - 110) / hh; // shrink to fit above the head before dropping below the chin
            if (s2 >= 0.5) { s *= s2; const nw = w * s; x = Math.max(SAFE.x0, Math.min(SAFE.x1 - nw, (p.x ?? 540) - nw / 2)); y = 110; }
            else y = fc + pad;
          }
        }
        if (an === 'low' || (y > 110 && hits(x, y))) y = Math.max(y, fc + pad);
      }
    }
    y = Math.min(y, SAFE.y1 - hh * 1);
    const tf = `translate(${x}px,${y}px) scale(${s})`;
    cache[key] = tf; el.style.transform = tf;
  }

  // render one design at time t into stage element
  function render(stage, d, beat, t, prod, cache) {
    const s = frameScale(d, beat, t);
    const fr = stage.querySelector('.frame');
    fr.style.transform = `scale(${s})`;
    fr.classList.toggle('framed', s < 1);
    const f = d.frame || {};
    const bg = stage.querySelector('.bg');
    bg.className = 'bg ' + (s < 1 ? (f.m || 'stripes') : '');
    // twinkle stars on stripes (measured: appear on the stripes bg, small cream stars)
    const fr_ = Math.floor(t * FPS);
    stage.querySelectorAll('.tw').forEach((e, i) => { e.style.opacity = (s < 1 && f.m === 'stripes' && f.stars !== false) ? (((fr_ >> 2) + i) % 3 ? 0.9 : 0.25) : 0; });
    const ov = stage.querySelector('.ov');
    let h = '';
    if (d.title && t >= ts(d.title.at ?? beat.w0) - 0.001 && t < (d.title.until != null ? ts(d.title.until) : beat.t1)) h += titleHTML(d.title);
    const pts = pageTimes(d, beat);
    const cur = pts.find(pt => t >= pt.t0 && t < pt.t1);
    if (cur) {
      const p = cur.p;
      h += extrasHTML(p, t, prod);
      const al = p.al || (p.an === 'side' ? 'l' : 'c');
      h += `<div class="blk" style="text-align:${al === 'l' ? 'left' : al === 'r' ? 'right' : 'center'}">${p.L.map(l => `<div class="ln" style="margin-left:${l.dx || 0}px;margin-top:${l.mt ?? 0}px">${l.k.map(k => tokenHTML(k, t)).join(' ')}</div>`).join('')}</div>`;
    }
    if (ov._h !== h) { ov.innerHTML = h; ov._h = h; }
    const blk = ov.querySelector('.blk');
    if (blk && cur) place(blk, cur.p, d, beat, cur, cache);
  }

  return { render, txt, ts, DZ, C, FPS };
})();
