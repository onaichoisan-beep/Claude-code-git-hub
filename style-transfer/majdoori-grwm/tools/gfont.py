import sys,re,urllib.request,os
fam,wt,out=sys.argv[1],sys.argv[2],sys.argv[3]
q=fam.replace(' ','+')+(':wght@'+wt if wt!='0' else '')
req=urllib.request.Request('https://fonts.googleapis.com/css2?family='+q,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0) AppleWebKit/537.36 Chrome/120 Safari/537.36'})
css=urllib.request.urlopen(req).read().decode()
# pick latin block (last)
blocks=re.findall(r'/\* (\S+) \*/\s*@font-face\s*{([^}]*)}',css)
url=None
for sub,b in blocks:
  if sub=='latin': url=re.search(r'url\((\S+?)\)',b).group(1)
if not url: url=re.search(r'url\((\S+?)\)',css).group(1)
urllib.request.urlretrieve(url,out); print(out,os.path.getsize(out))
