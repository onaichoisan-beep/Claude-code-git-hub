const {chromium}=require('playwright');const fs=require('fs');
const [a,b]=process.argv.slice(2).map(Number);const plan=JSON.parse(fs.readFileSync('render/plan.json'));
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/render/render.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(async()=>{for(const f of ['IT','SG','LC','GV','MS'])await document.fonts.load(`100px ${f}`)});
fs.mkdirSync('vid',{recursive:true});
for(let f=a;f<b;f++){await p.evaluate(([f,plan])=>window.renderAt(f,plan),[f,plan]);
 await p.screenshot({path:`vid/f_${String(f+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:95});}
console.log('done',a,b,'errors',JSON.stringify(errs));await br.close();})();
