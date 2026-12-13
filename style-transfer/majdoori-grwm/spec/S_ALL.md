# S01 … S12 — per-section element measurements (720-space unless marked @1080)
Tools: `_tools/textbox.py` (colour mask → line boxes), `_tools/inset.py` (pattern-row test → inset box per frame), `fontmatch.py` (NCC vs Chromium renders).

## Global motion facts (apply to every section)
- Caption entrance: **hard pop** — full size, full opacity on ONE frame (mask pixel count jumps 0 → 100 % in one frame: telling f87→88 0→21072 px, happy f301→302, goodness f612→613, i am f77→78). No slide, no scale, no fade.
- Caption exit: hard (disappears on the frame the next page replaces it, or on the cut).
- Text timing vs voice: appears **+1 f after whisper word-start** (median +1.0 f, mean +0.6 f, n=178 events) ⇒ on the syllable.
- Pages build up word-by-word inside a group (stacked lines add one line per spoken word), then the whole group is swapped.
- Inset ramp is **linear** (constant px/frame, hard start and stop):
  - S01: scale 1.000 → 0.858 over f4–f22 (19 f), top edge 0→87 px @ 4.65 px/f; centred (cx 360, cy 636).
  - S02: 1.000 → 0.770 over f105–f135 (31 f), 5.0 px/f; cy 631.
  - S03: 1.000 → 0.877 over f196–f215 (20 f), 4.1 px/f; cy 636.
  - S06: static 0.877 (y 74–1198).
  - S11: static 0.856 (y 90–1182) f566–611, then **grows** 0.856 → 1.000 over f612–f652 (41 f), 2.4 px/f.
- Inset: sharp corners (radius 0), no border, no shadow. Title / captions are NOT scaled with the inset (title BLINKIT box stays 161,200,566,249 from f1 to f5 while the inset shrinks).
- Text shadow: dark soft drop shadow, centroid offset (dx +3, dy +7) @720 ⇒ (4, 10) @1080, darkening ≈ 60/255, blur ≈ 6 px @720.

