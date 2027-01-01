"""Builds the recording script PDF for the long video "NEET 2027: Agar tumhe 120 din wapas mil jaayein?".

python make_neet2027_script_pdf.py <fonts_dir> <out.pdf>
Each row: what to SAY (big, for reading while recording) and what appears ON SCREEN (B-roll, big text, motion graphics).
"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FD, OUT = sys.argv[1:3]
pdfmetrics.registerFont(TTFont("Inter", f"{FD}/Inter-Medium.ttf"))
pdfmetrics.registerFont(TTFont("InterB", f"{FD}/Inter-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Anton", f"{FD}/Anton.ttf"))

INK = colors.HexColor("#141414"); MUTE = colors.HexColor("#5d5b55"); ACC = colors.HexColor("#ffd400")
CUE_BG = colors.HexColor("#f4f3ef"); MG_BG = colors.HexColor("#fff6c2"); LINE = colors.HexColor("#dedcd5")
st = lambda n, **k: ParagraphStyle(n, **k)
TITLE = st("t", fontName="Anton", fontSize=30, leading=34, textColor=INK)
SUB = st("s", fontName="Inter", fontSize=11, leading=15, textColor=MUTE)
H1 = st("h1", fontName="Anton", fontSize=20, leading=24, textColor=INK, spaceBefore=4)
H2 = st("h2", fontName="InterB", fontSize=12.5, leading=16, textColor=INK, spaceBefore=10, spaceAfter=4, keepWithNext=1)
SAY = st("say", fontName="Inter", fontSize=12.5, leading=17.5, textColor=INK)
CUE = st("cue", fontName="Inter", fontSize=9.3, leading=12.5, textColor=MUTE)
NOTE = st("note", fontName="Inter", fontSize=10.5, leading=14.5, textColor=INK)
TAG = st("tag", fontName="InterB", fontSize=9, leading=11, textColor=INK)

def rows(items, head=("SAY", "ON SCREEN")):
    data = [[Paragraph(head[0], TAG), Paragraph(head[1], TAG)]]
    styles = [("LINEBELOW", (0, 0), (-1, 0), 1, INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
              ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
              ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]
    for i, (say, cue) in enumerate(items, start=1):
        mg = cue.startswith("MG")
        data.append([Paragraph(say, SAY), Paragraph(cue, CUE)])
        styles += [("BACKGROUND", (1, i), (1, i), MG_BG if mg else CUE_BG), ("LINEBELOW", (0, i), (-1, i), 0.4, LINE)]
    t = Table(data, colWidths=[112 * mm, 62 * mm], repeatRows=1); t.setStyle(TableStyle(styles)); return t

def section(title, time, kind):
    t = Table([[Paragraph(title, H1), Paragraph(f"{time}<br/>{kind}", CUE)]], colWidths=[130 * mm, 44 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACC), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8), ("LEFTPADDING", (0, 0), (-1, -1), 10)]))
    return t

S = []
S += [Paragraph("NEET 2027: Agar tumhe 120 din wapas mil jaayein?", TITLE), Spacer(1, 6),
      Paragraph("Long video script · about 8 minutes · 4 sections of about 2 minutes · Hinglish · @hey.rishish", SUB), Spacer(1, 10)]
ov = [["#", "Time", "What you record", "What I add in the edit"],
      ["1", "0:00–2:00", "Part A: voice only (hook)\nPart B–C: talking head", "B-roll montage, BIG TEXT, music build"],
      ["2", "2:00–4:00", "Talking head", "Prescription card, vitals card, number cards"],
      ["3", "4:00–6:00", "Talking head + your story", "Recap steps, minimum-dose card, B-roll"],
      ["4", "6:00–8:00", "Talking head + closing", "Future projection B-roll, CTA, music peak"]]
ot = Table([[Paragraph(c.replace("\n", "<br/>"), TAG if r == 0 else NOTE) for c in row] for r, row in enumerate(ov)],
           colWidths=[16 * mm, 24 * mm, 62 * mm, 72 * mm])
ot.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, 0), 1, INK), ("LINEBELOW", (0, 1), (-1, -1), 0.4, LINE),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
S += [ot, Spacer(1, 8), Paragraph("How to read this: the left column is what you say. The right column is what I put on screen. "
      "Yellow boxes marked MG are motion graphics (animated cards, numbers, text). Grey boxes are B-roll from your clips, cropped to 16:9. "
      "End every section on a full stop, so the four parts join cleanly.", NOTE)]

# ---------------- SECTION 1
S += [PageBreak(), section("SECTION 1", "0:00 – 2:00", "hook + intro + step 1")]
S += [Paragraph("Part A · HOOK (0:00–1:00) · voice only", H2),
      Paragraph("Record only your voice: calm, slow, with pauses. I lay your clips and big animated text over it, with rising music.", CUE), Spacer(1, 4)]
S += [rows([
    ("Imagine karo. June 2027. NEET ka result aa gaya hai.", "B-roll: sky / campus at evening · BIG TEXT: <b>JUNE 2027</b>"),
    ("Tum phone pe apna roll number daalte ho…", "B-roll: POV hands · BIG TEXT: <b>RESULT</b>"),
    ("aur tumhara naam… list mein nahi hai.", "MG: result screen, 'Not qualified' slides in · sound: low hit"),
    ("Ab main tumse ek sawaal poochta hoon. Agar main tumhe 120 din wapas de doon… toh kya karoge?", "B-roll: empty lecture hall · BIG TEXT: <b>120 DIN</b>"),
    ("Kyunki pichle saal bhi 1 January ko tumne yahi kaha tha: \"is baar pakka.\"", "B-roll: library shelves · BIG TEXT: <b>\"IS BAAR PAKKA\"</b>"),
    ("Shayad ghar mein kuch hua. Tabiyat kharab hui. Ya dimaag mein ek ladai chal rahi thi jo sirf tum jaante ho.", "B-roll: rain on campus · BIG TEXT: <b>LADAI</b>"),
    ("Wo sab tumhari galti nahi thi.", "B-roll: calm shot, music drops"),
    ("Par wo reels? Raat ke 2 baje tak scrolling? Wo \"bas 5 minute\"?", "MG: phone screen with reels scrolling fast · BIG TEXT: <b>\"BAS 5 MINUTE\"</b>"),
    ("Wo tumhari choice thi.", "Hard cut to black · BIG TEXT: <b>CHOICE</b> · sound: hit"),
    ("Toh good news suno. Wo 120 din… abhi tumhare paas hain.", "B-roll: college gate → tree tunnel · music lifts · BIG TEXT: <b>120 DIN</b>"),
    ("Aaj 1 January hai. NEET 2027 abhi shuru hua hai.", "MG: calendar flips to 1 JAN · B-roll: your shadow in the coat · title: <b>NEET 2027</b>"),
])]
S += [Paragraph("Part B · INTRO (1:00–1:25) · talking head", H2)]
S += [rows([
    ("Hi, main Rishish. Main bhi tumhari tarah ek NEET aspirant tha, aur maine NEET pehle attempt mein clear kiya. Aaj main ek government medical college mein MBBS kar raha hoon.", "MG: name lower-third <b>Rishish · MBBS</b> · quick B-roll cut-ins: lab, coat"),
    ("Aur agar mujhe aaj, 1 January ko, NEET 2027 ke liye phir se shuru karna pade, toh ye hai exactly wo plan jo main follow karunga.", "Talking head"),
    ("6 steps. Koi gyaan nahi, koi faltu baat nahi. Bas end tak dekhna.", "MG: 6 locked boxes appear in a row (the journey map)"),
])]
S += [Paragraph("Part C · STEP 1: 120 din ka hisaab (1:25–2:00) · talking head", H2)]
S += [rows([
    ("Step one. Pehle hisaab lagao. Phone kholo, screen time dekho. Maan lo 3 ghante roz. Sunne mein kam lagta hai na?", "MG: journey map, box 1 unlocks · 'STEP 1' title"),
    ("Ab isko 120 din se multiply karo. 360 ghante. Matlab poore 15 din. Din aur raat, sirf scrolling.", "MG: counter 3 × 120 = <b>360 ghante</b> → <b>15 din</b>"),
    ("Tumhe poori bio NCERT ek baar padhne ke liye utna time bhi nahi chahiye.", "B-roll: books / library"),
    ("Main tumhe phone chhodne ko nahi bol raha. Bas roz ke 2 ghante wapas le lo. 120 din mein wo 240 ghante hain.", "MG: card <b>2 ghante wapas = 240 ghante</b>"),
    ("Aur 240 ghante… ek rank badalne ke liye kaafi hote hain.", "Talking head · end of section 1"),
])]

# ---------------- SECTION 2
S += [PageBreak(), section("SECTION 2", "2:00 – 4:00", "steps 2 and 3 · talking head")]
S += [Paragraph("STEP 2: Padhai ko prescription ki tarah lo", H2)]
S += [rows([
    ("Step two. Main MBBS mein hoon, toh ek cheez doctor ki tarah samjhaata hoon.", "MG: journey map, box 2 unlocks"),
    ("Jab doctor dawai likhta hai, toh wo \"jitna mann kare utna kha lo\" nahi likhta. Wo likhta hai: dose kitni, din mein kitni baar, kitne din tak.", "B-roll: lab, hospital · MG: blank prescription pad appears"),
    ("Tumhari padhai bhi aisi hi honi chahiye.", "Talking head"),
    ("Biology NCERT mein Class 11 aur 12 milake around 32 chapters hain. Tumhare paas 120 din hain.", "MG: <b>32 chapters</b> · <b>120 din</b>"),
    ("Toh prescription hai: roz ek chapter. 120 din mein poori NCERT teen baar se zyada.", "MG: prescription writes itself: <b>Rx: Bio NCERT · 1 chapter · roz · 120 din</b>"),
    ("Physics: roz 30–40 questions. Chemistry: roz ek topic aur uske questions.", "MG: two more lines added to the prescription"),
    ("Ye dose chhoti lagti hai. Par dawai ka kaam dose se nahi, consistency se hota hai. Ek din 10 goli kha loge toh theek nahi hoge. Roz ek loge tab hoge.", "Talking head · quote card: <b>Dose nahi, consistency.</b>"),
])]
S += [Paragraph("STEP 3: Mock test tumhare vitals hain", H2)]
S += [rows([
    ("Step three. Hospital mein patient aata hai toh sabse pehle vitals check hote hain: BP, pulse, temperature. Vitals batate hain andar kya chal raha hai.", "MG: box 3 unlocks · B-roll: BP practical (you)"),
    ("Tumhare mock test tumhare vitals hain.", "MG: monitor line (heartbeat) · BIG TEXT: <b>MOCK = VITALS</b> · sound: beep"),
    ("Par zyada tar aspirants kya karte hain? Test dete hain, marks dekhte hain, dukhi hote hain… aur next test.", "Talking head"),
    ("Ye waisa hi hai jaise BP naapo aur report phaad do.", "MG: report card tears in two · sound: paper rip"),
    ("Har mock ke baad ek ghanta sirf analysis: galat kyun hua? Concept nahi aata tha, silly mistake thi, ya time khatam hua? Teen colour, teen reason.", "MG: three colour tags: <b>Concept</b> (red) · <b>Silly</b> (yellow) · <b>Time</b> (blue)"),
    ("Har hafte ek full mock. 120 din mein around 17 mocks.", "MG: 17 small test sheets stack up"),
    ("Aur 17 honest analysis tumhe utna sikha denge jitna 100 video nahi sikha sakte.", "Talking head · end of section 2"),
])]

# ---------------- SECTION 3
S += [PageBreak(), section("SECTION 3", "4:00 – 6:00", "recap · steps 4 and 5 · your story")]
S += [Paragraph("Quick recap", H2)]
S += [rows([
    ("Toh abhi tak: Step one, 240 ghante wapas liye. Step two, padhai ka prescription likha. Step three, mock ko vitals ki tarah padhna seekha.", "MG: journey map with 3 boxes unlocked, a tick on each as you say it"),
])]
S += [Paragraph("STEP 4: Bad days ki minimum dose", H2)]
S += [rows([
    ("Step four. Aur ye sabse important hai.", "MG: box 4 unlocks, glows"),
    ("Ye 120 din perfect nahi honge. Bukhaar aayega. Ghar pe mehmaan aayenge. Kisi din mock mein 400 aayenge aur lagega sab khatam.", "Quick B-roll cuts on each item · sound: soft whoosh"),
    ("Us din ke liye ek minimum dose pehle se decide karo. Sirf 10 pages. Ya 20 questions. Bas.", "MG: card <b>Minimum dose: 10 pages / 20 questions</b>"),
    ("Kitna bhi bura din ho, minimum dose miss nahi hogi.", "Talking head"),
    ("Kyunki sach bataun? Tumhara rank tumhare ache din decide nahi karte. Tumhare bure din decide karte hain.", "Quote card: <b>Rank bure din decide karte hain.</b>"),
])]
S += [Paragraph("YOUR STORY (30–40 seconds) · in your own words", H2),
      Paragraph("This part must be real. Tell one true moment from your NEET preparation, for example: a day you wanted to quit and what you did; "
                "a mock score that broke you and what happened next; or how your first day in medical college felt. "
                "End it with: <b>\"…aur tab samjha, ek bura din poori journey nahi hota.\"</b>", NOTE), Spacer(1, 2),
      Paragraph("On screen: talking head, then slow B-roll of the college and lab under the last line.", CUE)]
S += [Paragraph("STEP 5: Neend bhi padhai hai", H2)]
S += [rows([
    ("Step five, ek MBBS student ki taraf se. Physiology mein padhte hain ki neend mein dimaag din bhar ki padhai ko memory mein save karta hai.", "MG: box 5 unlocks · simple brain graphic 'saving…' bar"),
    ("Toh 4 ghante so ke 14 ghante padhna, ye hardwork nahi hai. Ye apni hi padhai delete karna hai.", "MG: the 'saving' bar fails · BIG TEXT: <b>DELETE</b>"),
    ("6–7 ghante neend. Roz thoda walk. Aur ghar ka khana, sirf chai-samosa nahi.", "MG: three icons: sleep · walk · food"),
    ("NEET phir se ho sakta hai. Par tum ek hi ho.", "Talking head · music softens · end of section 3"),
])]

# ---------------- SECTION 4
S += [PageBreak(), section("SECTION 4", "6:00 – 8:00", "step 6 · future projection · CTA")]
S += [Paragraph("STEP 6: Apna kyun dhoondo", H2)]
S += [rows([
    ("Step six. Last step.", "MG: box 6 unlocks · all six boxes now open"),
    ("Jab 120 din mein se 60 din nikal jayenge, motivation khatam ho jayega. Ye pakka hai.", "MG: a bar labelled 'motivation' drains halfway"),
    ("Us din tumhe motivation nahi bachayega. Tumhara reason bachayega.", "BIG TEXT: <b>REASON</b>"),
    ("Shayad tumhari mummy, jinhe padhne ka mauka nahi mila. Shayad papa, jo aaj bhi ghar chala rahe hain. Shayad tumhara chhota version, jisne pehli baar \"doctor banunga\" bola tha.", "Slow B-roll, warm shots · music swells"),
    ("Apna reason ek kaagaz pe likho. Aur apna target score bhi. Aur usse wahan chipkao jahan roz nazar pade: desk, darwaza, phone wallpaper.", "MG: a sticky note appears with 'Target: ___ / Reason: ___'"),
])]
S += [Paragraph("Future projection", H2)]
S += [rows([
    ("Ab chalo, June 2027 chalte hain.", "MG: calendar flips to JUNE 2027 (callback to the hook)"),
    ("Result aaya hai. Aur sirf do hi raaste hain.", "Screen splits in two"),
    ("Pehla: tum phir se wahi kaagaz dekhte ho aur bolte ho, \"agle saal pakka.\"", "Left side: grey, the same study desk · BIG TEXT: <b>\"AGLE SAAL PAKKA\"</b>"),
    ("Doosra: tum wo kaagaz deewar se utaarte ho, fold karte ho… aur apne white coat ki jeb mein rakh lete ho.", "Right side: colour, B-roll of your coat, campus · music peak"),
])]
S += [Paragraph("Callback + CTA", H2)]
S += [rows([
    ("Main tumhe pichla saal wapas nahi de sakta. Par ye 120 din abhi kisi ne chhue nahi hain. Inhe nahi pata tum pichle saal kahan the.", "Talking head · BIG TEXT: <b>120 DIN</b> (same style as the hook)"),
    ("Comment mein apna target score likho, aur June mein wapas aake batana.", "MG: comment box with 'Target: 650+' typing in"),
    ("Ye video us dost ko bhejo jisko ye 120 din chahiye.", "MG: share icon"),
    ("Aur NEET motivation aur real MBBS life ke liye channel subscribe karo.", "MG: subscribe button + @hey.rishish"),
    ("Milte hain… white coat mein.", "Final shot: you in the coat · fade out · music ends"),
])]

# ---------------- notes
S += [PageBreak(), Paragraph("Before you record", H1), Spacer(1, 6)]
for n in [
    "<b>Check the NEET 2027 date.</b> \"120 din\" assumes the exam is around early May, as usual. NTA has not confirmed the date. If it is different, change the number everywhere you say it.",
    "<b>Chapter count.</b> \"Around 32 chapters\" (Class 11 + 12 Biology, rationalized NCERT) should be checked against your books; say the exact number.",
    "<b>Only real facts about you.</b> The script uses only what you told me: first attempt, MBBS at a government medical college. The story slot in Section 3 is yours.",
    "<b>Recording.</b> Section 1 Part A is voice only: quiet room, phone close to your mouth. Everything else is talking head at eye level, light on your face, same shirt and place for all four sections so the parts match.",
    "<b>Framing.</b> The final video is 16:9, so record the talking head in landscape (phone sideways). Leave a little space on one side; I place motion graphics there.",
    "<b>Send each section as you finish it.</b> I edit each one: 16:9 crops of your clips, motion graphics, music and sound effects.",
]:
    S += [Paragraph("•  " + n, NOTE), Spacer(1, 6)]

def foot(c, d):
    c.saveState(); c.setFont("Inter", 8); c.setFillColor(MUTE)
    c.drawString(18 * mm, 10 * mm, "NEET 2027 · 120 din · script"); c.drawRightString(192 * mm, 10 * mm, f"{d.page}"); c.restoreState()
SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                  title="NEET 2027: Agar tumhe 120 din wapas mil jaayein? (script)", author="@hey.rishish").build(S, onFirstPage=foot, onLaterPages=foot)
print("done", OUT)
