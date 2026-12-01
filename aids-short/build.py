"""Builds index.html + compositions/captions.html from words.json (script words with timings)."""
import json, html

W, H, FPS = 1080, 1920, 30
words = json.load(open("words.json"))
VIDEO_END = 76.83
END_CARD = 2.6
DUR = round(VIDEO_END + END_CARD, 2)
HOOK_END = 6.2  # background swapped only for the hook

def find(seq, start=0):
    """Index of the first word of `seq` (space separated) at or after `start`."""
    toks = [t.lower() for t in seq.split()]
    norm = lambda s: "".join(c for c in s.lower() if c.isalnum())
    for i in range(start, len(words) - len(toks) + 1):
        if all(norm(words[i + k]["text"]) == norm(toks[k]) for k in range(len(toks))):
            return i
    raise SystemExit(f"phrase not found: {seq}")

def span(seq, start=0):
    i = find(seq, start); j = i + len(seq.split()) - 1
    return words[i]["start"], words[j]["end"], j + 1

# --- B-roll cutaways: (phrase, image, stamp) ------------------------------------
cut_plan = [
    ("Aaj World AIDS Day hai", "ribbon", None),
    ("MBBS student hoon", "steth", None),
    ("HIV ek virus hai", "virus", None),
    ("CD4 cells pe attack karta hai", "tcell", None),
    ("immune system ke soldiers hain", "wbc", None),
    ("last stage hota hai", "virus2", None),
    ("gambhir bimariyan de sakta hai", "hospital", None),
    ("Lekin medicines ke saath", "pills", None),
    ("ek taboo sa maan liya hai", "lonely", None),
    ("hug karne se", "hug", "x"),
    ("khana share karne se", "food", "x"),
    ("Sirf blood", "blood", None),
    ("unprotected intercourse", "couple", None),
    ("shared needles", "needle", None),
    ("maa se bachche mein", "mother", None),
    ("World AIDS Day ka important motto", "ribbon", None),
    ("virus ka ilaaj hai", "pills", None),
    ("Test karwao free hai", "steth", None),
]
cuts, pos = [], 0
for phrase, img, stamp in cut_plan:
    s, e, pos = span(phrase, pos)
    s = max(s - 0.08, HOOK_END)
    e = max(e + 0.15, s + 1.1)
    cuts.append((round(s, 2), round(e, 2), img, stamp))
for a, b in zip(cuts, cuts[1:]):  # never overlap
    if a[1] > b[0]:
        cuts[cuts.index(a)] = (a[0], b[0], a[2], a[3])

# --- caption groups: 3-4 words, break at punctuation ----------------------------
groups, cur = [], []
for w in words:
    cur.append(w)
    t = w["text"]
    nxt = words[words.index(w)+1] if words.index(w)+1 < len(words) else None
    if t[-1] in ".,?!" or len(cur) >= 4 or (nxt and nxt["start"] - w["end"] > 0.3):
        groups.append(cur); cur = []
if cur: groups.append(cur)
caps = []
for g in groups:
    s = max(g[0]["start"] - 0.05, 0.15)
    e = min(g[-1]["end"] + 0.1, VIDEO_END)
    caps.append([s, e, " ".join(x["text"].strip(",.") for x in g)])
for a, b in zip(caps, caps[1:]):
    if a[1] > b[0] - 0.02: a[1] = b[0] - 0.02

# --- sound effects: whoosh on every other cutaway, pop on stamps, impact on "Stigma"
whooshes = ["sfx_002", "sfx_006", "sfx_007"]
sfx, wi = [], 0
for k, (s, e, img, stamp) in enumerate(cuts):
    if stamp:
        sfx.append((s + 0.25 - 0.29, "sfx_003", 0.9))
    elif k % 2 == 0:
        sfx.append((s - 0.16, whooshes[wi % 3], 0.55)); wi += 1
s_prob, _, _ = span("Problem yeh hai")
sfx.append((s_prob - 0.72, "sfx_005", 0.45))
s_stig, _, _ = span("Stigma ka nahi")
sfx.append((s_stig - 0.03, "sfx_004", 0.7))
sfx.append((VIDEO_END - 0.16, "sfx_002", 0.6))

SFXDUR={"sfx_001":2.6,"sfx_002":0.6,"sfx_003":0.4,"sfx_004":2.0,"sfx_005":1.9,"sfx_006":0.7,"sfx_007":0.6}
# --- index.html ------------------------------------------------------------------
img_tags, stamp_tags, tl = [], [], []
for k, (s, e, img, stamp) in enumerate(cuts):
    d = round(e - s, 2)
    img_tags.append(f'<div id="cut{k}" class="clip cut" data-start="{s}" data-duration="{d}" data-track-index="2">'
                    f'<img id="cut{k}-img" src="assets/img/{img}.jpg" alt=""><div class="shade"></div></div>')
    tl.append(f'tl.fromTo("#cut{k}-img",{{scale:1.18,filter:"blur(14px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.22,ease:"power3.out"}},{s});')
    tl.append(f'tl.to("#cut{k}-img",{{scale:1.06,duration:{max(d-0.22,0.1):.2f},ease:"none"}},{s+0.22:.2f});')
    if stamp:
        stamp_tags.append(f'<div id="x{k}" class="clip stamp" data-start="{s+0.2:.2f}" data-duration="{max(d-0.2,0.3):.2f}" data-track-index="4"><div id="x{k}-in" class="x">✕</div></div>')
        tl.append(f'tl.fromTo("#x{k}-in",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"back.out(2)"}},{s+0.2:.2f});')

