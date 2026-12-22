// node render.mjs still out_dir width t1,t2,...     |  node render.mjs clip out.mp4 width fps from to
import {createRequire} from 'module';import {spawn} from 'child_process';import fs from 'fs';import http from 'http';import path from 'path';
const require=createRequire(import.meta.url);const {chromium}=require('playwright');
const root=path.resolve(path.dirname(new URL(import.meta.url).pathname),'..');const mime={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2'};
const srv=http.createServer((q,s)=>{const f=path.join(root,decodeURI(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{s.writeHead(e?404:200,{'content-type':mime[path.extname(f)]??'application/octet-stream'});s.end(d)})}).listen(0,'127.0.0.1');await new Promise(r=>srv.on('listening',r));
const [mode,out,w,...a]=process.argv.slice(2);
const b=await chromium.launch({args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text().slice(0,600))});p.on('pageerror',e=>console.log('PAGEERR',e.stack?.slice(0,600)));
await p.goto(`http://127.0.0.1:${srv.address().port}/src/index.html?w=${w}`);await p.waitForFunction('window.ready',null,{timeout:60000});
const get=async T=>Buffer.from((await p.evaluate(t=>window.frame(t),T)).split(',')[1],'base64');
if(mode==='still'){fs.mkdirSync(out,{recursive:true});let ts=a[0].split(',').map(Number);if(a[0]==='mid'){const I=await p.evaluate('window.info');const [k,n]=[+a[1],+a[2]];ts=I.shots.flatMap((s,i)=>{const e=I.shots[i+1]??I.DUR;return(process.env.Q?process.env.Q.split(',').map(Number):[.2,.85]).map(q=>s+(e-s)*q)}).filter((_,i)=>i%n===k)}const t0=Date.now();for(const T of ts)fs.writeFileSync(`${out}/${T.toFixed(2).padStart(6,'0')}.jpg`,await get(T));console.log(((Date.now()-t0)/ts.length|0)+' ms/frame')}
else{const fps=+a[0],f0=+a[1],f1=+a[2];const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-threads','1','-pix_fmt','yuv420p',out]);ff.stderr.on('data',d=>console.log(''+d));for(let i=f0;i<f1;i++){const d=await get(i/fps);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r));if((i-f0)%60===0)console.log(i)}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done')}
await b.close();srv.close();
