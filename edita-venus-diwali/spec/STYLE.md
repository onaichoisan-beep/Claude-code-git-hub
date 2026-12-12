# STYLE: reference (chiraggg.11). All numbers measured on 1080x1920 (= 720 source x1.5).

## Palette
| role | hex | measured from |
|---|---|---|
| caption white | #FEF9F8 | median ink, 'so yeah' f666 |
| accent cream (yellow) | #FAF8AD | median ink 'telling' f96, 'disappears' f766, '53' f451, 'BLINKIT' f1 (all #FAF8AD-#FBF8AD) |
| title lilac ('Secret') | #F6D3ED | f1 brightest ink |
| pill fill | #EFCD49 | f50/f186/f711 (brand yellow of the platform pill) |
| star | red, white edge (visual; measured hue noisy) | f201 |
| stripes bg light / dark | #F8F5F3 / #C0CED8 | f30 row profile, period ~72 px (dark ~2/3) |
| notebook paper / line | #F8F0E0 / #A9B2CF | f600 |

## Typography (font = NCC vs reference ink, size from ink height & width, which agree within 3%)
| style | font | NCC | tracking | size px | colour | examples |
|---|---|---|---|---|---|---|
| SANS body | Inter Tight 700 | 0.77-0.82 | -0.05em | 109 (lines) - 140 (single word) | white | so yeah, before, especially |
| CHUNKY accent | Sigmar (closest free; Lexend 900 / Rubik 800 within 0.01; original is probably a paid/CapCut font) | 0.61 avg | -0.03em | 136-165 | cream or white | telling, bread, goodness, Baker's loaf |
| SERIF sparkle | Libre Caslon Display | 0.54 ('53'), 0.21 ('disappears' - sparkles pollute ink) | -0.08em | 206 (word), 318 (number) | cream or white | disappears, 53, received, i am |
| SCRIPT | Great Vibes | best of 17 scripts | 0 | ~200 | white | Hack, genuine, some, obsession. |
| TITLE | Montserrat 900 | 0.83 | -0.02em | 146 | cream | BLINKIT |

Sizes: {"n53": {"size": 318, "box": [165, 190, 438, 428], "pct_w": 25.3}, "disappears": {"size": 206, "box": [230, 148, 856, 345], "pct_w": 58.1}, "especially": {"size": 140, "box": [255, 250, 832, 387], "pct_w": 53.5}, "before": {"size": 132, "box": [132, 168, 483, 270], "pct_w": 32.5}, "BLINKIT": {"size": 146, "box": [243, 302, 850, 402], "pct_w": 56.2}, "some": {"size": 201, "box": [556, 518, 828, 603], "pct_w": 25.1}, "obsession": {"size": 205, "box": [372, 338, 990, 450], "pct_w": 57.2}, "bread": {"size": 143, "box": [198, 310, 628, 424], "pct_w": 39.9}, "goodness": {"size": 136, "box": [222, 244, 860, 387], "pct_w": 59.0}, "soyeah": {"size": 109, "box": [362, 268, 718, 368], "pct_w": 33.1}, "telling": {"size": 165, "box": [260, 237, 789, 423], "pct_w": 49.0}}

Shadow: soft dark drop shadow, falloff ~12 px at 1080 (-11 luma at 4 px, 0 by 15 px) -> text-shadow 0 3px 12px rgba(0,0,0,.45).
Sparkle: 4-point star glyph replaces the i-dot and trails the last letter of SERIF words (white/cream, ~0.35em).

## Components (canonical motion)
1. **Word pop**: no tween. A word appears fully on one frame (f88 'telling' identical to f97), on its spoken onset (median lead -1 f). Stays until the page swaps. No exit animation.
2. **Stack page**: 1-4 words stacked, mixing styles (small SANS + big CHUNKY/SERIF accent + small SANS), each line staggered left/right (ragged). Words accumulate as spoken; whole page swaps hard.
3. **Frame shrink**: whole video scaled about centre, LINEAR -0.74%/frame (2.65 px/frame/side at 720 wide), from 1.0 to a hold scale (0.847 hook, 0.755 'disappears', 0.87 brand). Behind: stripes or notebook paper. Thin light border. Some framed shots enter HARD at 0.84-0.87 with no tween.
4. **Stars**: small cream 4/5-point stars twinkle on the stripes background around the frame (f130+).
5. **Pill**: square-corner yellow box 398x171 (aspect 2.33), centred x, top y 222; brand word inside. Hard pop.
6. **Star + brand**: red star (~0.9x cap height x2) overlapping the first letter of a CHUNKY cream brand word.
7. **Sticker**: product cut-out ~230-380 px tall, beside the word (right), hard pop.
8. **Hand arrow**: thin white hand-drawn arrow from a word to the product (curved, arrowhead).
9. **UI card**: app screenshot card (white, rounded) over chest area.
10. **Title stack** (hook only): lilac serif 'Secret' (small, left) / cream TITLE word / white SCRIPT word overlapping lower-right. Top y 120-450. Stays the whole hook.

## Layout rules
- Default caption zone: ABOVE the head, y 150-450, centred (single word) or ragged stack.
- Side stack: beside the face (x 560-1000) when the head is high or turned (profile shots).
- Hook captions low-middle (y ~1390-1450) over hands/product, never over the face.
- One page = 1 accent + 0-3 small words, lasts 6-45 f.
- Safe zone respected: x 132-990, y <= 1640 in the reference. We enforce IG safe x 84-900 (right edge 1000 for side stacks only if not under IG buttons) / y <= 1520.
