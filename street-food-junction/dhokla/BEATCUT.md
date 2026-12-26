# SFJ video 3 (Dhokla & Khaman): beat cut v1, on Chogada (Loveyatri)

`python3 beatcut.py [--nomusic] [--nocaps]` writes `media/renders/SFJ_dhokla_beatcut_v1[_nomusic].mp4`. It is 42.9 s, 1080x1920 at 30 fps, -14 LUFS.

- **Music:** the "Chogada tara" chorus, from 93.95 s of the song (dhol-heavy to ~142 s). 129 BPM, and every cut lands on a beat or half-beat.
  The music ducks under every line (-12 dB under the hook VO, -19 dB elsewhere) and fades out across the logo card.
- **Hook (0-5 s):** steam-burst lid-off (1622), then tadka over the khaman (1629), then the counter spread (1643). The host's VO ("when I was small I loved my mum's dhokla") plays over them.
  Headline: "Missing mummy's / dhokla? 👀". A whip pan goes to the host on camera ("tamaru pan avu j che ne?"), then the chef ("yaado taaji kariye").
- **Making:** batter, then steamer, then the line "dar 1-2 kalake fresh", then khaman lid-off, then white dhokla lid-off with the line "ej desi reet, ej desi taste".
  After that: masala dhokla, cutting, tadka (film burn), chutney and the spread. Food shots play at 1.4-3x with alternating push-in and pull-out zooms plus a beat swell.
- **Tasting:** a whip pan into the host. Captions "Aahaha!", then "Mummy na haath no taste!", then "Tame kyare aavo cho? 👀". A film burn takes it into the SFJ logo.
- **Captions:** the same style as the puff reel (yellow + white Montserrat Black). On people, the person stands in front of the text (MODNet matte).
- **Stabilisation:** 1616 and 1623 (vidstab, in `media/stab3`). vidstab made 1603, 1604, 1608, 1609, 1643 and 1644 worse, so they play raw; the shakiest, 1644, is dropped.
