# SFJ video 4 (Undhiyu): beat cut v1, on Udi Udi Jaye (Raees)

`python3 beatcut.py [--nomusic] [--nocaps]` writes `media/renders/SFJ_undhiyu_beatcut_v1[_nomusic].mp4`. It is 67.4 s, 1080x1920 at 30 fps, -14 LUFS.

Built the way the client approved on the dhokla v2:
- **Every rough-cut clip, in rough-cut order:** all 56, and 1809 appears twice (shop-front wide, then his line). Nothing is reused or reordered, and every clip plays as shot (no stabilisation).
- **Host lines on camera, never voiceover:** 1784 (hook), 1786, 1790, 1809 and 1814, all at +5 dB.
  The music fades down over 0.8 s before each line (-22 dB under him), stays down through gaps under 1.5 s, and fades back up over 0.8 s.
  Measured: the host lines are -13.3 to -15.0 dB RMS, against -13.6 to -15.6 for the music-only sections.
- **Song:** the in-point is 97.5 s, so the hook line sits on the "koi bhi kathinai" build.
  The "Udi udi jaye" chorus (107.6 s) drops on the first prep shot (10.05 s). 123 BPM, and every cut lands on a beat or half-beat.
- **Food shots:** 1-2 beats each (0.49-0.98 s) at ~1.5x, with push-in and pull-out zooms plus a beat swell.
  Film burns on the drop, into the frying and into the logo. Whip pans into 1786 and the shop front; zoom-throughs into the tadka (1780), the lid-off steam (1802) and the serve (1804).
- **Captions:** yellow + white Montserrat Black.
  - Kitchen talking shots (1784, 1786, 1790): the host's beanie touches the top of the frame, so these captions sit over his chest, in front of him.
  - Shop front (1809) and in-shop CTA (1814): the captions sit behind him (MODNet matte), below the SFJ sign.
  - Hook text: "Patang ne dori / vagar na chale!", then "Jalebi ne fafda / vagar na chale!", then "Uttarayan ma / Undhiyu vagar? 👀".
