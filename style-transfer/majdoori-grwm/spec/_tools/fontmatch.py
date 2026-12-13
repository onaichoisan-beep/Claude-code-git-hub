import cv2,numpy as np,glob,os,json,asyncio
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
# word: frame, region (x0,y0,x1,y1) in 720 space, colour mode, candidate fonts
import base64
B64=lambda f: base64.b64encode(open('web/fonts/%s.woff2'%f,'rb').read()).decode()
W={
 'goodness':(620,140,158,580,262,'w',['PaytoneOne','Fredoka-700','Baloo2-800','LilitaOne','BagelFatOne','Sniglet-800','MochiyPop','Coiny','Chango','Rammetto','Nunito-900','Gabarito-900','Bricolage-800','Poppins-800','Rubik-800','TitanOne','BowlbyOne','Chewy','Grandstander-900','MPlusRounded-900','Rowdies-700','Lexend-900','CarterOne','Galindo','VarelaRound','Righteous','DelaGothic','RethinkSans-800','Outfit-900','Urbanist-900','Kanit-800']),
 'telling':(100,165,150,532,288,'y',['PaytoneOne','Fredoka-700','Baloo2-800','LilitaOne','BagelFatOne','Sniglet-800','MochiyPop','Coiny','Chango','Rammetto','Nunito-900','Gabarito-900','Bricolage-800','Poppins-800','Rubik-800','TitanOne','BowlbyOne','Chewy','Grandstander-900','MPlusRounded-900','Rowdies-700','Lexend-900','CarterOne','Galindo','VarelaRound','Righteous','DelaGothic','RethinkSans-800','Outfit-900','Urbanist-900','Kanit-800']),
 'baked with':(645,82,156,540,226,'y',['PaytoneOne','Fredoka-700','Baloo2-800','LilitaOne','BagelFatOne','Sniglet-800','MochiyPop','Coiny','Chango','Rammetto','Nunito-900','Gabarito-900','Bricolage-800','Poppins-800','Rubik-800','TitanOne','BowlbyOne','Chewy','Grandstander-900','MPlusRounded-900','Rowdies-700','Lexend-900','CarterOne','Galindo','VarelaRound','Righteous','DelaGothic','RethinkSans-800','Outfit-900','Urbanist-900','Kanit-800']),
 'happy':(305,215,132,516,254,'w',['Inter-900','Inter-800','Inter-700','ArchivoBlack','Montserrat-900','Poppins-800','Rubik-800','Gabarito-900','Bricolage-800','Nunito-900']),
 'BLINKIT':(9,155,195,573,250,'y',['Inter-900','Inter-800','Inter-700','ArchivoBlack','Montserrat-900','Poppins-800','Rubik-800','Gabarito-900','Bricolage-800','Nunito-900']+['PaytoneOne','Fredoka-700','Baloo2-800','LilitaOne','BagelFatOne','Sniglet-800','MochiyPop','Coiny','Chango','Rammetto','Nunito-900','Gabarito-900','Bricolage-800','Poppins-800','Rubik-800','TitanOne','BowlbyOne','Chewy','Grandstander-900','MPlusRounded-900','Rowdies-700','Lexend-900','CarterOne','Galindo','VarelaRound','Righteous','DelaGothic','RethinkSans-800','Outfit-900','Urbanist-900','Kanit-800']),
 'Secret':(9,115,136,280,190,'p',['InstrumentSerif','BodoniModa-500','DMSerifDisplay','Playfair-700','Gloock','AbrilFatface','YoungSerif','RozhaOne','YesevaOne','Prata','LibreBodoni-700','BodoniModa-800','GildaDisplay','Limelight','Playfair-900']),
 'disappears':(130,150,122,590,255,'y',['InstrumentSerif','BodoniModa-500','DMSerifDisplay','Playfair-700','Gloock','AbrilFatface','YoungSerif','RozhaOne','YesevaOne','Prata','LibreBodoni-700','BodoniModa-800','GildaDisplay','Limelight','Playfair-900']),
 'obsession.':(645,242,228,666,304,'w',['PinyonScript','GreatVibes','Allura','Italianno','Parisienne','Ballet','Corinthia','MeaCulpa','Ephesis','MonsieurLaDoulaise','RougeScript','ImperialScript','LavishlyYours','Birthstone','Tangerine-700','AlexBrush','HerrVon','MrsSaintDelafield','WindSong','PetitFormal']),
}
def mask(n,box,mode):
  im=cv2.imread('ref/f/%05d.jpg'%n)
  x0,y0,x1,y1=box; c=im[y0:y1,x0:x1].astype(int); B,G,R=c[...,0],c[...,1],c[...,2]
  if mode=='w': m=(B>228)&(G>228)&(R>228)
  elif mode=='y': m=(R>225)&(G>220)&(B<205)&(B>120)&(R-B>35)
  else: m=(R>215)&(B>200)&(G<215)&(R-G>12)
  m=m.astype(np.uint8)*255
  n_,lab,st,_=cv2.connectedComponentsWithStats(m)
  keep=np.zeros_like(m)
  for i in range(1,n_):
    if st[i,4]>25: keep[lab==i]=255
  ys,xs=np.where(keep>0); return keep[ys.min():ys.max()+1,xs.min():xs.max()+1]
def ncc(a,b):
  b=cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA).astype(float); a=a.astype(float)
  a-=a.mean(); b-=b.mean(); return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
res={}
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--allow-file-access-from-files']); pg=br.new_page(viewport={'width':2400,'height':400})
  for word,(n,x0,y0,x1,y1,mode,cands) in W.items():
    ref=mask(n,(x0,y0,x1,y1),mode); cv2.imwrite('an/fm_%s_ref.png'%word.strip('.'),ref)
    sc=[]
    for f in cands:
      pg.set_content(f"<style>@font-face{{font-family:X;src:url(data:font/woff2;base64,{B64(f)})}}body{{margin:0;background:#000}}span{{font-family:X;font-size:200px;color:#fff;letter-spacing:%s;padding:40px;display:inline-block;white-space:nowrap}}</style><span>{word}</span>" % ('-0.04em' if 'Inter' in f else '0'))
      pg.wait_for_timeout(150)
      buf=pg.screenshot(); im=cv2.imdecode(np.frombuffer(buf,np.uint8),0)
      m=(im>128).astype(np.uint8)*255; ys,xs=np.where(m>0); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
      # also tracking-free compare: aspect
      sc.append((round(ncc(ref,m),3),f,round(m.shape[1]/m.shape[0],2)))
    sc.sort(reverse=True); res[word]={'ref_aspect':round(ref.shape[1]/ref.shape[0],2),'top':sc[:4],'all':{f:float(s) for s,f,a in sc}}
    print(word,res[word])
  br.close()
json.dump(res,open('an/fontmatch.json','w'),indent=1)
