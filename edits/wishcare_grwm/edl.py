# Base edit in creator1 style: snap reframes on phrase boundaries, pauses removed, warm grade.
# Each row: src_in, src_out, scale (vs full frame), focus x, focus y (0-1 of source), note
import json, subprocess, sys, cv2, numpy as np

SRC = "../my/src.mp4"
EDL = [
    (0.00, 1.04, 1.00, .50, .40, "hook wide-ish selfie: 'This makeup is done by'"),
    (1.04, 2.10, 1.28, .50, .36, "hook punch: 'only 3 products'"),
    (3.56, 5.93, 1.00, .50, .40, "wide: 'Hi everyone, welcome to another get ready with me'"),
    (5.93, 7.72, 1.00, .50, .40, "ear close: 'Apne ear stack se'"),
    (7.98, 8.96, 1.30, .46, .34, "punch: 'bore ho chuki hoon'"),
    (8.96, 11.20, 1.00, .50, .40, "wide: 'We are going to change my ear piercing stack'"),
    (11.20, 14.55, 1.15, .46, .40, "tight: 'Outfit ke liye obviously the most colourful palette I have'"),
    (14.55, 15.03, 1.35, .44, .36, "punch: 'black.'"),
    (15.03, 16.84, 1.00, .50, .40, "medium: 'Delhi wapas aate hi jo mujhe'"),
    (16.84, 18.17, 1.22, .50, .30, "tight: 'garmi ke thapede pade hai'"),
    (18.17, 19.57, 1.00, .50, .40, "original B&W fire shot: 'Bohot zyada garmi hai'"),
    (19.57, 21.50, 1.00, .50, .40, "medium: 'You know that I just live on skin tint'"),
    (21.50, 22.90, 1.22, .50, .30, "tight: 'I am a skin tint girly'"),
    (22.90, 24.08, 1.00, .50, .40, "product close: 'This is the skin tint'"),
    (24.08, 25.40, 1.00, .50, .40, "medium: 'I am using. This is from WishCare'"),
    (25.40, 27.45, 1.18, .50, .32, "tight: 'Daily Tinted Fluid Sunscreen'"),
    (27.45, 28.68, 1.00, .50, .40, "medium: 'Ye maine abhi recently'"),
    (28.68, 29.50, 1.15, .50, .32, "tight: 'order kiya tha'"),
    (29.50, 30.23, 1.00, .50, .40, "'My shade is'"),
    (30.23, 31.52, 1.00, .50, .40, "product close: 'M203'"),
    (32.93, 34.68, 1.00, .50, .40, "tight face: 'Ek baar skin tints lagane'"),
    (34.68, 36.10, 1.18, .50, .30, "punch: 'lag jaoge na, uske baad'"),
    (36.10, 37.50, 1.00, .50, .40, "'you cannot bear foundation'"),
    (37.50, 39.35, 1.00, .50, .40, "blend close: 'Garmi hoti hai na bahar ki'"),
    (39.62, 41.40, 1.20, .50, .30, "punch: 'foundation stick nahi kar sakte'"),
]
W, H, OW, OH = 720, 1280, 480, 854
NO_GRADE = {10}  # keep the original's own B&W shot as is


def grade(t):
    cap = cv2.VideoCapture(SRC); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
    f = f.astype(float); b, g, r = f[..., 0].mean(), f[..., 1].mean(), f[..., 2].mean()
    sat = cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2HSV)[..., 1].mean()
    luma = np.median(cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2GRAY))
    shift = max(0, 40 - (r - b)) / 2
    kr, kb = (r + shift) / r, (b - shift) / b
    s = float(np.clip(88 / max(sat, 1), 1.0, 1.55))
    gamma = float(np.clip((luma / 136) ** -0.6, 0.9, 1.15))
    return round(kr, 3), round(kb, 3), round(s, 3), round(gamma, 3)


def main():
    rows, fc, vlab, alab = [], [], [], []
    t = 0.0
    for i, (a, b, s, cx, cy, note) in enumerate(EDL):
        cw, ch = W / s, H / s
        x = min(max(cx * W - cw / 2, 0), W - cw); y = min(max(cy * H - ch / 2, 0), H - ch)
        kr, kb, sat, gam = (1, 1, 1, 1) if i in NO_GRADE else grade((a + b) / 2)
        col = "" if i in NO_GRADE else f",colorchannelmixer=rr={kr}:bb={kb},eq=saturation={sat}:gamma={gam}"
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop={cw:.1f}:{ch:.1f}:{x:.1f}:{y:.1f},scale={OW}:{OH}:flags=lanczos,setsar=1{col}[v{i}]")
        d = b - a
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={d - 0.012:.3f}:d=0.012[a{i}]")
        vlab.append(f"[v{i}]"); alab.append(f"[a{i}]")
        rows.append(dict(i=i, src_in=a, src_out=b, t_in=round(t, 3), t_out=round(t + d, 3), scale=s, note=note, grade=[kr, kb, sat, gam]))
        t += d
    n = len(EDL)
    fc.append("".join(vlab) + f"concat=n={n}:v=1:a=0,fps=30,fade=t=out:st={t - 0.6:.2f}:d=0.6[vo]")
    fc.append("".join(alab) + f"concat=n={n}:v=0:a=1,afade=t=out:st={t - 0.6:.2f}:d=0.6,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100[ao]")
    json.dump(dict(duration=round(t, 3), segments=rows), open("edl.json", "w"), indent=1)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
           "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           "-c:a", "aac", "-b:a", "128k", "base480.mp4"]
    subprocess.run(cmd, check=True)
    print("edit length", round(t, 2), "s,", n, "shots, mean shot", round(t / n, 2), "s")


if __name__ == "__main__":
    main()
