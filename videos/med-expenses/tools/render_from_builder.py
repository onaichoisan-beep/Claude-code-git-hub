"""Render a reel from the text the creator saved in the Reel Builder page.

python render_from_builder.py <saved_reel.json (ArtifactData read of reels/<id>)> <base spec.py> <base.mp4> <fonts_dir> <out.mp4>
Clips and timing of the clips come from the base spec; every text beat comes from the saved JSON.
"""
import json, os, subprocess, sys, tempfile, runpy
saved, spec, base, fonts, out = sys.argv[1:6]
d = json.load(open(saved)); d = d.get("data", d)
sp = runpy.run_path(spec)
texts = []
for b in d["texts"]:
    b = {k: v for k, v in b.items() if v not in (None, "")}
    if "msgs" in b: b["msgs"] = [(m.get("who") or None, m["text"], m.get("at", 0.8)) for m in b["msgs"]]
    texts.append(b)
src = f"END = {sp['END']}\nRB_WATERMARK = {sp.get('RB_WATERMARK', ('@hey.rishish', 0.075))!r}\nTEXTS = {texts!r}\n"
tmp = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False); tmp.write(src); tmp.close()
subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "reelbuilder.py"), tmp.name, base, fonts, out], check=True)
if d.get("notes"): print("Creator notes:", d["notes"])
