# Playvanta – Deep Field cricket coaching ad (Gaya ji)

43 s, 1080x1920, 30 fps, -14 LUFS. Video files live in `media/playvanta/` (gitignored).

## Inputs
- VO: ElevenLabs "Raju" (41.9 s), word timings in `vo_words.json` (faster-whisper)
- Real footage: client Drive folder `1S7PyLyi-WgWk81MpBTZe3_BWoM5j3QpJ` (VID-20261110-WA0014…0045)
- AI clips: 14 Gemini clips uploaded in chat (Gemini sparkle left in, as instructed)
- BGM: ElevenLabs Music v2.5 via Higgsfield (dhol/tabla + brass sports promo, instrumental)
- Whooshes: Epidemic Sound (via Higgsfield)

## Build
1. `python3 cut.py`: cuts the 21 segments (shot list in the file) into `base.mp4`
2. `python3 compose.py out.mp4`: logo, locality chips, text, film burns/white flashes, end card
3. `bash mix.sh`: VO + ducked BGM + 4 whooshes, then remux to `playvanta_v1.mp4`

Change the phone number: edit `PHONE` in `compose.py`, then rerun steps 2–3.

## v2 (feedback: better-looking real clips, all vertical)
- Re-picked the cleanest real shots: WA0029 bowling in green nets, WA0036 indoor batting swing, WA0045 helmet drive, WA0025 net cage, WA0043 coach with boy
- Every landscape clip is a 3-panel vertical stack (three moments of the same clip): WA0021 nets, WA0019 trophy + clapping, WA0038 coach briefing, WA0027 catching drill
- New grade on real footage: denoise, contrast, saturation, warm shift, sharpen, vignette

## Client notes covered
- Locality names pop on screen as the VO says them (0–11.4 s)
- Real batting / bowling / fielding / fitness / coaching clips through the middle
- Last 5.7 s: end card with Playvanta logo, phone number, call and WhatsApp icons
- Logo stays top-right for the whole video
- 4 film-burn + white-flash transitions with soft whooshes at 14.56, 19.62, 29.32, 37.30 s
