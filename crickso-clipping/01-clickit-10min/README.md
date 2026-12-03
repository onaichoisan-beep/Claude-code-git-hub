# Crickso clip 01 – "10 minute ka vaada"

- Source: Influencer folder, `1021 (1)(1) (2).mp4` (29.7s, already edited by the creator).
- Output: 19.5s, 1080x1920, 30fps, 48 kHz audio, -13 LUFS, every shot levelled to within ~1.3 dB. Instagram Reels, India.
- Trimmed to start on the hook (source 10.1s): dropped the slow dialect setup and the car-meme insert.
- Added: yellow hook box (first 2.75s), bold Hinglish captions with yellow key words and a small pop-in,
  3 punch-ins (on "20 minute", "tere pe?", "Crickso Google kar le"), light saturation and contrast boost,
  synthesised SFX (boom, two pops, ding).
- Captions sit at y=1190 on two-shots and drop lower on close-ups so they don't cover mouths or the logo pop-ups.

Rebuild: `python3 edit-data/build.py <source.mp4> renders/crickso-01-clickit-10min.mp4 <workdir>`
- Source audio drops ~11-13 dB on the 19.8-23.7s and 28.3s+ two-shots; build.py lifts those shots (QUIET list) before levelling.
