# SFJ video 3 (Dhokla & Khaman): beat cut v2, on Chogada (Loveyatri)

`python3 beatcut.py [--nomusic] [--nocaps]` writes `media/renders/SFJ_dhokla_beatcut_v2[_nomusic].mp4`. It is 47.4 s, 1080x1920 at 30 fps, -14 LUFS.

v2 changes (user feedback on v1):
- **Every rough-cut clip, in rough-cut order:** 30 clips, nothing reused or moved. 1604, 1606 and 1644 are back; 1648 (not in the rough cut) is out.
- **Host on camera from frame 1** with his full first line (no voiceover). The chef follows.
- **All clips play as shot.** No stabilised versions.
- **Song timing:** the in-point is 83.27 s, so the talking sits on the softer pre-chorus and the "Chogada tara" dhol drop lands on the first making shot (10.9 s).
- **Levels:** host lines +5 dB and other lines +2 dB; the music bed is 3 dB lower than v1.
  The music fades down over 0.8 s before each line, down to -22 dB under the host and -19 dB under the chef. It stays down through gaps shorter than 1.5 s, fades back up over 0.8 s, and starts with a 0.6 s fade-in under the host.
  Measured: the host line is -13.7 LUFS-ish RMS, against -13.6 for the music-only making section.

Unchanged from v1:
- Captions are yellow + white Montserrat Black, with people in front of the text.
- Food shots play at 1.4-3x with push-in and pull-out zooms on the beat.
- Film burns at the start of the making, into the tadka and into the logo.
- A whip pan into the tasting, and zoom-throughs into the 1608, 1614 and 1629 shots.
