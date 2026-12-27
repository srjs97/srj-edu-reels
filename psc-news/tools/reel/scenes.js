const {chromium}=require('playwright');const fs=require('fs');
const F=(k,v,hi)=>`<div class="f${hi?' hi':''}"><div class="k">${k}</div><div class="v">${v}</div></div>`;
const f1=F('വിജ്ഞാപനങ്ങൾ','28 എണ്ണം (Cat.No.193–220/2026)'),f2=F('അവസാന തീയതി','30 ഡിസംബർ 2026 (ബുധൻ)',1),f3=F('എങ്ങനെ','keralapsc.gov.in പ്രൊഫൈൽ വഴി ഓൺലൈൻ');
const S=[
{ico:'⏰',h:'ഇനി <em>3 ദിവസം</em> മാത്രം!',sub:'28 PSC വിജ്ഞാപനങ്ങൾ — നിങ്ങൾ അപേക്ഷിച്ചോ?',f:''},
{ico:'📢',h:'ഇന്ന് ശ്രദ്ധിക്കൂ',f:f1},
{ico:'⏰',h:'ഇന്ന് ശ്രദ്ധിക്കൂ',f:f1+f2},
{ico:'💻',h:'ഇന്ന് ശ്രദ്ധിക്കൂ',f:f1+f2+f3},
{ico:'🔗',h:'ഷെയർ ചെയ്യൂ,<br><em>കൂട്ടുകാർക്ക്</em> ഉപകാരപ്പെടും',sub:'നിങ്ങൾ അപേക്ഷിച്ചോ? കമന്റ് ചെയ്യൂ 👇',f:'<div class="src">Source: keralapsc.gov.in (ഔദ്യോഗികം)</div>'}];
const css=`@font-face{font-family:B;src:url(baloochettan2.ttf)}@font-face{font-family:A;src:url(anekmalayalam.ttf)}
body{margin:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 20% 10%,#3a1f7a 0,#0b1030 45%,#05060f 100%);font-family:A,B;color:#fff;position:relative;overflow:hidden;text-align:center}
.pill{position:absolute;top:150px;left:50%;transform:translateX(-50%);background:#ffffff18;border:2px solid #ffffff30;border-radius:60px;padding:14px 34px;font:700 38px serif;display:flex;gap:16px;align-items:center}.pill img{width:64px;height:64px;border-radius:50%}
.ring{position:absolute;top:290px;left:50%;transform:translateX(-50%);width:260px;height:260px;border-radius:50%;border:5px solid #f4b942;background:#14233d;box-shadow:0 0 70px #f4b94266;font-size:140px;line-height:250px}
h1{position:absolute;top:620px;width:100%;margin:0;font:800 92px/1.35 B;text-shadow:0 6px 24px #000a}em{color:#f4b942;font-style:normal}
.sub{position:absolute;top:900px;width:880px;left:100px;font:700 58px/1.45 A}
.fw{position:absolute;top:860px;left:70px;width:940px}.f{background:#ffffff1c;border:2px solid #ffffff33;border-radius:30px;padding:30px 40px;margin-bottom:34px;text-align:left}
.f.hi{background:#f4b942;color:#14233d}.k{font:600 40px A}.v{font:800 56px/1.35 A}
.src{margin-top:60px;font:700 46px A;color:#f4b942}
.foot{position:absolute;bottom:170px;width:100%;font:700 42px A;color:#f4b942}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=0;i<S.length;i++){const s=S[i];
const html=`<html><style>${css}</style><body><div class="pill"><img src="srj-logo.jpg">SRJ EDU APP</div><div class="ring">${s.ico}</div><h1>${s.h}</h1>${s.sub?`<div class="sub" style="top:${i==4?1130:900}px">${s.sub}</div>`:''}${s.f?`<div class="fw" style="top:${i==4?1330:860}px">${s.f}</div>`:''}<div class="foot">Kerala PSC | SRJ EDU APP</div></body></html>`;
fs.writeFileSync('p.html',html);await p.goto('file:///tmp/w/p.html');await p.waitForTimeout(500);await p.screenshot({path:`s/s${i}.png`});}
await b.close()})();