# punch-ins on the real footage, alternating at caption groups (fast-cut feel)
zoom = []
for k, (s, e, t) in enumerate(caps):
    if s < HOOK_END: continue
    z = [1.0, 1.12, 1.05, 1.18][k % 4]
    zoom.append(f'tl.set("#foot-wrap",{{scale:{z}}},{s:.2f});')

sfx_tags = "\n      ".join(
    f'<audio id="sfx{k}" class="clip" src="assets/sfx/{name}.mp3" data-start="{max(t,0):.2f}" data-duration="{SFXDUR[name]}" data-volume="{v}" data-track-index="11"></audio>'
    for k, (t, name, v) in enumerate(sorted(sfx)))

index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Poppins", sans-serif; overflow: hidden; }}
      #foot-wrap {{ position: absolute; inset: 0; transform-origin: 50% 35%; }}
      #footage {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #hook-bg {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 38%, #e0303c 0%, #b3121f 45%, #4a050c 100%); z-index: 3; }}
      #hook-ribbons {{ position: absolute; inset: 0; opacity: .12; background-image: url(assets/img/ribbon.png); background-size: 160px; }}
      #hook-me {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; z-index: 4; }}
      .cut {{ position: absolute; inset: 0; overflow: hidden; z-index: 5; }}
      .cut img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.15) 0%, rgba(0,0,0,.05) 40%, rgba(0,0,0,.55) 100%); }}
      .stamp {{ position: absolute; inset: 0; z-index: 6; display: flex; align-items: center; justify-content: center; }}
      .x {{ font-family: "Poppins"; font-weight: 900; font-size: 520px; line-height: 1; color: #ff2a3a; text-shadow: 0 10px 40px rgba(0,0,0,.6); margin-top: -260px; }}
      #captions {{ position: absolute; inset: 0; z-index: 8; }}
      #corner {{ position: absolute; inset: 0; z-index: 9; pointer-events: none; }}
      #ribbon {{ position: absolute; right: 44px; top: 190px; width: 78px; filter: drop-shadow(0 3px 8px rgba(0,0,0,.45)); }}
      #handle {{ position: absolute; left: 44px; top: 206px; font-weight: 700; font-size: 30px; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,.7); }}
      #endcard {{ position: absolute; inset: 0; z-index: 10; }}
      #endcard img {{ width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
      <div id="foot-wrap"><video id="footage" class="clip" src="assets/footage.mp4" data-start="0" data-duration="{VIDEO_END}" data-track-index="0" muted playsinline></video></div>
      <div id="hook-bg" class="clip" data-start="0" data-duration="{HOOK_END}" data-track-index="1"><div id="hook-ribbons"></div></div>
      <video id="hook-me" class="clip" src="assets/hook_cutout.webm" data-start="0" data-duration="{HOOK_END}" data-track-index="2" muted playsinline data-layout-allow-occlusion data-layout-ignore></video>
      {chr(10).join('      ' + t for t in img_tags).strip()}
      {chr(10).join('      ' + t for t in stamp_tags).strip()}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{VIDEO_END}" data-track-index="5" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>
      <div id="corner" class="clip" data-start="0" data-duration="{VIDEO_END}" data-track-index="6" data-layout-ignore><img id="ribbon" src="assets/img/ribbon.png" alt=""><div id="handle">@hey.rishish</div></div>
      <div id="endcard" class="clip" data-start="{VIDEO_END}" data-duration="{END_CARD}" data-track-index="1"><img id="endcard-img" src="assets/img/cover.png" alt=""></div>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{VIDEO_END}" data-volume="1" data-track-index="9"></audio>
      <audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{DUR}" data-volume="0.13" data-fade-in="0.8" data-fade-out="1.5" data-track-index="10"></audio>
      {sfx_tags}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#hook-me", {{ scale: 1.12 }}, {{ scale: 1.0, duration: 0.5, ease: "expo.out" }}, 0);
      tl.fromTo("#endcard-img", {{ scale: 1.08, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "power3.out" }}, {VIDEO_END});
      {chr(10).join('      ' + t for t in tl + zoom).strip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open("index.html", "w").write(index)

# --- captions.html -------------------------------------------------------------
cap_tags, cap_tl = [], []
for k, (s, e, t) in enumerate(caps):
    cap_tags.append(f'<div id="cap{k}" class="cap"><span id="cap{k}-t">{html.escape(t)}</span></div>')
    cap_tl.append(f'tl.set("#cap{k}",{{opacity:1,visibility:"visible"}},{s:.2f});')
    cap_tl.append(f'tl.fromTo("#cap{k}-t",{{y:14}},{{y:0,duration:0.14,ease:"power3.out"}},{s:.2f});')
    cap_tl.append(f'tl.set("#cap{k}",{{opacity:0,visibility:"hidden"}},{e:.2f});')
captions = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{ position: absolute; left: 0; width: 100%; top: 1110px; text-align: center; opacity: 0; visibility: hidden; overflow: visible; }}
    .cap span {{ display: inline-block; white-space: nowrap; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 58px; line-height: 1.15;
      color: #fff; padding: 10px 26px; border-radius: 14px; background: rgba(0,0,0,.62); letter-spacing: -0.5px; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {chr(10).join('    ' + t for t in cap_tags).strip()}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + t for t in cap_tl).strip()}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""
import os
os.makedirs("compositions", exist_ok=True)
open("compositions/captions.html", "w").write(captions)
print(f"{len(caps)} caption lines, {len(cuts)} cutaways, {len(sfx)} sfx, duration {DUR}s")
longest = max(caps, key=lambda c: len(c[2])); print("longest line:", longest[2])
