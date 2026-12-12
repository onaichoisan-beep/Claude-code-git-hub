import json
W=json.load(open('spec/aroll_words_hi.json'))['words']; E=json.load(open('spec/edl.json'))
R="""Guys mujhe na ek bahut important cheez address karni hai
ye camera ke saamne aake getting ready scenes
ekdum hadbadi _ mein jaldi jaldi ready hoke baatein karna mujhko bilkul maza nahi aata hai ismein
aur ab toh Diwali mein dus kaam ho rahe hote hain
matlab outfit decide karo, dus party attend karo uske baad appointment lo, wait karo aur phir waxing pe pain bhi sehna
nahi bhai
ab main toh shave kar leti hoon aur shaving ko kam mat samajhna
specially is Venus ke purple razor ko toh underestimate bilkul bhi mat karna
ye strip dekh rahe ho, avocado oil hai ismein
ekdum smoothly glide karta hai skin pe
aur skin waxing jaise ekdum smooth aur soft ban jaati hai
toh is Diwali don't rush through getting ready
apna time lo, apne tareeke se taiyaar~ho aur sabse zaroori
is poore process ko enjoy karo sirf apne liye
bye""".split()
assert len(R)==len(W),(len(R),len(W))
def o2e(t):
    for x,y,e in E['EDL']:
        if t<x: return e
        if t<=y: return e+t-x
    return E['EDIT_DUR']
out=[]
for r,w in zip(R,W):
    if r=='_': out[-1]['e']=round(o2e(w['e']),3); continue
    out.append(dict(w=r.replace("~"," "),s=round(o2e(w['s']),3),e=round(o2e(w['e']),3)))
json.dump(out,open('spec/aroll_words_edit.json','w'),ensure_ascii=False)
open('web/words.js','w').write('window.WORDS='+json.dumps(out,ensure_ascii=False)+';window.EDIT_DUR='+str(E['EDIT_DUR'])+';')
print(len(out)); print(' '.join(f"{i}:{w['w']}@{w['s']}" for i,w in enumerate(out)))
