// Daily CA carousel: cover + 5 slides x 2 questions (10 Q&A). Usage:
//   NODE_PATH=$(npm root -g) node render_ca10.js data.json OUTDIR
// data.json: {"file":"2026-12-21-ca10","day":"21","month":"ഡിസംബർ","mon":"DEC",
//  "cover":["🏆","📜","✈️"],
//  "items":[{"ico":"🎬","q":"...?","a":"answer","e":"1-2 short Malayalam lines"} x10]}
// Output: <file>-0.png (cover), <file>-1.png ... <file>-5.png  (1080x1350)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,jsonPath,outDir]=process.argv;const d=JSON.parse(fs.readFileSync(jsonPath,'utf8'));
const dir=__dirname;
const F=`@font-face{font-family:M;src:url(file://${dir}/fonts/NSM-800.ttf);font-weight:800}
@font-face{font-family:L;src:url(file://${dir}/fonts/NS-800.ttf);font-weight:800}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;font-family:L,M,'Noto Color Emoji',sans-serif;font-weight:800;position:relative;overflow:hidden;background:radial-gradient(ellipse at 50% 10%,#2f5b94 0%,#142a4c 48%,#070f1e 100%);color:#fff}`;
const cover=`<!doctype html><html><head><meta charset="utf-8"><style>${F}
.pill{position:absolute;top:56px;left:60px;height:62px;padding:0 34px;border-radius:31px;background:#fff;color:#14233d;font-size:28px;display:flex;align-items:center}
.sub{position:absolute;left:70px;top:210px;font-size:30px;letter-spacing:8px;color:#9fc3ee}
.t1{position:absolute;left:66px;top:262px;font-size:112px;line-height:1.18;color:#fff}
.t2{position:absolute;left:66px;top:392px;font-size:112px;line-height:1.18;color:#f4c542}
.t3{position:absolute;left:66px;top:522px;font-size:112px;line-height:1.18;color:#f4c542}
.bar{position:absolute;left:70px;top:690px;width:470px;height:8px;border-radius:4px;background:linear-gradient(90deg,#f4c542,rgba(244,197,66,0))}
.date{position:absolute;left:66px;top:740px;height:100px;display:flex;border-radius:14px;overflow:hidden;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.date .m{background:#d9304f;padding:0 36px;font-size:46px;display:flex;align-items:center}
.date .n{background:#fff;color:#14233d;padding:0 36px;font-size:58px;display:flex;align-items:center}
.cards{position:absolute;left:0;right:0;top:900px;height:330px}
.c{position:absolute;width:290px;height:290px;border-radius:34px;background:#cfe3fb;border:8px solid #fff;display:flex;align-items:center;justify-content:center;font-size:140px;box-shadow:0 14px 30px rgba(0,0,0,.45)}
.sw{position:absolute;right:60px;bottom:48px;font-size:28px;letter-spacing:5px;color:#fff;display:flex;align-items:center;gap:14px}
.sw span{width:56px;height:56px;border-radius:50%;background:#f4c542;color:#14233d;display:flex;align-items:center;justify-content:center;font-size:34px;letter-spacing:0}
.big{position:absolute;right:-30px;top:270px;font-size:600px;color:rgba(255,255,255,.06)}
</style></head><body>
<div class="big">${d.day}</div>
<div class="pill">SRJ EDU APP</div><div class="sub">DAILY CURRENT AFFAIRS</div>
<div class="t1">ഡെയ്‌ലി</div><div class="t2">കറന്റ്</div><div class="t3">അഫയേഴ്സ്</div><div class="bar"></div>
<div class="date"><div class="m">${d.month}</div><div class="n">${d.day}</div></div>
<div class="cards"><div class="c" style="left:40px;top:20px;transform:rotate(-6deg)">${d.cover[0]}</div><div class="c" style="left:395px;top:0;background:#ffe9c9">${d.cover[1]}</div><div class="c" style="left:750px;top:20px;transform:rotate(6deg);background:#d8f3e5">${d.cover[2]}</div></div>
<div class="sw">SWIPE <span>»</span></div></body></html>`;
const cols=[['#e8f1fd','#2f6fd6','#2f6fd6'],['#fdeaf0','#d9304f','#d9304f']];
function card(it,n,k,top){const [bg,bd,nb]=cols[k];
return `<div class="card" style="top:${top}px;background:${bg};border-color:${bd}"><div class="top"><span class="nb" style="background:${nb}">${String(n).padStart(2,'0')}</span><span class="ic">${it.ico}</span></div><div class="q">${it.q}</div><div class="a">➜ ${it.a}</div><div class="e">• ${it.e}</div></div>`}
function slide(i){const a=d.items[2*i],b=d.items[2*i+1];
return `<!doctype html><html><head><meta charset="utf-8"><style>${F}
.hd{position:absolute;left:0;right:0;top:0;height:210px;background:linear-gradient(180deg,#1d5aa8,#2b7bd0);border-radius:0 0 50% 50%/0 0 40px 40px}
.h1{position:absolute;left:50px;top:42px;font-size:24px;letter-spacing:5px;color:#cfe3fb}
.h2{position:absolute;left:50px;top:84px;font-size:56px;color:#fff}.h2 b{color:#f4c542;font-weight:800}
.cal{position:absolute;right:46px;top:34px;width:140px;height:140px;border-radius:20px;background:#fff;color:#14233d;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.35);overflow:hidden}
.cal .mm{background:#1d5aa8;color:#fff;font-size:28px;height:48px;line-height:48px}.cal .dd{font-size:70px;line-height:88px}
.pg{position:absolute;left:46px;top:236px;height:52px;padding:0 26px;border-radius:26px;background:#fff;color:#14233d;font-size:28px;display:flex;align-items:center;border:3px solid #2f6fd6}
.pg i{font-style:normal;color:#9fc3ee;margin-left:12px;font-size:26px}
.card{position:absolute;left:40px;right:40px;height:454px;border-radius:30px;border:3px solid;padding:22px 34px;color:#14233d}
.top{display:flex;align-items:center;justify-content:space-between;height:56px}
.nb{min-width:64px;height:48px;border-radius:24px;color:#fff;font-size:26px;display:flex;align-items:center;justify-content:center;padding:0 14px}
.ic{font-size:44px}
.q{font-size:35px;line-height:1.45;margin-top:8px}
.a{margin-top:16px;background:#fff;border:2px solid #f0c4cf;border-radius:16px;padding:12px 24px;font-size:35px;line-height:1.35;color:#c4122f}
.e{margin-top:14px;font-size:28px;line-height:1.5;color:#2c3e66}
.ft{position:absolute;left:46px;bottom:34px;font-size:26px;color:#9fc3ee}
.nx{position:absolute;right:46px;bottom:26px;font-size:28px;color:#fff;display:flex;align-items:center;gap:12px}
.nx span{width:54px;height:54px;border-radius:50%;background:#f4c542;color:#14233d;display:flex;align-items:center;justify-content:center;font-size:32px}
</style></head><body>
<div class="hd"></div><div class="h1">SRJ EDU APP</div><div class="h2">Daily <b>Current Affairs</b></div>
<div class="cal"><div class="mm">${d.mon}</div><div class="dd">${d.day}</div></div>
<div class="pg">${String(2*i+1).padStart(2,'0')} · ${String(2*i+2).padStart(2,'0')}<i>/ 10</i></div>
</body></html>`}
function slideHtml(i){const a=d.items[2*i],b=d.items[2*i+1];
return slide(i).replace('</body></html>',card(a,2*i+1,0,304)+card(b,2*i+2,1,774)+`<div class="ft">Follow @srj_edu_app</div><div class="nx">${i<4?'അടുത്തത്':'ഷെയർ ചെയ്യൂ'} <span>»</span></div></body></html>`)}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
fs.mkdirSync(outDir,{recursive:true});
const pages=[cover,...[0,1,2,3,4].map(slideHtml)];
for(let k=0;k<pages.length;k++){const tmp=path.join(dir,'_tmp_ca10_'+k+'.html');fs.writeFileSync(tmp,pages[k]);
await p.goto('file://'+tmp);await p.waitForTimeout(600);await p.screenshot({path:path.join(outDir,`${d.file}-${k}.png`)});fs.unlinkSync(tmp);}
await b.close()})();
