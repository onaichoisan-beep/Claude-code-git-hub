global.window={};eval(require('fs').readFileSync('render/words.js','utf8'));eval(require('fs').readFileSync('render/designs.js','utf8'));
const picks='ACBBBBABAABCCBAC'.split('');
const plan=window.BEATS.map((b,i)=>({beat:i+1,name:b.n,words:[b.w0,b.w1],t0:+b.t0.toFixed(3),t1:+b.t1.toFixed(3),pick:picks[i],design:JSON.parse(JSON.stringify(b.D[picks[i]]))}));
plan[0].design.pages[2].x_.pill.t='';
plan[4].design.pages[2].L[0].k[0].t='mein 10';
require('fs').writeFileSync('render/plan.json',JSON.stringify(plan,null,1));
console.log(plan.map(p=>p.beat+p.pick+' '+p.t0+'-'+p.t1).join(' | '));
