# Builds index.html from the shot list + template. Times are voiceover times (seconds).
import json, pathlib
P = pathlib.Path(__file__).resolve().parent.parent
TOTAL = 53.8
SYNC = json.load(open(P / "tools/sync_report.json"))
SRC = {
    "L1": "assets/clips/L1_c4_synced.mp4", "L2": "assets/clips/L2_c1_synced.mp4", "L6": "assets/clips/L6_c2_synced.mp4",
    "c3": "assets/clips/c3.mp4", "R": "assets/clips/c5.mp4",
}
# (start, end, src, media_in, move)
#   Lx = AI anchor already warped to the VO (lip-sync); media_in is derived.
#   R  = real shop reel; "crop" zooms in from the top to hide its burned-in address bar + IG watermark.
SHOTS = [
    (0.00, 3.70, "L1", None, "none"),   # ANCHOR walking, woollen coat on her arm (lip-sync) - सर्दियों में woollen कपड़ों की सफाई की चिंता अब छोड़ दीजिए
    (3.70, 4.15, "R", 52.95, "crop"),   # REAL: wrapped quilt/woollen
    (4.15, 7.75, "L2", None, "none"),   # ANCHOR at the shop (lip-sync)            - क्योंकि Glamour Dry Cleaners लेकर आया है… Winter Special
    (7.75, 8.60, "R", 0.30, "crop"),    # REAL: decorated storefront               - Offer!
    (8.60, 10.40, "R", 5.00, "crop"),   # REAL: the owner at his counter [BURN 1]  - 76 Years of Trust
    (10.40, 12.20, "R", 28.30, "crop"), # REAL: shop from the street               - के साथ Glamour Dry Cleaners पर
    (12.20, 13.20, "R", 3.00, "crop"),  # REAL: GR logo on the wall                - कपड़ों की सफाई का भरोसा
    (13.20, 15.50, "c3", 0.00, "zin"),  # AI: storefront                           - और बेहतरीन सर्विस
    (15.50, 17.30, "R", 41.00, "crop"), # REAL: blazer / jacket                    - Sweaters, Jackets
    (17.30, 19.60, "R", 31.20, "crop"), # REAL: steam-press boiler                 - सभी woollen कपड़ों की gentle cleaning
    (19.60, 21.45, "R", 50.00, "crop"), # REAL: wrapped woollen shawl/blanket      - जिससे कपड़ों की softness, freshness
    (21.45, 22.70, "R", 51.90, "crop"), # REAL: wrapped quilt                      - और quality
    (22.70, 24.00, "R", 11.15, "crop"), # REAL: blazer on hanger                   - बनी रहे
    (24.00, 25.50, "R", 37.50, "crop"), # REAL: shelf of packed winter clothes [BURN 2] - इस winter season अपने
    (25.50, 26.60, "c3", 2.30, "zin"),  # AI: storefront                           - पसंदीदा कपड़ों की
    (26.60, 31.14, "GFX", 0, "none"),   # full-screen Dry Cleaning पर → 10% OFF    - dry cleaning पर पाइए पूरे 10% OFF का शानदार discount
    (31.14, 34.50, "L6", None, "none"), # ANCHOR (lip-sync) [BURN 3]               - तो देर किस बात की! इस सर्दी अपने woollen कपड़ों की
    (34.50, 35.90, "R", 1.20, "crop"),  # REAL: storefront                         - खास देखभाल के लिए आज ही
    (35.90, 38.25, "L6", None, "punch"),# ANCHOR (lip-sync)                        - visit करें Glamour Dry Cleaners
    (38.25, 40.00, "R", 25.20, "crop2"),# REAL: Gaya street [BURN 4]               - Near Prem Talkies
    (40.00, 41.70, "R", 27.00, "crop2"),# REAL: walking to the shop                - Beside Petrol Pump, 56 Shaheed Road
    (41.70, 43.10, "R", 28.70, "crop"), # REAL: storefront from street             - Gaya 823001
    (43.10, 45.00, "R", 22.60, "crop"), # REAL: decorated storefront               - (pause)
    (45.00, 48.40, "c3", 0.00, "none"), # AI: storefront behind phone card         - 915 588 4401
    (48.40, 49.40, "R", 3.00, "crop"),  # REAL: GR logo wall                        - (end of number)
    (49.40, 53.80, "OUTRO", 0, "none"), # logo + tagline                           - Glamour Dry Cleaners, Clean Clothes… Confident You!
]
BURNS = [8.6, 24.0, 31.14, 38.25]
LINE_V0 = {k: v["vo"][0] for k, v in SYNC.items()}

clips, cam = [], []
for k, (s, e, src, mi, mv) in enumerate(SHOTS, 1):
    d = round(e - s, 3); w = f"w{k}"
    if src in ("GFX", "OUTRO"):
        continue
    if src.startswith("L"):
        mi = round(s - LINE_V0[src], 3)
    cls = {"crop": "vw crop", "crop2": "vw crop2"}.get(mv, "vw")
    clips.append(f'      <div class="{cls}" id="{w}"><video id="v{k}" src="{SRC[src]}" muted playsinline data-start="{s}" data-duration="{d}" data-media-start="{mi}" data-track-index="0"></video></div>')
    a, b = {"zin": (1.0, 1.12), "punch": (1.16, 1.2), "crop": (1.28, 1.34), "crop2": (1.4, 1.45)}.get(mv, (1.0, 1.05))
    cam.append(f'      tl.fromTo("#{w}", {{ scale: {a} }}, {{ scale: {b}, duration: {d}, ease: "none" }}, {s});')

tpl = (P / "tools" / "template.html").read_text()
html = (tpl.replace("<!--CLIPS-->", "\n".join(clips)).replace("//CAMERA", "\n".join(cam))
           .replace("__BURNS__", json.dumps(BURNS)).replace("__TOTAL__", str(TOTAL)))
(P / "index.html").write_text(html)
print(len(clips), "clips")
