"""keys.py <ep...> : lists 'a3.word' keys in ep.js and w('a3','word') in score.py that are not in the voice timing."""
import json,re,sys,os
for e in sys.argv[1:]:
    L={l['id']:[re.sub('[^a-z0-9]','',(x[0] if isinstance(x,list) else x['w']).lower()) for x in l['words']] for l in json.load(open(f'eps/{e}/timing.json'))['lines']}
    k=set(re.findall(r"'(a\d+)(?:\.(#?\w+))?(?:[+-][\d.]+)?'",open(f'eps/{e}/ep.js').read()))
    if os.path.exists(f'eps/{e}/score.py'):k|=set(re.findall(r"[^a-z]w\('(a\d+)','(\w+)'\)",open(f'eps/{e}/score.py').read()))|{(a,'') for a in re.findall(r"\b[se]\('(a\d+)'\)",open(f'eps/{e}/score.py').read())}
    for a,b in sorted(k):
        if a not in L or (b and b[0]!='#' and b not in L[a]) or (b and b[0]=='#' and int(b[1:])>=len(L[a])):print(e,a,b,'|',' '.join(L.get(a,['(no line)'])))
