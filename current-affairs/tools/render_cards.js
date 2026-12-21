// Usage: node render_cards.js cards.json OUTDIR   (run from anywhere; needs playwright)
// Carousel: add "ans":true,"correct":0-3,"exp":"Malayalam explanation","src":"Source: ..." to also render <file>-a.png (answer slide).
// cards.json: [{"file":"2026-11-30-ca-q1","q":"...","o":["A","B","C","D"],"svg":"<g>...</g>"}]  (svg drawn in a 1000x500 viewBox, hero style)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,jsonPath,outDir]=process.argv;const cards=JSON.parse(fs.readFileSync(jsonPath,'utf8'));
const dir=__dirname;const tpl=fs.readFileSync(path.join(dir,'tpl.html'),'utf8');
const tplA=fs.readFileSync(path.join(dir,'tpl_ans.html'),'utf8');
const cols=['#f4b942','#e8765a','#4fb286','#5b8def'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
fs.mkdirSync(outDir,{recursive:true});
for(const c of cards){const opts=c.o.map((t,i)=>`<div class="opt"><span class="b" style="background:${cols[i]}">${'ABCD'[i]}</span><span class="t">${t}</span></div>`).join('');
const html=tpl.replace('%%Q%%',c.q).replace('%%OPTS%%',opts).replace('%%SVG%%',c.svg);
const tmp=path.join(dir,'_tmp_'+c.file+'.html');fs.writeFileSync(tmp,html);
await p.goto('file://'+tmp);await p.waitForTimeout(500);await p.screenshot({path:path.join(outDir,c.file+'.png')});fs.unlinkSync(tmp);
if(c.ans){const i=c.correct;const h2=tplA.replace('%%SVG%%',c.svg).replace('%%LET%%','ABCD'[i]).replace('%%COL%%',cols[i]).replace('%%ANS%%',c.o[i]).replace('%%EXP%%',c.exp).replace('%%SRC%%',c.src||'');const t2=path.join(dir,'_tmpa_'+c.file+'.html');fs.writeFileSync(t2,h2);await p.goto('file://'+t2);await p.waitForTimeout(500);await p.screenshot({path:path.join(outDir,c.file+'-a.png')});fs.unlinkSync(t2);}}
await b.close()})();
