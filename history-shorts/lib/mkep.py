"""mkep.py <ep> [< body.js] : writes eps/<ep>/ep.js, importing only the stock names the body uses. Without a body it refreshes the import line."""
import re,sys,os,json,subprocess
h=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));f=f'{h}/eps/{sys.argv[1]}/ep.js'
subprocess.run(['npx','esbuild','lib/stock.js','--bundle','--format=esm','--metafile=/tmp/st-%d.json'%os.getpid(),'--outfile=/tmp/st-%d.js'%os.getpid(),'--log-level=error'],cwd=h,check=True)
m=json.load(open('/tmp/st-%d.json'%os.getpid()));names=[x for o in m['outputs'].values() for x in o['exports']]
b=open(f).read().split('\n',1)[1] if len(sys.argv)>2 else sys.stdin.read()
own=set(re.findall(r'(?:const |,)(\w+)=',b))
n=sorted(x for x in names if re.search(r'(?:(?<![\w.$])|(?<=\.\.\.))'+x+r'(?!\w)',b) and x not in own)
open(f,'w').write("import tj from './timing.json';import {"+','.join(n)+"} from '../../lib/stock.js';\n"+b)
