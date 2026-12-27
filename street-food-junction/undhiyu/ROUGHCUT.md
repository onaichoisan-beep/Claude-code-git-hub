# SFJ video 4 (Undhiyu): rough cut v1

Renders (local, gitignored): `media/renders/SFJ_undhiyu_roughcut_v1_labelled.mp4` and `SFJ_undhiyu_roughcut_v1_clean.mp4`.
Edit `roughcut_edl.json`, then run `python3 render_rough.py [--nolabels]`. The cut is at 1x, before music, and runs 4:15. Loudness is -16 LUFS: the host's voice peaks hard, so single-pass loudnorm stops short of -14 (the beat cut uses two-pass, which reaches -14).

**Every one of the 56 clips is used, in shoot order (= process order).** The only change to that order is the hook.

1. **HOOK:** host 1784, the full "patang ne dori vagar na chale... Undhiyu vagar kai chaltu hase, vala!" line, on camera.
2. **PREP:** sweet potato, then purple yam, then baby brinjals slit, then yam/suran, potato, raw banana, purple yam wedges, mixed chopping, and everything into the bowl (1736-1762).
3. **FRY:** veg into oil, frying, fried veg in the bowl, next batch (1763-1774).
4. **STUFFED BRINJAL:** masala stuffed in by hand (1775-1777, landscape, cropped to 9:16).
5. **COOK:**
   - Oil and tempering, then peas and beans.
   - The fried veg goes in with host line 1786 ("...hu tamne garam garam ane live Undhiyu j khavdavish").
   - The palak goes in with host line 1790 ("Surti green Undhiyu to aa palak vagar adhuru che").
   - Then muthia, simmer, lid on, lid off with steam.
6. **PURI:** puffing, then on the tray.
7. **SERVE:** hot undhiyu ladled next to the puris.
8. **OUTRO:**
   - Wide of the SFJ shop front.
   - Host line 1809: "London ma Uttarayan vakhte patang male ke na male, pan Street Food Junction ni andar live Undhiyu to malshe j".
   - Host CTA 1814: "To advance order maate thai jao taiyar!"
9. **END:** SFJ logo, 2 s.

Cleanup:
- 1776 is mostly a glove filling the 9:16 crop; keep it short in the beat cut.
- 1782's partial take of the hook line is cut; its peas shot is kept, muted.
- The crew chatter in 1809 (1-10.8 s) is cut.
- Every clip with crew chatter is muted. Kitchen sound plays at 0.35 on chopping, frying and simmering shots.
- Long clips are trimmed to their action: 1762, 1763, 1776, 1780, 1791, 1804.
