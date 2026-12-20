# Griha Pravesh / Kumbh Ghado reel: beat map and edit plan

Reference: Instagram reel DbDmSr7v8wy (client-forwarded). 1080x1920, 91.8 s, edited in InShot.
Song: Gujarati folk track, "Kumbh ghadulo mari laage maro saybo..." (the reel's own audio, saved locally as `media/kumbh-ghadulo-song.mp3`, not committed).

## 1. Reference breakdown

| Time | What's on screen | Notes |
|---|---|---|
| 0.0 – 2.1 | Black title card: red `॥ કુંભઘડો ॥`, white `॥ ગૃહ પ્રવેશ ॥ નવા સપના, નવું ઘર, નવી શરૂઆત` | Only text in the whole video |
| 2.1 – 7.9 | Flower rangoli circles + "WELCOME" petal rangoli, slow top-down glide | Decor |
| 7.9 – 11.8 | Marigold/rose petal close-ups, puja thali | Details |
| 11.8 – 19.0 | Elders doing puja, mata photo, thali | Horizontal clips letterboxed with black bars |
| 19.0 – 25.0 | Little girl with folded hands next to grandparents; girl carrying the kumbh with family | Cute family moment |
| 25.0 – 43.7 | Girl steps over the threshold onto the kanku plate, walks the flower circles leaving footprints | One long held take: vocals start here (~30.5 s) |
| 43.7 – 52.7 | Woman with kumbh on her head enters, steps on kanku thal, walks in | Main ritual |
| 52.7 – 61.0 | Family placing the kumbh, hands on it, smiling group | |
| 61.0 – 63.2 | Close-up of the decorated kumbh (coconut, leaves) | Detail insert |
| 63.2 – 76.0 | Mandir with dhoop smoke, family pranam, couple doing aarti | |
| 76.0 – 84.0 | Pair photos in front of the mandir (mother-daughter, elders, couple, two women) | Posed shots |
| 84.0 – 86.8 | Whole family group at the mandir | |
| 86.8 – 91.8 | Couple photo (circle/iris reveal transition), final family group outside | Song fades out |

Style: plain cuts with a few soft dissolves, natural colour, no captions, original audio muted (song only), slow calm pacing (a shot every ~3–6 s, one 13 s hold for the entry). Its cuts land loosely on the music, often 0.3–0.5 s off; ours will land exactly on the grid.

## 2. Song beat map

- Tempo ~129 BPM, one beat = 0.476 s.
- It moves in a **6-count cycle** (garba feel), not 4/4. Accent ("HIT") every 6 beats = **2.86 s**, bigger phrase start every 12 beats = **5.72 s**.
- 0 – 30 s: instrumental intro. Vocals come in at **30.56**.
- Song fades from ~88 s, ends 91.8 s.

**PHRASE starts (main cut points):** 2.00 · 7.71 · 13.42 · 19.16 · 24.85 · 30.56 · 36.27 · 42.00 · 47.72 · 53.43 · 59.14 · 64.85 · 70.57 · 76.28 · 81.99 · 87.72

**HITs in between (secondary cuts):** 4.83 · 10.61 · 16.32 · 21.99 · 27.70 · 33.41 · 39.17 · 44.88 · 50.57 · 56.31 · 62.00 · 67.71 · 73.42 · 79.13 · 84.85

Lyric lines start on the phrases: 30.56, 36.27 ("Kumbh ghadulo mari laage maro saybo"), 42.00 (same line again), 47.72, 53.43, 59.14, 64.85, 70.57, 76.28.

Every beat with its label is in `beat-markers.csv` (seconds + 25 fps timecode). `media/song-with-beat-clicks.mp3` is the song with clicks: low thud = PHRASE, mid click = HIT, faint tick = every beat.

## 3. Edit plan for the client video (same format)

| # | In – Out (s) | Cut on | Song part | Shot to use from raw |
|---|---|---|---|---|
| 1 | 0.00 – 2.00 | | Intro | Black title card, same Gujarati text, red + white |
| 2 | 2.00 – 7.71 | PHRASE | Intro | Rangoli / welcome decor, slow glide (one shot, or split at 4.83) |
| 3 | 7.71 – 13.42 | PHRASE | Intro | Petals, toran, thali, diya close-ups; cut at 10.61 |
| 4 | 13.42 – 19.16 | PHRASE | Intro | Puja / sthapana by elders; cut at 16.32 |
| 5 | 19.16 – 24.85 | PHRASE | Intro | Kids / family candid moments; cut at 21.99 |
| 6 | 24.85 – 30.56 | PHRASE | Build-up | Kumbh lifted onto head, family gathering at the door; cut at 27.70 |
| 7 | 30.56 – 42.00 | PHRASE (vocals in) | Verse 1 | **First step inside**: kanku plate, footprints on flowers. Hold it long; one cut max, at 36.27 |
| 8 | 42.00 – 53.43 | PHRASE | Verse 2 | **Kumbh entry**: woman with kumbh on head crosses threshold, walks in; cut at 47.72 |
| 9 | 53.43 – 59.14 | PHRASE | Verse 3 | Kumbh being placed, hands on it, smiles |
| 10 | 59.14 – 64.85 | PHRASE | Verse 3 | Group shot, then kumbh close-up insert at 62.00 |
| 11 | 64.85 – 70.57 | PHRASE | Verse 4 | Mandir with dhoop smoke, pranam; cut at 67.71 |
| 12 | 70.57 – 76.28 | PHRASE | Verse 4 | Aarti at the mandir |
| 13 | 76.28 – 84.85 | PHRASE, then every HIT (79.13, 81.99) | Verse 5 | Pair / posed photos, one per 2.86 s |
| 14 | 84.85 – 87.72 | HIT | Outro | Whole family at the mandir |
| 15 | 87.72 – 91.8 | PHRASE | Outro | Couple shot with circle reveal, end on family group; fade out with song |

Rules for the cut:
- Song only, raw audio muted (same as reference).
- No captions apart from the opening title card.
- Horizontal clips: fill the frame with a blurred copy behind instead of black bars (cleaner than the reference).
- No InShot-style watermark.
- If raw footage is short, a section can drop to its PHRASE length (5.72 s) and the video can end early on a phrase (e.g. 64.85 or 76.28) with a 1 s audio fade.
- Once raw comes in: match each raw clip to a row above, then adjust if a moment (like the first step) needs more or less time.

## 4. Raw footage (client Drive folder): inventory

| File | Length | What it is | Usable bits |
|---|---|---|---|
| IMG_0717.mov | 5.5 s | Kid's fist opens to show mehndi on her palm | whole clip, nice reveal |
| IMG_0748.mov | 21.6 s | Adult palm "गृह प्रवेश" mehndi, then glide along kitchen counter: kalash, swastik rangoli, milk on stove, mandir, agarbatti | 3.6–9.3 counter glide, 11.0–14.0 milk on stove, 16–20 mandir |
| IMG_0749.mov | 9.9 s | Kalash close-up, pulls back from moong + flowers | 4.0–9.9 |
| IMG_0750.mov | 8.6 s | Paan leaf with 5 laddoos, moves to kalash | 0–2.9, 4.2–8 |
| IMG_0751.mov | 23 s | Top-down: mom drawing swastik at the doorstep | any 3 s |
| IMG_0752.mov | 121 s | Same, full shubh-labh writing | 15–25 (swastik forming), 80–90 (finished) |
| IMG_0760.mov | 179 s | Girl's entry with kumbh: kanku thali at the door, kumbh on head, walks in | 24–30 kumbh onto head, 41–47 standing on thali, 135–146 stepping in with mom, 165–176 walking in. Skip 111–125 (phone screen) and wherever dad kneels filming |
| IMG_0761.mov | 60.6 s | Mom walks in with kumbh, girl joins, places it on the counter, puja corner details | 2.5–8.2 entry, 17–28 walking + close, 35–49 placing, 50–60 details |
| IMG_0785.mov | 16.7 s | **Horizontal.** Hands in kanku/haldi plates, then couple's hand prints on the wall | 2–5 plates, 12.5–15.5 hand prints (blur fill) |
| IMG_0710.heic | photo | Mehndi hands, kid + adult, "गृह प्रवेश" | |
| IMG_0756.jpg | photo | Mom sitting at doorstep puja | (Drive has two identical copies) |
| IMG_0766.heic | photo | Mom pranam at kitchen puja counter | |
| IMG_0790.png | photo | Screenshot, letterboxed, kitchen counter | skip (duplicate of 0802, lower quality) |
| IMG_0798 / 0799 / 0811.jpg | photos | Girl with kumbh on head at the door | |
| IMG_0802.jpg | photo | Puja counter + stove wide | |
| IMG_0803 / 0804.jpg | photos | Couple + girl at the puja counter | |

## 5. Cut list on the beat grid (full song, 91.8 s)

| # | Out time | Source | Clip in | Shows |
|---|---|---|---|---|
| 1 | 0.00–2.00 | Title card | | Black, red + white title |
| 2 | 2.00–4.83 | IMG_0717 | 0.9 | Kid's fist opens, mehndi |
| 3 | 4.83–7.71 | IMG_0710 photo | push-in | Both mehndi hands, "गृह प्रवेश" |
| 4 | 7.71–10.61 | IMG_0748 | 3.6 | Counter glide: kalash + swastik rangoli |
| 5 | 10.61–13.42 | IMG_0748 | 11.0 | Milk on the stove |
| 6 | 13.42–16.32 | IMG_0750 | 0.0 | Paan leaf with laddoos |
| 7 | 16.32–19.16 | IMG_0749 | 5.0 | Kalash with coconut |
| 8 | 19.16–21.99 | IMG_0752 | 15.0 | Top-down, swastik being drawn at the doorstep |
| 9 | 21.99–24.85 | IMG_0756 photo | push-in | Mom seated at doorstep puja |
| 10 | 24.85–27.70 | IMG_0785 | 2.0 | Hands in kanku/haldi plates (horizontal, blur fill) |
| 11 | 27.70–30.56 | IMG_0785 | 12.5 | Hand prints on the wall (blur fill) |
| 12 | 30.56–36.27 | IMG_0760 | 24.0 | Vocals in: kumbh lifted onto the girl's head |
| 13 | 36.27–42.00 | IMG_0760 | 41.0 | Girl standing on kanku thali with kumbh |
| 14 | 42.00–47.72 | IMG_0760 | 140.0 | Girl stepping in with mom |
| 15 | 47.72–53.43 | IMG_0760 | 165.0 | Girl walking inside (punch-in crop to hide dad's phone) |
| 16 | 53.43–59.14 | IMG_0761 | 2.5 | Mom enters with kumbh, petals on the floor |
| 17 | 59.14–62.00 | IMG_0761 | 17.7 | Mom walking, girl runs in |
| 18 | 62.00–64.85 | IMG_0761 | 25.0 | Mom close, holding kumbh, smiling |
| 19 | 64.85–67.71 | IMG_0761 | 36.0 | Walking to the counter |
| 20 | 67.71–70.57 | IMG_0761 | 46.0 | Placing the kumbh |
| 21 | 70.57–76.28 | IMG_0761 | 50.0 | Puja corner details: swastik rangoli, devi photo, diya |
| 22 | 76.28–79.13 | IMG_0766 photo | push-in | Mom pranam |
| 23 | 79.13–81.99 | IMG_0798 photo | push-in | Girl with kumbh at the door |
| 24 | 81.99–84.85 | IMG_0802 photo | push-in | Puja counter wide |
| 25 | 84.85–87.72 | IMG_0803 photo | push-in | Couple + girl |
| 26 | 87.72–91.80 | IMG_0804 photo | circle reveal, slow push | Final family shot, fade with the song |

Spare: IMG_0799, IMG_0811 (girl with kumbh), IMG_0751, IMG_0748 16–20 (mandir + agarbatti).
