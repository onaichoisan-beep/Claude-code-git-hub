// beats.js — 13 beats of the client's 38.6 s A-roll, 3 designs each.
// Design A = the matching reference section copied 1:1 (opening keeps the reference order S01 → S02 → S03 → S06),
// B and C = other combinations of the SAME reference components. Words are referenced by index (see data.js).
{
const TL = { x: 123, y: 132, al: 'l' };      // ref top-left stack origin (82,88 @720)
const TC = { x: 540, y: 132, al: 'c' };      // ref top-centre single word
const TR = { x: 900, y: 150, al: 'r' };      // ref right stack, pulled in to the IG edge
const LOW = { x: 540, y: 1300, al: 'c' };    // ref hook words over the torso (y≈930 @720)

const BEATS = [
 { id: 'hook', name: 'Hook', w: [0, 16], ref: 'S01', designs: [
  { name: 'A · Inset hook + title lockup', ref: 'S01 1:1', desc: 'Pinstripe inset shrinks 1.00→0.858 in 19 f. Title: serif “honest” + heavy “GRWM” + script “for majdoori”. Words pop low, one page per beat of speech.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.858, dur: 19, bg: 'pin', at: 0 });
      c.G([c.L(0, 0, 't1', 92, { text: 'honest', x: 182, y: 205, al: 'l' }), c.L(0, 0, 't2', 112, { text: 'GRWM', x: 240, y: 292, al: 'l' }), c.L(0, 0, 's', 112, { text: 'for majdoori', x: 849, y: 360, al: 'r' })], { fromStart: 1, until: 16, noFace: 1 });
      c.G([c.L(0, 1, 'w', 113)], LOW); c.G([c.L(2, 3, 'w', 113)], LOW); c.G([c.L(4, 5, 'w', 113)], LOW);
      c.G([c.L(6, 7, 'a', 140)], LOW); c.G([c.L(8, 9, 'w', 113)], LOW); c.G([c.L(10, 10, 's', 150)], LOW);
      c.G([c.L(11, 13, 'w', 113)], LOW); c.G([c.L(14, 16, 'w', 113)], LOW);
    } },
  { name: 'B · Inset + big Didone number', ref: 'S01 inset + S08 number', desc: 'Same pinstripe inset hook. Instead of the title, “5 din” is set as the huge thin Didone number with the unit words stacked beside it.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.858, dur: 19, bg: 'pin', at: 0 });
      c.G([c.L(0, 1, 'w', 96, { x: 123, y: 205, al: 'l' }), c.L(2, 3, 'a', 150, { x: 200, al: 'l' }), c.L(4, 5, 'w', 96, { x: 520, al: 'l' })], {});
      c.G([c.L(6, 6, 'd', 300, { text: '5', x: 150, y: 190, al: 'l', spark: false }), c.L(7, 7, 'w', 96, { x: 330, y: 230, al: 'l' }), c.L(8, 9, 'w', 70, { x: 330, al: 'l' })], {});
      c.G([c.L(10, 10, 's', 170, { x: 540, y: 220 }), c.L(11, 13, 'w', 96)], TC);
      c.G([c.L(14, 16, 'a', 150)], TC);
    } },
  { name: 'C · Notebook inset + star title', ref: 'S01 + S03 star', desc: 'Notebook-paper inset (cream + blue pen lines). Red stitched star on “GRWM”, words build as a top-left staircase.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.877, dur: 20, bg: 'note', at: 0 });
      c.G([c.L(0, 0, 't2', 120, { text: 'GRWM', x: 240, y: 200, al: 'l', star: 1 }), c.L(0, 0, 's', 110, { text: 'for majdoori', x: 860, y: 300, al: 'r' })], { fromStart: 1, until: 10, noFace: 1 });
      c.G([c.L(0, 3, 'w', 96)], LOW); c.G([c.L(4, 7, 'w', 96)], LOW);
      c.G([c.L(8, 9, 'w', 80, { x: 123, y: 132, al: 'l' }), c.L(10, 10, 'a', 170, { x: 200, al: 'l' }), c.L(11, 13, 'w', 80, { x: 880, al: 'r' }), c.L(14, 16, 'w', 80, { x: 880, al: 'r' })], {});
    } }
 ]},
 { id: 'diwali', name: 'Diwali', w: [17, 24], ref: 'S02', designs: [
  { name: 'A · Staircase → shrink + Didone', ref: 'S02 1:1', desc: 'Full frame: “Diwali pe” / yellow rounded “toh diye ka” / “diwala”. On “nikal” the frame shrinks to 0.77 in 31 f over pinstripes and “nikal gaya.” lands in the sparkle Didone.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.77, dur: 31, bg: 'pin', at: 23 });
      c.G([c.L(17, 18, 'w', 96, TL), c.L(19, 21, 'a', 170, { x: 258, al: 'l' }), c.L(22, 22, 'w', 96, { x: 880, al: 'r' })], {});
      c.G([c.L(23, 24, 'd', 165)], { x: 540, y: 150 });
    } },
  { name: 'B · Didone opener + script', ref: 'S02 Didone + S11 script', desc: 'Sparkle Didone “Diwali”, then “diye ka diwala” in rounded heavy with the script “nikal gaya.” overlapping it.',
    build: c => {
      c.G([c.L(17, 17, 'd', 180), c.L(18, 19, 'w', 80, { gap: 0.05 })], TC);
      c.G([c.L(20, 22, 'a', 150), c.L(23, 24, 's', 140, { x: 760, al: 'r', gap: -0.35 })], { x: 540, y: 150, al: 'c' });
    } },
  { name: 'C · Single words + static inset', ref: 'S12 singles + S06 inset', desc: 'Pinstripe inset held at 0.877 for the whole line; one word per page centred on top, “diwala” as the yellow accent.',
    build: c => {
      c.setInset({ mode: 'static', s: 0.877, bg: 'pin' });
      c.G([c.L(17, 18, 'w', 110)], TC); c.G([c.L(19, 21, 'w', 110)], TC); c.G([c.L(22, 22, 'a', 170)], TC); c.G([c.L(23, 24, 'dw', 165)], TC);
    } }
 ]},
 { id: 'insta', name: 'Instagram sympathy', w: [25, 39], ref: 'S03', designs: [
  { name: 'A · Stack + chip → notebook inset + star', ref: 'S03 1:1', desc: '“Tab log” with the yellow brand chip “Instagram”; on “sympathy” the frame shrinks into notebook paper with the red star and the rounded yellow word, then the quote stacks.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.877, dur: 20, bg: 'note', at: 29 });
      c.G([c.L(25, 26, 'w', 96, TL), c.L(28, 28, 'w', 96, { x: 590, al: 'l', gap: 0.2, chip: { text: 'Insta', green: 'gram', sz: 76, x: 123, at: 27 } })], {});
      c.G([c.L(29, 29, 'a', 150, { star: 1, x: 220, y: 175, al: 'l' }), c.L(30, 33, 'w', 70, { x: 860, al: 'r' })], {});
      c.G([c.L(34, 36, 'w', 96, TL), c.L(37, 39, 'y', 130, { x: 200, al: 'l' })], {});
    } },
  { name: 'B · Arrow to the chip', ref: 'S04 arrow + S03 chip', desc: '“Tab log” top-left with a hand-drawn dashed arrow to the yellow “Instagram” chip; “sympathy” in sparkle Didone.',
    build: c => {
      c.G([c.L(25, 26, 'w', 110, { ...TL, arrow: { x: 600, y: 230, bend: -40, at: 27, chip: { text: 'Instagram', sz: 64, dx: 14, dy: -40 } } })], {});
      c.G([c.L(28, 29, 'd', 165), c.L(30, 33, 'w', 70, { gap: 0.05 })], TC);
      c.G([c.L(34, 36, 'w', 96), c.L(37, 39, 'a', 140)], TC);
    } },
  { name: 'C · Right stack', ref: 'S05 right stack', desc: 'Words build down the right edge one line per word; “sympathy” in yellow rounded, the quote in white.',
    build: c => {
      c.G([c.L(25, 26, 'w', 80), c.L(27, 28, 'y', 80), c.L(29, 29, 'a', 130), c.L(30, 33, 'w', 64)], TR);
      c.G([c.L(34, 36, 'w', 90), c.L(37, 39, 'w', 90)], TR);
    } }
 ]},
 { id: 'sad', name: 'Feeling so sad', w: [40, 46], ref: 'S06', designs: [
  { name: 'A · Inset + comment card', ref: 'S06 1:1', desc: 'Pinstripe inset held at 0.877 with a white app card under the face (the reference’s Blinkit cart ↔ the sympathy comment). Words pop on top.',
    build: c => {
      c.setInset({ mode: 'static', s: 0.877, bg: 'pin' });
      c.G([c.L(40, 40, 'w', 120)], { ...TC, card: { at: 40, text: 'Feeling so sad for you, take care', y: 1230 } });
      c.G([c.L(41, 42, 'a', 150)], { ...TC, card: { at: 41, text: 'Feeling so sad for you, take care', y: 1230 } });
      c.G([c.L(43, 44, 'w', 120)], { ...TC, card: { at: 43, text: 'Feeling so sad for you, take care', y: 1230 } });
      c.G([c.L(45, 46, 'w', 120)], { ...TC, card: { at: 45, text: 'Feeling so sad for you, take care', y: 1230 } });
    } },
  { name: 'B · DM bubble + script', ref: 'S06 card + S09 script', desc: 'Same inset, the card is a message request bubble; “so sad” as script over bold “Feeling”.',
    build: c => {
      c.setInset({ mode: 'static', s: 0.877, bg: 'pin' });
      c.G([c.L(40, 40, 'w', 130), c.L(41, 42, 's', 150, { gap: -0.35, x: 640 })], { ...TC, card: { at: 40, kind: 'dm', text: 'Feeling so sad for you, take care', y: 1260 } });
      c.G([c.L(43, 44, 'w', 110), c.L(45, 46, 'a', 140)], { ...TC, card: { at: 43, kind: 'dm', text: 'Feeling so sad for you, take care', y: 1260 } });
    } },
  { name: 'C · Staircase, no card', ref: 'S07 staircase', desc: 'Full frame. “Feeling” / yellow “so sad” / “for you,” / “take care.” step down from the left.',
    build: c => {
      c.G([c.L(40, 40, 'w', 90, TL), c.L(41, 42, 'a', 170, { x: 200, al: 'l' }), c.L(43, 44, 'w', 90, { x: 880, al: 'r' }), c.L(45, 46, 'w', 90, { x: 880, al: 'r' })], {});
    } }
 ]},
 { id: 'check', name: 'Check karo', w: [47, 56], ref: 'S04/S05', designs: [
  { name: 'A · Didone + right stack', ref: 'S05 1:1', desc: '“Check karo,” in white Didone; “koi aaya kya” big; then “mera / kaam / karne ke / liye?” stack down the right, one line per word.',
    build: c => {
      c.G([c.L(47, 48, 'dw', 150, { spark: false })], TC);
      c.G([c.L(49, 51, 'w', 140)], TC);
      c.G([c.L(52, 52, 'w', 64), c.L(53, 53, 'a', 130), c.L(54, 55, 'w', 64), c.L(56, 56, 'w', 64)], TR);
    } },
  { name: 'B · Arrow down to him', ref: 'S07 arrow', desc: '“koi aaya / kya” top-left with the dashed arrow pointing down at the speaker; “mera kaam karne ke liye?” in yellow rounded.',
    build: c => {
      c.G([c.L(47, 48, 'w', 110)], TC);
      c.G([c.L(49, 50, 'w', 110, { ...TL, arrow: { x: 520, y: 560, from: 'b', bend: 90 } }), c.L(51, 51, 'y', 110, { x: 123, al: 'l' })], {});
      c.G([c.L(52, 53, 'a', 150), c.L(54, 56, 'w', 90)], TC);
    } },
  { name: 'C · Big rounded word + script', ref: 'S11 goodness/obsession', desc: 'White rounded heavy “kaam” with the script “karne ke liye?” tucked under it.',
    build: c => {
      c.G([c.L(47, 48, 'w', 100), c.L(49, 51, 'w', 100)], TC);
      c.G([c.L(52, 53, 'aw', 190), c.L(54, 56, 's', 140, { gap: -0.3, x: 760, al: 'r' })], { x: 540, y: 150 });
    } }
 ]},
 { id: 'yaar', name: 'Sympathy mat do', w: [57, 61], ref: 'S09', designs: [
  { name: 'A · Script + yellow staircase', ref: 'S09 1:1', desc: '“Yaar, toh” small, “sympathy” script, “mat do.” big yellow, stepping to the right.',
    build: c => { c.G([c.L(57, 58, 'w', 90, { x: 880, al: 'r' }), c.L(59, 59, 's', 150, { x: 880, al: 'r' }), c.L(60, 61, 'a', 180, { x: 880, al: 'r', gap: -0.2 })], { y: 160 }); } },
  { name: 'B · Didone → rounded white', ref: 'S02 + S11', desc: 'Sparkle Didone “sympathy”, then a hard swap to huge white rounded “mat do.”.',
    build: c => { c.G([c.L(57, 58, 'w', 90), c.L(59, 59, 'd', 170)], TC); c.G([c.L(60, 61, 'aw', 230)], TC); } },
  { name: 'C · Notebook inset + star', ref: 'S03 star + S11 inset', desc: 'Notebook inset held at 0.856; red star on yellow “mat do.”.',
    build: c => { c.setInset({ mode: 'static', s: 0.856, bg: 'note' }); c.G([c.L(57, 59, 'w', 100)], TC); c.G([c.L(60, 61, 'a', 180, { star: 1, x: 300, y: 190, al: 'l' })], {}); } }
 ]},
 { id: 'gyaan', name: 'Gyaan vs paise', w: [62, 71], ref: 'S08', designs: [
  { name: 'A · Huge Didone + stacked units', ref: 'S08 1:1', desc: 'Huge thin Didone “Gyaan” at top-left with “bahut / dete / log,” stacked beside it; then “zaroorat” stack and yellow “paison ki hai.”.',
    build: c => {
      c.G([c.L(62, 62, 'd', 200, { x: 110, y: 150, al: 'l', spark: false }), c.L(63, 63, 'w', 70, { x: 560, y: 170, al: 'l' }), c.L(64, 64, 'w', 70, { x: 560, al: 'l' }), c.L(65, 65, 'w', 70, { x: 560, al: 'l' })], {});
      c.G([c.L(66, 66, 'w', 80, TL), c.L(67, 67, 'dw', 150, { x: 123, al: 'l', spark: false }), c.L(68, 68, 'w', 80, { x: 880, al: 'r' })], {});
      c.G([c.L(69, 71, 'a', 160)], TC);
    } },
  { name: 'B · Right stack + Didone “paison”', ref: 'S10 right stack', desc: '“Gyaan / bahut dete log,” on the right, then sparkle Didone “paison” with “ki hai.” big underneath.',
    build: c => {
      c.G([c.L(62, 62, 'a', 150), c.L(63, 65, 'w', 80)], TR);
      c.G([c.L(66, 68, 'w', 90), c.L(69, 69, 'd', 180), c.L(70, 71, 'w', 120)], TC);
    } },
  { name: 'C · Inset + paise chip', ref: 'S02 inset + S12 chip', desc: 'Pinstripe inset shrinks on “jabki”; “paison ki hai” lands in the yellow brand chip.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.858, dur: 19, bg: 'pin', at: 66 });
      c.G([c.L(62, 63, 'w', 110), c.L(64, 65, 'a', 150)], TC);
      c.G([c.L(66, 68, 'w', 100, { chip: { text: 'paison ki hai', sz: 80, x: 280, y: 290, at: 69 } })], TC);
    } }
 ]},
 { id: 'kachra', name: 'Peeche kachra', w: [72, 87], ref: 'S07', designs: [
  { name: 'A · Staircase + arrow behind', ref: 'S07 1:1', desc: '“I know” / big “peeche” / “kachra hai.” with the dashed arrow pointing back over his shoulder; then “main bhi koi / kachre se / kam nahi hoon.”.',
    build: c => {
      c.G([c.L(72, 73, 'w', 80, TL), c.L(74, 74, 'w', 160, { x: 123, al: 'l', arrow: { x: 860, y: 640, bend: 120, at: 75 } }), c.L(75, 76, 'y', 100, { x: 300, al: 'l' })], {});
      c.G([c.L(77, 79, 'w', 80, TL), c.L(80, 82, 'w', 110, { x: 123, al: 'l' }), c.L(83, 84, 'a', 160, { x: 200, al: 'l' }), c.L(85, 87, 'w', 90, { x: 880, al: 'r' })], {});
    } },
  { name: 'B · Rounded “kachra” + chip', ref: 'S04 arrow + chip', desc: 'Yellow rounded “kachra” with an arrow to a “peeche” chip; the comeback line in white with “kachre se” in Didone.',
    build: c => {
      c.G([c.L(72, 74, 'w', 100), c.L(75, 76, 'a', 180, { arrow: { x: 720, y: 520, bend: 70, chip: { text: 'peeche', sz: 60, dx: 10, dy: 0 } } })], TC);
      c.G([c.L(77, 82, 'w', 80), c.L(83, 84, 'd', 160), c.L(85, 87, 'w', 100)], TC);
    } },
  { name: 'C · Didone + script', ref: 'S02 + S09', desc: 'Sparkle Didone “kachra”, script “hai.”; then a right staircase for the comeback.',
    build: c => {
      c.G([c.L(72, 74, 'w', 100), c.L(75, 75, 'd', 190), c.L(76, 76, 's', 130, { x: 760, al: 'r', gap: -0.35 })], TC);
      c.G([c.L(77, 79, 'w', 64), c.L(80, 82, 'w', 80), c.L(83, 84, 'a', 130), c.L(85, 87, 'w', 80)], TR);
    } }
 ]},
 { id: 'kooda', name: 'Kooda-daan', w: [88, 110], ref: 'S09', designs: [
  { name: 'A · Script/yellow/white staircase', ref: 'S09 1:1', desc: '“Toh mere ko bhi tum” → script “kooda” + yellow “daan mein” + big white “phek do.”; “Nahi,” Didone; repeat stack; “toh kaam karaate hain.”.',
    build: c => {
      c.G([c.L(88, 92, 'w', 70, { x: 880, al: 'r' }), c.L(93, 93, 's', 150, { x: 880, al: 'r' }), c.L(94, 95, 'y', 110, { x: 880, al: 'r', gap: -0.25 }), c.L(96, 97, 'w', 150, { x: 880, al: 'r' })], { y: 150 });
      c.G([c.L(98, 98, 'dw', 160, { spark: false })], TC);
      c.G([c.L(99, 101, 'w', 90, TL), c.L(102, 103, 'a', 150, { x: 200, al: 'l' }), c.L(104, 106, 'w', 80, { x: 880, al: 'r' })], {});
      c.G([c.L(107, 108, 'w', 100), c.L(109, 110, 'y', 120)], TC);
    } },
  { name: 'B · Notebook inset, grows back', ref: 'S11 1:1', desc: 'Notebook inset held at 0.856, grows back to full in 41 f on “Nahi,”. White rounded “kooda daan” + yellow “mein phek do” + script overlay.',
    build: c => {
      c.setInset({ mode: 'static', s: 0.856, bg: 'note', grow: 98 });
      c.G([c.L(88, 92, 'w', 80)], TC);
      c.G([c.L(93, 94, 'aw', 170), c.L(95, 97, 'a', 130, { gap: -0.1 })], TC);
      c.G([c.L(98, 98, 'w', 120)], TC);
      c.G([c.L(99, 101, 'aw', 140), c.L(102, 106, 's', 120, { gap: -0.3 })], TC);
      c.G([c.L(107, 110, 'w', 110)], TC);
    } },
  { name: 'C · Single big words', ref: 'S05 singles', desc: 'Fast one-page-per-phrase rhythm on top: “kooda daan” rounded yellow, “phek do.” white, “Nahi,” Didone.',
    build: c => {
      c.G([c.L(88, 92, 'w', 110)], TC); c.G([c.L(93, 95, 'a', 160)], TC); c.G([c.L(96, 97, 'w', 170)], TC);
      c.G([c.L(98, 98, 'dw', 170, { spark: false })], TC); c.G([c.L(99, 103, 'w', 110)], TC); c.G([c.L(104, 106, 'w', 110)], TC);
      c.G([c.L(107, 108, 'w', 110), c.L(109, 110, 'a', 140)], TC);
    } }
 ]},
 { id: 'bhagwan', name: 'Bhagwan ke ghar', w: [111, 124], ref: 'S11', designs: [
  { name: 'A · Notebook inset + goodness/obsession', ref: 'S11 1:1', desc: 'Notebook inset 0.856, words pop on top; white rounded “Bhagwan”, yellow rounded “ke ghar” with script “jaaunga.” overlapping; frame grows back to full on “Bhagwan”.',
    build: c => {
      c.setInset({ mode: 'static', s: 0.856, bg: 'note', grow: 121 });
      c.G([c.L(111, 113, 'w', 110)], TC); c.G([c.L(114, 115, 'w', 110)], TC); c.G([c.L(116, 119, 'w', 100)], TC); c.G([c.L(120, 120, 'w', 110)], TC);
      c.G([c.L(121, 121, 'aw', 190)], TC);
      c.G([c.L(122, 123, 'a', 150, { x: 123, y: 160, al: 'l' }), c.L(124, 124, 's', 150, { x: 880, al: 'r', gap: -0.3 })], {});
    } },
  { name: 'B · Star + Didone', ref: 'S03 star + S02 Didone', desc: 'Staircase build, then red star with yellow rounded “Bhagwan” and sparkle Didone “ke ghar”.',
    build: c => {
      c.G([c.L(111, 113, 'w', 80, TL), c.L(114, 115, 'w', 80, { x: 123, al: 'l' }), c.L(116, 118, 'a', 120, { x: 200, al: 'l' }), c.L(119, 120, 'w', 80, { x: 880, al: 'r' })], {});
      c.G([c.L(121, 121, 'a', 170, { star: 1, x: 260, y: 170, al: 'l' }), c.L(122, 124, 'd', 150, { x: 540, al: 'c' })], {});
    } },
  { name: 'C · Arrow up', ref: 'S07 arrow', desc: 'Dashed arrow points up out of frame from “seedha”; “Bhagwan ke ghar” stacked big.',
    build: c => {
      c.G([c.L(111, 115, 'w', 90), c.L(116, 119, 'w', 90)], TC);
      c.G([c.L(120, 120, 'y', 120, { x: 200, y: 300, al: 'l', arrow: { x: 330, y: 110, from: 'r', bend: -80 } })], {});
      c.G([c.L(121, 121, 'aw', 180), c.L(122, 124, 's', 140, { gap: -0.3 })], TC);
    } }
 ]},
 { id: 'aansu', name: 'Aansu', w: [125, 130], ref: 'S10', designs: [
  { name: 'A · Didone + right stack', ref: 'S10 1:1', desc: 'Sparkle Didone “aansu”, then “hi nahi / bache.” stacked right with a big last word.',
    build: c => { c.G([c.L(125, 126, 'w', 90), c.L(127, 127, 'd', 180)], TC); c.G([c.L(128, 129, 'w', 90), c.L(130, 130, 'w', 170)], TR); } },
  { name: 'B · Inset shrink + Didone', ref: 'S02 shrink', desc: 'Pinstripe inset shrinks 1.00→0.77 in 31 f under “Mere toh aansu”, landing on Didone “bache.”.',
    build: c => { c.setInset({ mode: 'shrink', s: 0.77, dur: 31, bg: 'pin', at: 125 }); c.G([c.L(125, 127, 'w', 110)], TC); c.G([c.L(128, 129, 'w', 100), c.L(130, 130, 'd', 180)], TC); } },
  { name: 'C · Script + white', ref: 'S09 script', desc: 'Script “aansu” over white “hi nahi bache.”.',
    build: c => { c.G([c.L(125, 126, 'w', 90), c.L(127, 127, 's', 170), c.L(128, 130, 'w', 120, { gap: -0.3 })], TC); } }
 ]},
 { id: 'pankha', name: 'Pankha', w: [131, 145], ref: 'S08', designs: [
  { name: 'A · Stack + yellow “vajan” + Didone', ref: 'S05/S08', desc: '“Main pankhe se / nahi latakta hoon,” stacked; “kyunki itna” + huge yellow rounded “vajan”; “pankha hi / gir jaayega.” in sparkle Didone.',
    build: c => {
      c.G([c.L(131, 133, 'w', 90, TL), c.L(134, 136, 'w', 90, { x: 123, al: 'l' })], {});
      c.G([c.L(137, 138, 'w', 90), c.L(139, 139, 'a', 220), c.L(140, 141, 'w', 90, { x: 880, al: 'r' })], TC);
      c.G([c.L(142, 143, 'w', 100), c.L(144, 145, 'd', 160)], TC);
    } },
  { name: 'B · Inset + arrow to “pankha”', ref: 'S06 inset + S07 arrow', desc: 'Pinstripe inset held; dashed arrow from “pankha” pointing up to the ceiling fan line.',
    build: c => {
      c.setInset({ mode: 'static', s: 0.877, bg: 'pin' });
      c.G([c.L(131, 133, 'w', 100), c.L(134, 136, 'w', 80)], TC);
      c.G([c.L(137, 139, 'a', 150), c.L(140, 141, 'w', 90)], TC);
      c.G([c.L(142, 143, 'w', 120, { x: 150, y: 300, al: 'l', arrow: { x: 520, y: 100, from: 'r', bend: -60 } }), c.L(144, 145, 's', 140, { x: 150, al: 'l', gap: -0.3 })], {});
    } },
  { name: 'C · Right stack builds', ref: 'S05 right stack', desc: 'Everything builds down the right edge, “vajan” in rounded yellow, “gir jaayega.” big white.',
    build: c => {
      c.G([c.L(131, 133, 'w', 70), c.L(134, 135, 'w', 70), c.L(136, 136, 'w', 70)], TR);
      c.G([c.L(137, 138, 'w', 70), c.L(139, 139, 'a', 150), c.L(140, 141, 'w', 70)], TR);
      c.G([c.L(142, 143, 'w', 80), c.L(144, 145, 'w', 140)], TR);
    } }
 ]},
 { id: 'deposit', name: 'Deposit', w: [146, 158], ref: 'S12', designs: [
  { name: 'A · Singles, star, chip, Didone end', ref: 'S12 1:1', desc: 'One word-group per page on top; red star + yellow rounded “room waale”; yellow brand chip “deposit”; ends on sparkle Didone “nahi denge.”.',
    build: c => {
      c.G([c.L(146, 147, 'w', 110)], TC); c.G([c.L(148, 150, 'w', 110)], TC); c.G([c.L(151, 152, 'w', 110)], TC);
      c.G([c.L(153, 154, 'a', 150, { star: 1, x: 250, y: 160, al: 'l' })], {});
      c.G([c.L(155, 155, 'w', 90, { x: 540, y: 140, al: 'c', chip: { text: 'deposit', sz: 92, x: 330, y: 250, at: 156 } })], {});
      c.G([c.L(157, 158, 'd', 180)], TC);
    } },
  { name: 'B · Notebook inset close', ref: 'S03 inset + S11', desc: 'Notebook inset shrinks on “room waale”; sparkle Didone “deposit” then huge white rounded “nahi denge.”.',
    build: c => {
      c.setInset({ mode: 'shrink', s: 0.877, dur: 20, bg: 'note', at: 153 });
      c.G([c.L(146, 150, 'w', 90), c.L(151, 154, 'w', 90)], TC);
      c.G([c.L(155, 156, 'd', 170)], TC);
      c.G([c.L(157, 158, 'aw', 190)], TC);
    } },
  { name: 'C · Arrow to the deposit chip', ref: 'S12 before/this ⤳ can', desc: '“mera” with the dashed arrow to the yellow “deposit” chip, then yellow rounded “nahi denge.”.',
    build: c => {
      c.G([c.L(146, 150, 'w', 90), c.L(151, 154, 'w', 90)], TC);
      c.G([c.L(155, 155, 'w', 120, { ...TL, y: 180, arrow: { x: 560, y: 300, bend: -50, at: 156, chip: { text: 'deposit', sz: 80, dx: 10, dy: -30 } } })], {});
      c.G([c.L(157, 158, 'a', 190)], TC);
    } }
 ]}
];
// beat frame ranges: start 0.04 s before its first word (skill), joined end-to-end
const FPS = 30, END = Math.ceil(EDIT_DUR * FPS);
BEATS.forEach((b, i) => { b.f0 = i === 0 ? 0 : Math.round((WORDS[b.w[0]].s - 0.04) * FPS); });
BEATS.forEach((b, i) => { b.f1 = i + 1 < BEATS.length ? BEATS[i + 1].f0 : END; });
window.BEATS = BEATS;
}
