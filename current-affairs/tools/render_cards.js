// Usage: node render_cards.js cards.json OUTDIR   (run from anywhere; needs playwright)
// cards.json: [{"file":"2026-11-30-ca-q1","q":"...","o":["A","B","C","D"],"svg":"<g>...</g>"}]  (svg drawn in a 1000x500 viewBox, hero style)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,jsonPath,outDir]=process.argv;const cards=JSON.parse(fs.readFileSync(jsonPath,'utf8'));
const dir=__dirname;const tpl=fs.readFileSync(path.join(dir,'tpl.html'),'utf8');
const cols=['#f4b942','#e8765a','#4fb286','#5b8def'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
fs.mkdirSync(outDir,{recursive:true});
for(const c of cards){const opts=c.o.map((t,i)=>`<div class="opt"><span class="b" style="background:${cols[i]}">${'ABCD'[i]}</span><span class="t">${t}</span></div>`).join('');
const html=tpl.replace('%%Q%%',c.q).replace('%%OPTS%%',opts).replace('%%SVG%%',c.svg);
const tmp=path.join(dir,'_tmp_'+c.file+'.html');fs.writeFileSync(tmp,html);
await p.goto('file://'+tmp);await p.waitForTimeout(500);await p.screenshot({path:path.join(outDir,c.file+'.png')});fs.unlinkSync(tmp);}
await b.close()})();
