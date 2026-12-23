// node capture.cjs outDir start end step [threeDir] : renders raw frames start..end (24 fps)
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [out,a,b,st,three]=process.argv.slice(2);const root=path.resolve(__dirname,'..');fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0];const f=u.startsWith('/three/')?path.join(three,u.slice(7)):path.join(root,u);
 fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
 const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await br.newPage({viewport:{width:1920,height:1080}});
 p.on('console',m=>m.type()=='error'&&console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://localhost:${srv.address().port}/src/scene.html`);await p.waitForFunction('window.ready',null,{timeout:60000});
 const L=(st.includes(',')?st.split(',').map(Number):Array.from({length:Math.ceil((b-a)/st)},(_,i)=>+a+i*st));
 for(const f of L){const s=await p.evaluate(f=>{draw(f/24);return document.querySelector('canvas').toDataURL('image/png')},f);fs.writeFileSync(`${out}/${String(f).padStart(4,'0')}.png`,Buffer.from(s.split(',')[1],'base64'))}
 await br.close();srv.close()});
