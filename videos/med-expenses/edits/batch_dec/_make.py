# 10 videos from the December clips + matching old ones. Creator's face in every video (brand),
# @hey.rishish top-left, end cards G/H/I/J rotated (tracked in END_CARDS.md).
import glob, subprocess
A = "/tmp/claude-0/-home-user-Claude-code-git-hub/63355ac8-e737-5185-a230-1c95badec4de/scratchpad/assets/money spent"
HEAD = '''DROP = None
END = {end}
FADE_OUT = 0.4
MID_CAPTIONS = True
CAPTION_BOX = False
XFADE = "fade"
XFADE_DUR = 0.3
WATERMARK = ("@hey.rishish", 0.075, "left")
ENDCARD = None  # end frame removed at creator request
SHOTS = {shots}
SFX = [("Lit_heartbeat1", 0.8, -13), ("Quick_whoosh", {turn}, -14)]
'''
F = {"fit": True}; FS = {"fit": True, "smooth": True}; SM = {"smooth": True}
V = {
 "01_become_a_doctor": ("H", [
   ("IMG_7606", 0.77, 2.2, "NEET aspirant, this is where you actually become a doctor", {}),
   ("IMG_7609", 1.43, 1.8, "corridors full of dettol and dreams", F),
   ("WARD_blurred", 0.0, 0.6, "wards where patients become your teachers", {}),
   ("IMG_7611", 0.07, 1.5, "rounds with your whole batch", FS),
   ("IMG_8307", 14.43, 2.2, "one day, this coat will be yours too 🤍", SM)]),
 "02_hospital_waiting": ("J", [
   ("IMG_7608", 0.13, 2.4, "NEET aspirant, the hospital is waiting for you", F),
   ("F1D19DE4", 0.0, 1.8, "every sunset you spent studying", SM),
   ("E56BD187", 0.75, 1.1, "every late night", {"denoise": True}),
   ("bc1a3ac4", 16.83, 1.8, "is building this version of you", SM),
   ("IMG_0773", 3.85, 1.9, "and it's worth it 🤍", SM)]),
 "03_in_two_years": ("G", [
   ("IMG_7608", 2.4, 2.2, "NEET 2027 aspirant, picture yourself here in 2 years", F),
   ("IMG_7609", 0.2, 1.4, "walking these corridors", F),
   ("IMG_9858", 9.1, 1.6, "presenting to your batch", F),
   ("IMG_0752", 1.4, 1.6, "sitting in medical conferences", F),
   ("IMG_9323", 1.38, 2.0, "like i do now 🤍", SM)]),
 "04_dont_know": ("I", [
   ("IMG_7555", 2.33, 2.0, "things NEET aspirants don't know about MBBS 👀", {}),
   ("IMG_7609", 1.43, 1.5, "hospital postings start early", F),
   ("IMG_7604", 7.13, 1.6, "you ride to the hospital every day", FS),
   ("WARD_blurred", 0.0, 0.6, "patients become your teachers", {}),
   ("IMG_2515", 0.3, 2.0, "and you love every bit of it 🤍", FS)]),
 "05_padhai_khatam": ("H", [
   ("IMG_0959", 8.7, 2.2, "NEET ke baad padhai khatam? 😂", {}),
   ("IMG_7555", 0.5, 1.5, "MBBS: notes on notes on notes", {}),
   ("IMG_7565", 0.0, 1.6, "a desk that never sleeps", F),
   ("IMG_7554", 0.0, 1.5, "still studying 😮‍💨", {}),
   ("IMG_9247", 5.0, 1.8, "but now it's for something i love 🤍", {"transpose": 2, "fit": True, "smooth": True})]),
 "06_first_posting": ("G", [
   ("IMG_7609", 1.43, 2.0, "POV: your first hospital posting 🩺", F),
   ("5C9521A2", 0.0, 1.1, "crowded wards", SM),
   ("IMG_7611", 0.07, 1.3, "following seniors on rounds", FS),
   ("WARD_blurred", 0.0, 0.6, "real patients, for the first time", {}),
   ("IMG_7606", 0.77, 1.6, "nervous. proud. both.", {}),
   ("MeinLAB", 9.0, 1.8, "and it's only the beginning 🤍", {})]),
 "07_day_in_life": ("J", [
   ("IMG_7604", 7.13, 1.8, "a day in my MBBS life 🩺", FS),
   ("IMG_7608", 0.13, 1.5, "morning: the hospital", F),
   ("IMG_7609", 1.43, 1.3, "rounds", F),
   ("IMG_7555", 2.33, 1.5, "evening: notes", {}),
   ("IMG_7565", 0.0, 1.6, "night: study again", F),
   ("IMG_9323", 0.55, 1.8, "and i'd choose it again 🤍", SM)]),
 "08_pharmacology": ("I", [
   ("IMG_7554", 0.0, 2.0, "MBBS student when pharmacology has 400 drug names 😮‍💨", {}),
   ("IMG_7555", 0.5, 1.5, "drug after drug", {}),
   ("IMG_7565", 2.0, 1.5, "chapter after chapter", F),
   ("IMG_0959", 1.17, 1.4, "night after night", {}),
   ("IMG_0773", 3.85, 1.9, "one day, these names will save lives 🤍", SM)]),
 "09_textbooks_to_wards": ("G", [
   ("IMG_1510", 2.2, 1.8, "MBBS: from textbooks to hospital wards", {}),
   ("IMG_7555", 2.33, 1.4, "first: endless notes", {}),
   ("IMG_4318", 7.03, 1.4, "then: labs with your batchmates", {}),
   ("IMG_7609", 1.43, 1.4, "now: hospital corridors", F),
   ("WARD_blurred", 0.0, 0.6, "now: real patients", {}),
   ("IMG_8785", 1.33, 1.8, "every step was worth it 🤍", {"transpose": 1, "fit": True, "smooth": True})]),
 "10_study_with_me": ("H", [
   ("IMG_7565", 0.0, 2.2, "study with me: MBBS edition 📚", F),
   ("IMG_7555", 2.33, 1.5, "notes", {}),
   ("IMG_7554", 0.0, 1.4, "focus", {}),
   ("IMG_1480", 4.77, 1.5, "lectures", {}),
   ("E56BD187", 0.75, 1.1, "late nights", {"denoise": True}),
   ("bc1a3ac4", 20.33, 1.8, "see you at the top 🤍", SM)]),
}
def clip_len(stem):
    p = glob.glob(f"{A}/**/{stem}*", recursive=True)[0]
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
for name, (card, shots) in V.items():
    t = 0.0; out = []
    for i, (src, sin, d, txt, ex) in enumerate(shots):
        last = i == len(shots) - 1
        d = round(min(d * (1 if src == "WARD_blurred" else 1.3), clip_len(src) - sin - (0.05 if last else 0.32)), 2)
        sh = {"t": round(t, 2), "src": src, "in": sin, "text": txt}; sh.update(ex); out.append(sh); t += d
    open(f"{name}.py", "w").write(f"# December batch: {name}\n" + HEAD.format(end=round(t, 2), card=card, shots=repr(out).replace("}, {", "},\n    {"), turn=out[2]["t"]))
    print(f"{name:24} card {card}  main {t:5.2f}s  + end card 2.2s = {t+2.2:5.2f}s")
