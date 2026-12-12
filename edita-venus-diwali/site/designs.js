// designs.js: 16 beats on the client's own sentences x 3 designs, built only from reference components.
// Word indices refer to window.WORDS (edit time). A = closest copy of the matching reference section.
(() => {
  const DZ = { sans: 110, big: 140, chunky: 155, serif: 206, script: 190, title: 146 };
  const T = (a, b, s = 'sans', c = 'w', z, sp) => ({ r: [a, b ?? a], s: s === 'big' ? 'sans' : s, c, z: z || DZ[s], sp: !!sp });
  const X = (t, at, s = 'sans', c = 'w', z) => ({ t, r: [at, at], s, c, z: z || DZ[s] });
  const L = (dx, ...k) => ({ dx, k });
  const P = (at, an, lines, o = {}) => ({ at, an, L: lines, ...o });
  const SP = (a, b, c = 'c', z) => T(a, b, 'serif', c, z, true); // serif with sparkles
  const NONE = { m: 'none' };
  const VEN = 'Venus';

  const B = [
    // 1 HOOK 0-9 "Guys mujhe na ek bahut important cheez address karni hai"
    { n: 'Hook', w0: 0, w1: 9, ref: 'S01', D: {
      A: { note: 'S01 1:1: frame shrink 1.0 to 0.847 on stripes, title stack held, low captions, pill',
        frame: { m: 'stripes', at: 0, hold: 0.847, tw: true }, title: { a: 'Diwali', b: 'GET READY', c: 'with me' },
        pages: [P(0, 'low', [L(0, T(0, 0, 'big', 'w', 140))]), P(1, 'low', [L(0, T(1, 4))]),
          P(5, 'low', [L(-120, T(5, 5, 'script'))], { x_: { pill: { t: VEN, at: 5, x: 708, y: 1500, z: 92 } } }),
          P(6, 'low', [L(0, T(6, 6, 'big', 'w', 160))]), P(7, 'low', [L(0, T(7, 9))])] },
      B: { note: 'Shrink hook with top captions and a chunky accent instead of the title',
        frame: { m: 'stripes', at: 0, hold: 0.847, tw: true },
        pages: [P(0, 'top', [L(0, T(0, 0, 'big'))]), P(1, 'top', [L(-80, T(1, 4)), L(60, T(5, 5, 'chunky', 'c', 165))]),
          P(6, 'top', [L(0, SP(6, 6, 'c'))]), P(7, 'top', [L(0, T(7, 9))])] },
      C: { note: 'Full-bleed, title stack only, low captions with a serif sparkle accent', frame: NONE,
        title: { a: 'Diwali', b: 'GET READY', c: 'with me' },
        pages: [P(0, 'low', [L(0, T(0, 0, 'big'))]), P(1, 'low', [L(0, T(1, 4))]), P(5, 'low', [L(0, SP(5, 5, 'w', 190))]),
          P(6, 'low', [L(0, T(6, 9))])] } } },
    // 2 10-17 "ye camera ke saamne aake getting ready scenes"
    { n: 'Camera ke saamne', w0: 10, w1: 17, ref: 'S02', D: {
      A: { note: 'S02: top stack with chunky cream accent, then shrink to 0.755 on stripes for the serif word',
        frame: { m: 'stripes', at: 17, hold: 0.755, tw: true },
        pages: [P(10, 'top', [L(-90, T(10, 11)), L(40, T(12, 13, 'chunky', 'c', 165))]), P(14, 'top', [L(0, T(14, 14))]),
          P(15, 'top', [L(-100, T(15, 15)), L(40, T(16, 16, 'chunky', 'c', 165))]), P(17, 'top', [L(0, SP(17, 17, 'c'))])] },
      B: { note: 'Word-by-word top captions, the serif accent full-bleed (no frame)', frame: NONE,
        pages: [P(10, 'top', [L(0, T(10, 13))]), P(14, 'top', [L(-60, T(14, 15)), L(50, SP(16, 16, 'w', 190))]), P(17, 'top', [L(0, T(17, 17, 'chunky', 'c'))])] },
      C: { note: 'Notebook-paper frame (hard in at 0.87) with chunky white + cream',
        frame: { m: 'paper', at: 15, hold: 0.87, tw: false },
        pages: [P(10, 'top', [L(0, T(10, 14))]), P(15, 'top', [L(-80, T(15, 15, 'chunky', 'w')), L(70, T(16, 16, 'chunky', 'c'))]), P(17, 'top', [L(0, SP(17, 17, 'c'))])] } } },
    // 3 18-26 "ekdum hadbadi mein jaldi jaldi ready hoke baatein karna"
    { n: 'Hadbadi', w0: 18, w1: 26, ref: 'S03', D: {
      A: { note: 'S03: mixed stack (sans / serif sparkle / chunky cream / sans), then paper frame shrink 1.0 to 0.87',
        frame: { m: 'paper', at: 23, hold: 0.87, tw: true },
        pages: [P(18, 'top', [L(-120, T(18, 18)), L(-30, T(19, 19, 'chunky', 'c', 165)), L(60, T(20, 20))]),
          P(21, 'top', [L(0, T(21, 22, 'chunky', 'w', 150))]), P(23, 'top', [L(-60, T(23, 24)), L(60, SP(25, 25, 'w', 190)), L(0, T(26, 26))])] },
      B: { note: 'Side stack beside the face, last word serif', frame: NONE,
        pages: [P(18, 'side', [L(0, T(18, 18)), L(30, T(19, 19, 'chunky', 'c')), L(0, T(20, 20))]), P(21, 'side', [L(0, T(21, 22)), L(40, T(23, 24)), L(0, SP(25, 26, 'w', 150))])] },
      C: { note: 'Big serif cream single words, one per page (hard swaps)', frame: NONE,
        pages: [P(18, 'top', [L(0, T(18, 18))]), P(19, 'top', [L(0, SP(19, 19, 'c'))]), P(21, 'top', [L(0, T(21, 22, 'chunky', 'w'))]), P(23, 'top', [L(0, T(23, 26))])] } } },
    // 4 27-33 "mujhko bilkul maza nahi aata hai ismein" (B&W moment)
    { n: 'Maza nahi aata', w0: 27, w1: 33, ref: 'S04', D: {
      A: { note: 'S04: low caption chunky cream with serif sparkle under it', frame: NONE,
        pages: [P(27, 'low', [L(-60, T(27, 28, 'chunky', 'c', 150)), L(120, SP(29, 29, 'w', 190))]), P(30, 'low', [L(0, T(30, 33))])] },
      B: { note: 'Top: "maza" huge serif cream, then "nahi aata" chunky white', frame: NONE,
        pages: [P(27, 'top', [L(0, T(27, 28))]), P(29, 'top', [L(0, SP(29, 29, 'c', 260))]), P(30, 'top', [L(-40, T(30, 31, 'chunky', 'w')), L(60, T(32, 33))])] },
      C: { note: 'Stripes frame hard in at 0.87, script + chunky', frame: { m: 'stripes', at: 29, hold: 0.87, tw: false },
        pages: [P(27, 'top', [L(0, T(27, 28))]), P(29, 'top', [L(-80, T(29, 29, 'script', 'w')), L(60, T(30, 31, 'chunky', 'c'))]), P(32, 'top', [L(0, T(32, 33))])] } } },
    // 5 34-44 "aur ab toh Diwali mein dus kaam ho rahe hote hain"
    { n: 'Dus kaam', w0: 34, w1: 44, ref: 'S05', D: {
      A: { note: 'S05: serif top words, big sans, side stack, chunky cream', frame: NONE,
        pages: [P(34, 'top', [L(0, SP(34, 36, 'w', 170))]), P(37, 'top', [L(0, T(37, 37, 'big', 'w', 150))]),
          P(38, 'side', [L(0, T(38, 38)), L(30, T(39, 39, 'chunky', 'c', 170)), L(0, T(40, 40)), L(40, SP(41, 44, 'w', 120))])] },
      B: { note: 'Star + chunky cream "Diwali", then "dus kaam" stack', frame: NONE,
        pages: [P(34, 'top', [L(0, T(34, 36))]), P(37, 'top', [L(0, { t: ' ', r: [37, 37], s: 'sans', c: 'w', z: 10 })], { x_: { star: { t: 'Diwali', at: 37, x: 540, y: 200, z: 150 } } }),
          P(38, 'top', [L(-60, T(38, 39)), L(50, T(40, 40, 'chunky', 'c', 170)), L(0, T(41, 44))])] },
      C: { note: 'Paper frame hard in, huge serif "dus" like the reference "53"', frame: { m: 'paper', at: 39, hold: 0.84, tw: false },
        pages: [P(34, 'top', [L(0, T(34, 38))]), P(39, 'top', [L(-160, { ...SP(39, 39, 'c', 300), sp: false }), L(150, T(40, 40, 'big')), L(170, T(41, 44))])] } } },
    // 6 45-52 "matlab outfit decide karo, dus party attend karo"
    { n: 'Outfit, party', w0: 45, w1: 52, ref: 'S06', D: {
      A: { note: 'S06: stripes frame hard in at 0.87 + UI card (to-do list ticks on each spoken item)', frame: { m: 'stripes', at: 45, hold: 0.87, tw: false },
        pages: [P(45, 'top', [L(0, T(45, 45))], { x_: { card: { x: 300, y: 1180, head: 'Diwali to-do', items: [{ t: 'outfit decide', at: 47, ok: 1 }, { t: 'party attend', at: 51, ok: 1 }] } } }),
          P(46, 'top', [L(-60, T(46, 46, 'chunky', 'c')), L(60, T(47, 48))], { x_: { card: { x: 300, y: 1180, head: 'Diwali to-do', items: [{ t: 'outfit decide', at: 47, ok: 1 }, { t: 'party attend', at: 51, ok: 1 }] } } }),
          P(49, 'top', [L(-60, T(49, 50, 'chunky', 'c')), L(60, T(51, 52))], { x_: { card: { x: 300, y: 1180, head: 'Diwali to-do', items: [{ t: 'outfit decide', at: 47, ok: 1 }, { t: 'party attend', at: 51, ok: 1 }] } } })] },
      B: { note: 'Top stacks only, chunky cream nouns', frame: NONE,
        pages: [P(45, 'top', [L(0, T(45, 45))]), P(46, 'top', [L(-40, T(46, 46, 'chunky', 'c', 170)), L(60, T(47, 48))]), P(49, 'top', [L(-40, T(49, 50, 'chunky', 'c', 170)), L(60, T(51, 52))])] },
      C: { note: 'Script + serif pairing on each item, full-bleed', frame: NONE,
        pages: [P(45, 'top', [L(0, T(45, 45))]), P(46, 'top', [L(-60, T(46, 46, 'script')), L(80, T(47, 48, 'big'))]), P(49, 'top', [L(-60, SP(49, 50, 'c', 180)), L(80, T(51, 52, 'big'))])] } } },
    // 7 53-65 "uske baad appointment lo, wait karo aur phir waxing pe pain bhi sehna"
    { n: 'Appointment, waxing', w0: 53, w1: 65, ref: 'S07', D: {
      A: { note: 'S07: ragged stack And / this bread / actually / got pattern', frame: NONE,
        pages: [P(53, 'top', [L(-140, T(53, 54, 'sans', 'w', 90)), L(0, T(55, 56, 'big', 'w', 130))]), P(57, 'top', [L(0, T(57, 58))]),
          P(59, 'top', [L(-140, T(59, 60, 'sans', 'w', 90)), L(0, T(61, 61, 'chunky', 'c', 165)), L(120, T(62, 64)), L(160, SP(65, 65, 'w', 150))])] },
      B: { note: 'UI card continues: appointment, wait, waxing pain get crossed', frame: { m: 'stripes', at: 53, hold: 0.87, tw: false },
        pages: [P(53, 'top', [L(0, T(53, 56))], { x_: { card: { x: 280, y: 1180, head: 'Diwali to-do', items: [{ t: 'appointment', at: 55, ok: 0 }, { t: 'wait', at: 57, ok: 0 }, { t: 'waxing pain', at: 63, ok: 0 }] } } }),
          P(57, 'top', [L(0, T(57, 60))], { x_: { card: { x: 280, y: 1180, head: 'Diwali to-do', items: [{ t: 'appointment', at: 55, ok: 0 }, { t: 'wait', at: 57, ok: 0 }, { t: 'waxing pain', at: 63, ok: 0 }] } } }),
          P(61, 'top', [L(-40, T(61, 61, 'chunky', 'c')), L(60, T(62, 65))], { x_: { card: { x: 280, y: 1180, head: 'Diwali to-do', items: [{ t: 'appointment', at: 55, ok: 0 }, { t: 'wait', at: 57, ok: 0 }, { t: 'waxing pain', at: 63, ok: 0 }] } } })] },
      C: { note: 'Big serif "pain" alone (like the reference big word), rest small', frame: NONE,
        pages: [P(53, 'top', [L(0, T(53, 56))]), P(57, 'top', [L(0, T(57, 60))]), P(61, 'top', [L(0, T(61, 62))]), P(63, 'top', [L(0, SP(63, 63, 'c', 280))]), P(64, 'top', [L(0, T(64, 65))])] } } },
    // 8 66-67 "nahi bhai"
    { n: 'Nahi bhai', w0: 66, w1: 67, ref: 'S08', D: {
      A: { note: 'S08: one huge serif cream word + small sans beside', frame: NONE,
        pages: [P(66, 'top', [L(-80, T(66, 66, 'serif', 'c', 280)), L(140, T(67, 67, 'big'))])] },
      B: { note: 'Stripes frame shrink 1.0 to 0.755 with chunky cream', frame: { m: 'stripes', at: 66, hold: 0.755, tw: true },
        pages: [P(66, 'top', [L(0, T(66, 67, 'chunky', 'c', 170))])] },
      C: { note: 'Script white + big sans', frame: NONE,
        pages: [P(66, 'top', [L(-60, T(66, 66, 'script', 'w', 210)), L(60, T(67, 67, 'big', 'w', 150))])] } } },
    // 9 68-80 "ab main toh shave kar leti hoon aur shaving ko kam mat samajhna"
    { n: 'Shave kar leti hoon', w0: 68, w1: 80, ref: 'S09', D: {
      A: { note: 'S09: sans top, then side stack script + chunky cream + sans', frame: NONE,
        pages: [P(68, 'top', [L(0, T(68, 70))]), P(71, 'side', [L(0, T(71, 71, 'script')), L(40, T(72, 74, 'chunky', 'c', 120))]),
          P(75, 'top', [L(0, SP(75, 76, 'w', 170))]), P(77, 'side', [L(0, T(77, 79)), L(40, T(80, 80, 'big'))])] },
      B: { note: 'Top stacks, "shave" chunky cream big', frame: NONE,
        pages: [P(68, 'top', [L(-60, T(68, 70)), L(40, T(71, 71, 'chunky', 'c', 175))]), P(72, 'top', [L(0, T(72, 74))]), P(75, 'top', [L(-60, T(75, 75)), L(40, SP(76, 76, 'c'))]), P(77, 'top', [L(0, T(77, 80))])] },
      C: { note: 'Paper frame shrink with "kam mat samajhna" chunky white', frame: { m: 'paper', at: 77, hold: 0.87, tw: true },
        pages: [P(68, 'top', [L(0, T(68, 74))]), P(75, 'top', [L(0, T(75, 76, 'chunky', 'c'))]), P(77, 'top', [L(-60, T(77, 78)), L(40, T(79, 80, 'chunky', 'w', 150))])] } } },
    // 10 81-93 "specially is Venus ke purple razor ko toh underestimate bilkul bhi mat karna"
    { n: 'Venus razor', w0: 81, w1: 93, ref: 'S10/S11', D: {
      A: { note: 'Brand beat: star + chunky cream brand, pill, then paper frame + script (S10)', frame: { m: 'paper', at: 88, hold: 0.84, tw: false },
        pages: [P(81, 'top', [L(0, T(81, 82))]), P(83, 'top', [L(0, { t: ' ', r: [83, 83], s: 'sans', c: 'w', z: 10 })], { x_: { star: { t: VEN, at: 83, x: 540, y: 190, z: 160 } } }),
          P(84, 'top', [L(-50, T(84, 85)), L(50, T(86, 86, 'chunky', 'c', 170))]), P(88, 'top', [L(-30, T(88, 89, 'chunky', 'w', 140)), L(80, T(89 + 1 - 1, 89, 'script', 'w', 0) && T(90, 93, 'big', 'w', 100))])] },
      B: { note: 'Yellow pill brand top, product sticker, serif sparkle "underestimate"', frame: NONE,
        pages: [P(81, 'top', [L(0, T(81, 82))]), P(83, 'top', [L(0, { t: ' ', r: [83, 83], s: 'sans', c: 'w', z: 10 })], { x_: { pill: { t: VEN, at: 83, x: 540, y: 222, z: 112 } } }),
          P(84, 'top', [L(-80, T(84, 85)), L(0, T(86, 86, 'chunky', 'c', 165))], { x_: { stk: { at: 86, x: 760, y: 150, h: 300 } } }), P(87, 'top', [L(0, T(87, 88))]),
          P(89, 'top', [L(0, SP(89, 89, 'w', 150))]), P(90, 'top', [L(0, T(90, 93))])] },
      C: { note: 'Script "specially", chunky white "purple razor", stripes shrink on the warning', frame: { m: 'stripes', at: 89, hold: 0.847, tw: true },
        pages: [P(81, 'top', [L(0, T(81, 81, 'script'))]), P(82, 'top', [L(-60, T(82, 85)), L(40, T(86, 86, 'chunky', 'c', 170))]), P(87, 'top', [L(0, T(87, 88))]),
          P(89, 'top', [L(0, SP(89, 89, 'c', 160))]), P(90, 'top', [L(0, T(90, 93))])] } } },
    // 11 94-102 "ye strip dekh rahe ho, avocado oil hai ismein"
    { n: 'Avocado oil strip', w0: 94, w1: 102, ref: 'S07/S08', D: {
      A: { note: 'Close-up: captions drop below the chin automatically; "avocado oil" serif cream + sticker', frame: NONE,
        pages: [P(94, 'top', [L(-40, T(94, 95)), L(60, T(96, 98))]), P(99, 'top', [L(-60, SP(99, 99, 'c', 190)), L(60, T(100, 100, 'chunky', 'c', 150))], { x_: { stk: { at: 99, x: 800, y: 1360, h: 230 } } }), P(101, 'top', [L(0, T(101, 102))])] },
      B: { note: 'Ragged stack + hand arrow toward the razor strip', frame: NONE,
        pages: [P(94, 'low', [L(-100, T(94, 94, 'sans', 'w', 90)), L(0, T(95, 95, 'chunky', 'c', 165)), L(80, T(96, 98))], { x_: { arrow: { at: 95, x1: 760, y1: 1380, x2: 700, y2: 1080, b: 80 } } }),
          P(99, 'low', [L(0, T(99, 100, 'chunky', 'c', 160)), L(60, T(101, 102))])] },
      C: { note: 'Stripes frame hard in, huge serif "avocado" one word', frame: { m: 'stripes', at: 99, hold: 0.87, tw: false },
        pages: [P(94, 'top', [L(0, T(94, 98))]), P(99, 'top', [L(0, SP(99, 99, 'c', 230))]), P(100, 'top', [L(-50, T(100, 100, 'chunky', 'w', 170)), L(60, T(101, 102))])] } } },
    // 12 103-109 "ekdum smoothly glide karta hai skin pe" (B-roll shaving)
    { n: 'Smoothly glide', w0: 103, w1: 109, ref: 'S07', D: {
      A: { note: 'S07 on B-roll: ragged stack + hand arrow down to the razor head', frame: NONE,
        pages: [P(103, 'top', [L(-160, T(103, 103, 'sans', 'w', 90)), L(-20, T(104, 104, 'big', 'w', 140)), L(140, T(105, 105, 'chunky', 'c', 165))], { x_: { arrow: { at: 105, x1: 560, y1: 640, x2: 660, y2: 900, b: 70 } } }),
          P(106, 'top', [L(-60, T(106, 107)), L(60, SP(108, 109, 'w', 170))])] },
      B: { note: 'Big serif cream "smoothly" (like "53"), sans stack beside', frame: NONE,
        pages: [P(103, 'top', [L(0, T(103, 103))]), P(104, 'top', [L(0, SP(104, 104, 'c', 230))]), P(105, 'top', [L(-60, T(105, 105, 'chunky', 'w', 165)), L(60, T(106, 109))])] },
      C: { note: 'Paper frame shrink 1.0 to 0.87, script + chunky', frame: { m: 'paper', at: 103, hold: 0.87, tw: true },
        pages: [P(103, 'top', [L(0, T(103, 103))]), P(104, 'top', [L(-60, T(104, 104, 'script')), L(60, T(105, 105, 'chunky', 'c', 165))]), P(106, 'top', [L(0, T(106, 109))])] } } },
    // 13 110-120 "aur skin waxing jaise ekdum smooth aur soft ban jaati hai"
    { n: 'Smooth aur soft', w0: 110, w1: 120, ref: 'S10', D: {
      A: { note: 'S10 copy: paper frame hard in, chunky white + chunky cream + script overlap', frame: { m: 'paper', at: 110, hold: 0.84, tw: false },
        pages: [P(110, 'top', [L(0, T(110, 113))]), P(114, 'top', [L(0, T(114, 114))]), P(115, 'top', [L(0, T(115, 115, 'chunky', 'w', 165))]),
          P(116, 'top', [L(-80, T(116, 117, 'chunky', 'c', 150)), L(90, T(118, 120, 'script', 'w', 170), )])] },
      B: { note: 'Serif sparkle "smooth" + "soft" full-bleed', frame: NONE,
        pages: [P(110, 'top', [L(-40, T(110, 111)), L(60, T(112, 113, 'chunky', 'c'))]), P(114, 'top', [L(0, SP(114, 115, 'c', 200))]), P(116, 'top', [L(-40, T(116, 117, 'serif', 'w', 190, true)), L(60, T(118, 120))])] },
      C: { note: 'Stripes frame shrink to 0.755 on "soft"', frame: { m: 'stripes', at: 117, hold: 0.755, tw: true },
        pages: [P(110, 'top', [L(0, T(110, 113))]), P(114, 'top', [L(-60, T(114, 114)), L(60, T(115, 115, 'chunky', 'c', 170))]), P(116, 'top', [L(-60, T(116, 116)), L(60, SP(117, 117, 'c')), L(0, T(118, 120))])] } } },
    // 14 121-128 "toh is Diwali don't rush through getting ready"
    { n: "Don't rush", w0: 121, w1: 128, ref: 'S01/S02', D: {
      A: { note: 'Title-stack callback (hook style) for the key message', frame: { m: 'stripes', at: 124, hold: 0.847, tw: true },
        pages: [P(121, 'top', [L(-60, T(121, 122)), L(60, T(123, 123, 'chunky', 'c', 170))]),
          P(124, 'top', [L(-40, T(124, 124, 'script', 'w', 200)), L(60, T(125, 125, 'title', 'c', 170))]), P(126, 'top', [L(0, T(126, 128))])] },
      B: { note: 'Star + "Diwali", chunky cream "don\'t rush"', frame: NONE,
        pages: [P(121, 'top', [L(0, T(121, 122))]), P(123, 'top', [L(0, { t: ' ', r: [123, 123], s: 'sans', c: 'w', z: 10 })], { x_: { star: { t: 'Diwali', at: 123, x: 540, y: 190, z: 155 } } }),
          P(124, 'top', [L(0, T(124, 125, 'chunky', 'c', 170))]), P(126, 'top', [L(0, T(126, 128))])] },
      C: { note: 'Serif sparkle "rush", paper frame hard in', frame: { m: 'paper', at: 124, hold: 0.87, tw: false },
        pages: [P(121, 'top', [L(0, T(121, 123))]), P(124, 'top', [L(-60, T(124, 124)), L(60, SP(125, 125, 'c', 240))]), P(126, 'top', [L(0, T(126, 128))])] } } },
    // 15 129-138 "apna time lo, apne tareeke se taiyaar ho aur sabse zaroori"
    { n: 'Apna time lo', w0: 129, w1: 138, ref: 'S09', D: {
      A: { note: 'Side stacks: script + chunky cream, then serif sparkle', frame: NONE,
        pages: [P(129, 'top', [L(-60, T(129, 129)), L(40, T(130, 130, 'chunky', 'c', 175)), L(100, T(131, 131))]), P(132, 'top', [L(-60, T(132, 133, 'script')), L(60, T(134, 135))]),
          P(136, 'top', [L(-40, T(136, 137)), L(60, SP(138, 138, 'w', 190))])] },
      B: { note: 'Huge serif cream "time", sans around', frame: NONE,
        pages: [P(129, 'top', [L(0, T(129, 129))]), P(130, 'top', [L(0, SP(130, 130, 'c', 280))]), P(131, 'top', [L(0, T(131, 135))]), P(136, 'top', [L(-60, T(136, 137)), L(60, T(138, 138, 'chunky', 'c'))])] },
      C: { note: 'Stripes frame shrink on "sabse zaroori"', frame: { m: 'stripes', at: 137, hold: 0.847, tw: true },
        pages: [P(129, 'top', [L(-40, T(129, 130, 'chunky', 'w', 160)), L(60, T(131, 131))]), P(132, 'top', [L(0, T(132, 135))]), P(136, 'top', [L(0, T(136, 136))]), P(137, 'top', [L(-60, T(137, 137, 'script')), L(60, T(138, 138, 'chunky', 'c', 170))])] } } },
    // 16 139-148 "is poore process ko enjoy karo sirf apne liye bye"
    { n: 'Enjoy karo (close)', w0: 139, w1: 148, ref: 'S11', D: {
      A: { note: 'S11 CTA close: chunky cream, star + brand, closing serif sparkle word', frame: NONE,
        pages: [P(139, 'top', [L(-40, T(139, 141)), L(60, T(142, 142))]), P(143, 'top', [L(0, T(143, 144, 'chunky', 'c', 175))]),
          P(145, 'top', [L(-60, T(145, 145)), L(60, T(146, 147, 'big'))], { x_: { star: { t: VEN, at: 145, x: 540, y: 1360, z: 120 } } }), P(148, 'top', [L(0, SP(148, 148, 'c', 230))])] },
      B: { note: 'Sticker + arrow CTA ("before this / offer" pattern), closing serif', frame: NONE,
        pages: [P(139, 'top', [L(0, T(139, 142))]), P(143, 'top', [L(-60, T(143, 143, 'chunky', 'c', 175)), L(60, T(144, 144))], { x_: { stk: { at: 143, x: 780, y: 140, h: 260 }, arrow: { at: 143, x1: 600, y1: 260, x2: 760, y2: 250, b: 30 } } }),
          P(145, 'top', [L(-60, T(145, 145)), L(60, T(146, 147, 'chunky', 'w', 150))]), P(148, 'top', [L(0, SP(148, 148, 'c', 230))])] },
      C: { note: 'Paper frame shrink close with script sign-off', frame: { m: 'paper', at: 145, hold: 0.84, tw: true },
        pages: [P(139, 'top', [L(0, T(139, 142))]), P(143, 'top', [L(0, SP(143, 143, 'c', 220))]), P(144, 'top', [L(0, T(144, 144, 'big'))]),
          P(145, 'top', [L(-60, T(145, 145)), L(60, T(146, 147, 'chunky', 'c', 160))]), P(148, 'top', [L(0, T(148, 148, 'script', 'w', 230))])] } } },
  ];
  // fix beat 10 A last page (keep tokens simple)
  B[9].D.A.pages.splice(3, 1, P(88, 'top', [L(-60, T(88, 88)), L(40, SP(89, 89, 'w', 150))]), P(90, 'top', [L(-60, T(90, 91, 'script', 'w', 170)), L(60, T(92, 93, 'chunky', 'c', 150))]));
  // beat times: start 0.04 s before first word, end at next beat's start
  const W = window.WORDS;
  B.forEach((b, i) => { b.t0 = Math.max(0, W[b.w0].s - 0.04); });
  B.forEach((b, i) => { b.t1 = i < B.length - 1 ? B[i + 1].t0 : window.EDIT_DUR; });
  window.BEATS = B;
})();
