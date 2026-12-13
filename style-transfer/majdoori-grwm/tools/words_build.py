import json
W=json.load(open('aroll/words_lv3.json'))
R={0:'Jeene',1:'ke',2:'chaar',3:'din',4:'mein',5:'se',6:'paanch',7:'din',8:'toh',9:'mere',10:'majdoori',11:'karne',12:'mein',13:'hi',14:'jaa',15:'rahe',16:'hain.',
17:'Diwali',18:'pe',19:'toh',20:'diye',21:'ka',22:'diwala',23:'nikal',24:'gaya.',
25:'Tab',26:'log',27:'Instagram',28:'pe',29:'sympathy',30:'de',31:'rahe',32:'hain',33:'ki',34:'"Oh,',35:'aap',36:'ghar',37:'nahi',38:'jaa',39:'paaye?',40:'Feeling',41:'so',42:'sad',43:'for',44:'you,',45:'take',46:'care."',
47:'Check',48:'karo,',49:'koi',50:'aaya',51:'kya',52:'mera',53:'kaam',54:'karne',55:'ke',56:'liye?',
57:'Yaar,',58:'toh',59:'sympathy',60:'mat',61:'do.',62:'Gyaan',63:'bahut',64:'dete',65:'log,',66:'jabki',67:'zaroorat',68:'tujhe',69:'paison',70:'ki',71:'hai.',
79:'I',80:'know',81:'peeche',82:'kachra',83:'hai.',84:'I',85:'know,',86:'but',87:'main',88:'bhi',89:'koi',90:'kachre',91:'se',92:'kam',93:'nahi',94:'hoon.',
95:'Toh',96:'mere',97:'ko',98:'bhi',99:'tum',100:'kooda',101:'daan',102:'mein',103:'phek',104:'do.',105:'Nahi,',106:'kooda',107:'daan',108:'mein',109:'phek',110:'do',111:'mere',112:'ko',113:'bhi,',114:'toh',115:'kaam',116:'karaate',117:'hain.',
118:'Lo,',119:'ek',120:'din',121:'kaam',122:'se',123:'main',124:'apne',125:'ghar',126:'nahi,',127:'seedha',128:'Bhagwan',129:'ke',130:'ghar',131:'jaaunga.',
132:'Mere',133:'toh',134:'aansu',135:'hi',136:'nahi',137:'bache.',
144:'Main',145:'pankhe',146:'se',147:'nahi',148:'latakta',149:'hoon,',150:'kyunki',151:'itna',152:'vajan',153:'hai',154:'mera,',155:'pankha',156:'hi',157:'gir',158:'jaayega.',
159:'Mere',160:'marne',161:'ke',162:'baad',163:'bhi',164:'mere',165:'ye',166:'room',167:'waale',168:'mera',169:'deposit',170:'nahi',171:'denge.'}
E=json.load(open('aroll/edl.json'))
def o2e(t):
  for p in E['EDL']:
    if p['o0']-0.06<=t<=p['o1']+0.06: return round(min(max(t,p['o0']),p['o1'])-p['o0']+p['e0'],3)
  return None
out=[]
for i,w in enumerate(W):
  if i in R:
    s,e=o2e(w['s']),o2e(min(w['e'],w['s']+1.0))
    out.append({'w':R[i],'s':s,'e':e,'dev':w['w']})
# fix: a word's end shouldn't pass next start
for a,b in zip(out,out[1:]):
  if a['e']>b['s']: a['e']=b['s']
json.dump(out,open('aroll/words_edit.json','w'),ensure_ascii=False,indent=0)
print(len(out)); print(' '.join('%s[%.2f]'%(w['w'],w['s']) for w in out))
