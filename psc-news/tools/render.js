// Usage: node psc-news/tools/render.js news.json psc-news/images   (needs playwright; Chromium is preinstalled)
// news.json: {"file":"2026-12-01-psc-news","tag":"ഷോർട്ട് ലിസ്റ്റ്","date":"01 ഡിസംബർ 2026",
//   "head":"Malayalam headline, wrap key words in <em>..</em> for amber","sub":"1-2 short Malayalam lines",
//   "facts":[{"i":"cal|doc|pin|user|clock|alert|web","k":"label","v":"value","hi":false}],  (2-4 facts; hi:true = amber deadline row)
//   "ico":"optional emoji (default from tag)", "official":true, "src":"keralapsc.gov.in"}
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,jsonPath,outDir]=process.argv;let items=JSON.parse(fs.readFileSync(jsonPath,'utf8'));if(!Array.isArray(items))items=[items];
const dir=__dirname;const tpl=fs.readFileSync(path.join(dir,'tpl.html'),'utf8');
const C='#f4b942',S='stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"';
const I={cal:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>`,
doc:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/></svg>`,
pin:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>`,
user:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>`,
clock:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>`,
alert:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17v.5"/></svg>`,
web:`<svg viewBox="0 0 24 24" stroke="${C}" ${S}><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>`};
const TAGICO={'ഷോർട്ട് ലിസ്റ്റ്':'📋','റാങ്ക് ലിസ്റ്റ്':'🏆','നോട്ടിഫിക്കേഷൻ':'📢','അവസാന തീയതി':'⏰','പരീക്ഷാ തീയതി':'📅','അഡ്മിഷൻ ടിക്കറ്റ്':'🎫','ഉത്തരസൂചിക':'🔑','ഫലം':'🎯','പ്രധാന അറിയിപ്പ്':'❗','സർക്കാർ ജോലി':'🏛️'};
const hiIcon=s=>s.replace(new RegExp(C,'g'),'#14233d');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
fs.mkdirSync(outDir,{recursive:true});
for(const n of items){const out=path.join(outDir,n.file+'.png');
 if(fs.existsSync(out)&&!process.env.OVERWRITE){console.error('EXISTS, not overwriting: '+out);process.exitCode=1;continue}
 const facts=(n.facts||[]).map(f=>{const ic=I[f.i]||I.doc;return `<div class="f${f.hi?' hi':''}"><div class="ic">${f.hi?hiIcon(ic):ic}</div><div><div class="k">${f.k}</div><div class="v">${f.v}</div></div></div>`}).join('');
 const badge=n.official===false?'<span class="badge news">NEWS REPORT</span>':'<span class="badge">OFFICIAL</span>';
 const html=tpl.replace('%%ICO%%',n.ico||TAGICO[n.tag]||'📢').replace('%%TAG%%',n.tag).replace('%%DATE%%',n.date).replace('%%HEAD%%',n.head).replace('%%SUB%%',n.sub||'').replace('%%FACTS%%',facts).replace('%%BADGE%%',badge).replace('%%SRC%%','Source: '+(n.src||'keralapsc.gov.in'));
 const tmp=path.join(dir,'_tmp_'+n.file+'.html');fs.writeFileSync(tmp,html);
 await p.goto('file://'+tmp);await p.waitForFunction(()=>window.FITOK!==undefined);await p.waitForTimeout(300);
 const ok=await p.evaluate(()=>window.FITOK);await p.screenshot({path:out});fs.unlinkSync(tmp);
 console.log((ok?'OK  ':'OVERFLOW (shorten text!) ')+out);}
await b.close()})();
