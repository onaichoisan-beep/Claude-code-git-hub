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

## v3 (feedback: still some unaesthetic clips; number given)
- Dropped weak real clips (WA0024, WA0021, WA0038 panels, WA0027, WA0033, WA0028)
- Kept the cleanest real shots: WA0045, WA0019 trophy (3-panel, punched in), WA0025, WA0015, WA0043, WA0036, WA0029
- Fielding and fitness now use the AI catch (9ab5bad2) and agility (34b2ef51) clips; AI sunset drill (266f5cea) in the hook
- Phone: +91 62009 85144

## v5/v6: सीकरिया मोड़ fix
- On-screen tag corrected (v5)
- VO patched (v6): the word from a new ElevenLabs Raju take (Sikaria_*.mp3, 0.88–1.94s) is spliced over the original 2.575–3.545s, atempo 1.093, +1.7 dB -> `vo_fixed.wav`. Timing is unchanged.

## Client notes covered
- Locality names pop on screen as the VO says them (0–11.4 s)
- Real batting / bowling / fielding / fitness / coaching clips through the middle
- Last 5.7 s: end card with Playvanta logo, phone number, call and WhatsApp icons
- Logo stays top-right for the whole video
- 4 film-burn + white-flash transitions with soft whooshes at 14.56, 19.62, 29.32, 37.30 s
