# CUTS: reference (chiraggg.11), 720x1280 @30 fps, 780 f, 26.12 s
Method: per-frame mean abs diff (full + mid band) + HSV hist correlation (spec/_tools/cuts.py). Cadence: native 30 fps, no duplicated frames.
Frame-style events measured separately with spec/_tools/framebox.py (inner-video box per frame).

| # | first | last | time (s) | len (f) | type | content | in | on-screen |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 67 | 0.00-2.23 | 67 | speaker, FRAMED | holds bag, OK sign | hard (start) | stripes bg, shrink 1.0->0.847 linear f1-22 then hold; title stack Secret/BLINKIT/Hack; low captions + pill |
| 2 | 68 | 137 | 2.23-4.57 | 70 | speaker | same take | hard cut | top captions; f106-136 shrink 1.0->0.755 linear on stripes, stars twinkle; 'disappears' |
| 3 | 138 | 217 | 4.57-7.23 | 80 | speaker + product | unpacking bread | hard cut | stacked mixed caption, product sticker, yellow pill; f195-214 shrink 1.0->0.87 on notebook paper |
| 4 | 218 | 286 | 7.23-9.53 | 69 | speaker + product | shows free can | hard cut | low caption near can, 'Free' + hand arrow + can sticker |
| 5 | 287 | 356 | 9.53-11.87 | 70 | speaker | bread + can | hard cut | top captions, side stack right of face |
| 6 | 357 | 393 | 11.87-13.10 | 37 | speaker, FRAMED | same | hard cut | stripes bg static 0.87 (enters HARD, no tween); app-cart screenshot card; can sticker |
| 7 | 394 | 429 | 13.10-14.30 | 36 | b-roll video | bread + can held up | hard cut | stacked caption + hand arrow to product |
| 8 | 430 | 478 | 14.30-15.93 | 49 | b-roll video | bread held by top | hard cut | huge serif '53' + sans stack |
| 9 | 479 | 543 | 15.93-18.10 | 65 | speaker profile | eating toast | hard cut | script+chunky+sans side stack |
| 10 | 544 | 565 | 18.10-18.83 | 22 | speaker profile | bite | hard cut | 'good stuff.' side stack |
| 11 | 566 | 656 | 18.87-21.87 | 91 | speaker, FRAMED | chewing, toast | hard cut (whoosh f560) | notebook-paper bg static ~0.84; chunky + script |
| 12 | 657 | 780 | 21.90-26.12 | 124 | speaker | CTA with bread, can | hard cut (hit f655) | pill, star+brand, arrow+sticker, closing serif 'disappears.' |

Screen time: plain full-frame speaker/b-roll 64%, framed (shrink/paper/stripes) 36%. Longest shot 124 f (4.1 s). Shots average 2.2 s.
Camera: ORB similarity per shot (spec/_tools/cam.py): no digital zoom/pan in any shot (scale 1.000 +/-0.01, noise). The only 'camera' move is the frame shrink.
