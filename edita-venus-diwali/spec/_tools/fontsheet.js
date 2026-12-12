const {chromium}=require('playwright');const fs=require('fs');
const groups=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:200}});
const fonts=fs.readdirSync('web/fonts').filter(f=>f.endsWith('.woff2'));
let css=fonts.map(f=>`@font-face{font-family:'${f.replace('.woff2','')}';src:url('fonts/${f}')}`).join('\n');
for(const g of groups){
 const rows=g.fonts.map(f=>`<div style="display:flex;align-items:center;gap:20px;border-bottom:1px solid #444"><span style="font:14px monospace;color:#aaa;width:220px">${f}</span><span style="font-family:'${f}';font-size:90px;letter-spacing:${g.ls}em;color:#faf8ad;line-height:1.25">${g.text}</span></div>`).join('');
 fs.writeFileSync('web/_fs.html',`<style>${css} body{margin:0;background:#222;padding:10px}</style><img src="../${g.ref}" style="height:120px">${rows}`);
 await p.goto('file://'+process.cwd()+'/web/_fs.html');
 await p.evaluate(async(fs_)=>{for(const f of fs_) await document.fonts.load(`90px '${f}'`)},g.fonts);
 await p.screenshot({path:`an/fs_${g.id}.png`,fullPage:true});}
await b.close();})();