## S01 hook (f1–67)
- BG: pinstripe #E4E1DE / #BBC5CF, period 64 px (96 @1080), blue band ≈ 53 %. Pale stars #EDE3A0 at 60 % opacity sprinkled on BG (visible f118–137).
- Title lockup (static from f1): `Secret` Playfair Display 700, #F3C9E9-pink, box 121,141 → 273,184 (h 43 ⇒ 65 @1080); `BLINKIT` heavy geometric (Rubik 800 best NCC .653) #F2E8BF→#F9F7AE, box 161,200 → 566,249 (cap h 49 ⇒ 74 @1080, width 405 ⇒ 608 @1080); `Hack` script (Birthstone-like) white, overlaps BLINKIT's right-bottom by ~40 %, right-aligned to x≈566.
- Word pops low: centre x 360, baseline ≈ y 960 (okay/hack, white Inter 800 cap h ≈ 52 ⇒ 78 @1080); `genuine` script white at y≈690; `blinkit` chip (yellow #F8CB46 rounded rect r≈6, black + green wordmark) right of `genuine`, y≈705.
## S02 (f68–137)
- Stacked group top-left: `i am` white Inter 800 box 82,88→246,159 (x-h ≈ 34 ⇒ 51 @1080); `telling` yellow rounded heavy #F9F7AE box 172,156→525,281 (asc–desc 125 ⇒ 188 @1080); `you guys` white Inter 800 right-aligned x≈667, y 298–358. Indent stair: +90 px per line.
- `before` white Inter 700 small centred y≈50; `it` Didone cream with ✦ on the dot; `disappears` Didone #F9F7AE with a 4-point ✦ sparkle replacing the i-dot, box 152,94→570,199 (h 105 ⇒ 158 @1080), centred x 360.
## S03 (f138–217)
- `So i` / `ordered` (yellow Inter) / `this` stacked top-left at x≈20–120, y 20–75.
- `bread` white Inter 800 + product photo sticker (≈ 60×80, slight white border) right of the word.
- `blinkit` chip centred top y≈40 (yellow #F8CB46, text black+green).
- Inset notebook BG: cream #F9F1E3, hand-drawn wavy blue lines #A7AECE, period 74 px (111 @1080), stroke ≈ 2 px.
- Red stitched star sticker (#B3242E, white dashed stitch inset 6 px, ≈ 90 px) overlapping the left of `Baker's loaf` (yellow rounded heavy), product thumb under the title right.
## S04 (f218–286)
- `surprisingly` yellow Inter 800 condensed tracking −0.05 em mid-left y≈690; `received` Didone white right of it, one line lower.
- `Free` white Inter 800 top-left + hand-drawn dashed curved arrow (white, 2 px, dash 4/4) → product can sticker top-right.
## S05 (f287–356)
- `with it`, `i am` in Didone white (lower-case, centred top y≈80).
- `happy` white Inter 800 box 221,138→509,248 (asc–desc 110 ⇒ 165 @1080).
- `because` / `who` / `doesn't` / `like` small Inter 800 white stacked right x≈480–650, 4 lines, each added on its word (lines ≈ 22–30 px cap).
- `free stuff` yellow Inter 800 centred top.
## S06 (f357–393)
- Inset static 0.877 + app screenshot card (white, radius 10, ≈ 230×140 @720) bottom-centre y≈ 700–840 (over the torso, under the face).
## S07 (f394–429)
- Staircase left: `And` small / `this bread` big / `actually` right / `got` right; hand-drawn arrow from the text down to the product.
## S08 (f430–478)
- `53` huge thin Didone cream #F9F7AE at x 15–120, y 20–90 (cap h ≈ 60 ⇒ 90 @1080) + `grams` / `of` / `protein` stacked white Inter 800 right of it.
## S09 (f479–543)
- `some` script white + `regular` yellow Inter 800 + `loaf,` white Inter 800, right staircase x 470–700, y 300–400.
## S10 (f544–565)
- `genuinely` Didone white; `good` / `stuff.` stacked right, big `stuff.`.
## S11 (f566–656)
- Notebook BG inset 0.856. `goodness` white rounded heavy box 147,163→572,256; `baked with` yellow rounded heavy box 88,162→533,224 (x-h ≈ 34 ⇒ 51 @1080); `obsession.` script white box 248,208→660,300, overlapping the line above by ~15 px.
## S12 (f657–780)
- Single words centred top y≈40 (white Inter 700); ★ + `Baker's loaf`; `blinkit` chip; `before` / `this` ⤳ can; `offer` white rounded heavy; `disappears.` Didone yellow + two ✦ sparkles (i-dot and after the period).

```json
{"fps":30,"canvas_src":[720,1280],"scale_to_1080":1.5,
 "inset":{"S01":{"from":1.0,"to":0.858,"f0":4,"f1":22,"ease":"linear"},"S02":{"from":1.0,"to":0.77,"f0":105,"f1":135,"ease":"linear"},"S03":{"from":1.0,"to":0.877,"f0":196,"f1":215,"ease":"linear"},"S06":{"static":0.877},"S11":{"static":0.856,"grow_to":1.0,"f0":612,"f1":652,"ease":"linear"}},
 "text_entry":"hard","text_exit":"hard","text_vs_word_frames":1.0,
 "shadow_1080":{"dx":4,"dy":10,"blur":9,"alpha":0.5},
 "boxes_720":{"Secret":[121,141,273,184],"BLINKIT":[161,200,566,249],"i am":[82,88,246,159],"telling":[172,156,525,281],"happy":[221,138,509,248],"disappears":[152,94,570,199],"goodness":[147,163,572,256],"baked with":[88,162,533,224],"obsession.":[248,208,660,300]}}
```
