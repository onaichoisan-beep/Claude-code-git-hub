const {chromium}=require('playwright');const fs=require('fs');
const jobs=JSON.parse(fs.argv?0:fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:400}});
const fonts=fs.readdirSync('web/fonts').filter(f=>f.endsWith('.woff2'));
let css=fonts.map(f=>`@font-face{font-family:'${f.replace('.woff2','')}';src:url('file://${process.cwd()}/web/fonts/${f}')}`).join('\n');
fs.writeFileSync('web/_fm.html',`<style>${css.replace(/file:\/\/[^']*\/web\//g,'')} body{margin:0;background:#000} #t{position:absolute;left:20px;top:20px;color:#fff;font-size:200px;white-space:nowrap;line-height:1.3}</style><div id=t></div>`);await p.goto('file://'+process.cwd()+'/web/_fm.html');
for(const j of jobs){for(const f of j.fonts){for(const ls of j.ls){
 await p.evaluate(([txt,f,ls])=>{const t=document.getElementById('t');t.textContent=txt;t.style.fontFamily=`'${f}'`;t.style.letterSpacing=ls+'em';},[j.text,f,ls]);
 await p.evaluate(async(f)=>{await document.fonts.load(`200px '${f}'`);await document.fonts.ready},f);
 await p.screenshot({path:`spec/_tools/fm/${j.id}__${f}__${ls}.png`});}}}
await b.close();})();
