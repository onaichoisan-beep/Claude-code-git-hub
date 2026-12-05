# Glamour Dry Cleaners (Gaya): 76-second Hindi promo

Pipeline (media is not committed: footage, voiceover and renders stay local):
1. `edl.py`: shot list (timeline start, source clip, in-point) timed to the ElevenLabs voiceover.
2. `cut.py`: cuts each shot to 1080x1920 at 30fps and concatenates them into `base.mp4`. The unique.gaya clips are cropped to remove their burned-in watermark and address banner.
3. `bgm2.py <out.wav> 76.8`: synthesized Indian bed (tabla keherwa, santoor, tanpura, manjira), mixed at about -27 LUFS.
4. `fx.py`: film-burn and white-flash layer at 3.31, 19.48, 43.05 and 57.2s, blended with screen mode.
5. `gfx.js`: renders the text cards, the red "aaj hi call karein" ticker and the stand-in logo with Playwright (Poppins font from @fontsource).
6. `comp.py <logo.png> <out.mp4>`: composites everything. The voice is at -16 LUFS and the earshot whooshes sit at -11/-13 dB.
