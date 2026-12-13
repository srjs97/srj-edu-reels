// Usage: node psc-polls/tools/engage.js posts.json OUTDIR -> posts.json: [{"file":"2026-12-09-wrong","label":"WHICH ONE IS WRONG?","q":"..","o":[4 options]}]  (same look as PSC polls; label in the gold pill; "ico" = ONE topic emoji shown big in a glowing ring, ALWAYS set it)
// Same visual design as sliding-posts daily poll (Day N poll). Derived from sliding-posts/tools/render.js.
// post.json: {"day":5,"date":"2026-11-30","tag":"INDIAN GEOGRAPHY","slides":[{"t":"fact text with *gold* words","k":"English key point"} x10],
//             "poll":{"q":"..","o":[4 options]}}   Output: OUTDIR/<date>-s01..s10.png + <date>-poll.png (1080x1350)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,jsonPath,outDir]=process.argv;const POLLS=JSON.parse(fs.readFileSync(jsonPath,'utf8'));const P={tag:'KERALA PSC'};
const fonts=path.resolve(__dirname,'../../current-affairs/tools/fonts');
const cols=['#f4b942','#e8765a','#4fb286','#5b8def'];
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const hl=s=>esc(s).replace(/\*(.+?)\*/g,'<span style="color:#f4b942">$1</span>');
const css=`@font-face{font-family:M;src:url(file://${fonts}/NSM-800.ttf);font-weight:800}
@font-face{font-family:L;src:url(file://${fonts}/NS-800.ttf);font-weight:800}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;font-family:L,M,sans-serif;font-weight:800;position:relative;overflow:hidden;color:#fff;background:linear-gradient(180deg,#2a3f7a 0%,#1a2a5e 28%,#0e1a42 55%,#070d26 100%)}
.pill{position:absolute;top:40px;height:68px;border-radius:34px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#14233d;padding:0 36px}
.p1{left:48px;background:#fff}.p2{right:48px;background:#f4b942}
svg.il{position:absolute;left:0;top:90px;width:1080px;height:420px}
.day{position:absolute;left:50%;transform:translateX(-50%);top:484px;height:56px;padding:0 30px;border-radius:28px;background:#f4b942;color:#14233d;font-size:28px;display:flex;align-items:center;z-index:3;white-space:nowrap}
.box{position:absolute;left:48px;right:48px;top:512px;height:486px;border-radius:34px;background:#2a1936;border:3px solid #e9b44c;display:flex;align-items:center;justify-content:center;text-align:center;padding:60px 44px 30px;font-size:50px;line-height:1.55}
.key{position:absolute;left:48px;right:48px;top:1030px;height:96px;border-radius:48px;background:#fff;color:#14233d;display:flex;align-items:center;justify-content:center;font-size:42px;padding:0 30px;text-align:center}
.f1{position:absolute;left:0;right:0;top:1176px;text-align:center;color:#f4b942;font-size:50px}
.f2{position:absolute;left:0;right:0;top:1252px;text-align:center;color:#fff;font-size:28px}
.pq{top:512px;height:280px;font-size:46px;padding:48px 44px 16px}
.opts{position:absolute;left:48px;right:48px;top:812px}
.opt{height:80px;border-radius:40px;background:#fff;margin-bottom:14px;display:flex;align-items:center;padding-left:10px;color:#14233d;font-size:40px}
.b{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#14233d;font-size:34px;margin-right:30px}`;
const ill=`<g><defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f4b942" stop-opacity=".35"/><stop offset="1" stop-color="#f4b942" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="540" cy="250" rx="300" ry="170" fill="url(#g)"/>
<path d="M0 400 Q540 300 1080 400 L1080 420 L0 420Z" fill="#0b1536"/><path d="M0 400 Q540 300 1080 400" fill="none" stroke="#e9b44c" stroke-width="3" opacity=".8"/>
<g stroke="#e9b44c" stroke-width="7" fill="none"><circle cx="215" cy="250" r="72"/><ellipse cx="215" cy="250" rx="34" ry="72"/><line x1="143" y1="250" x2="287" y2="250"/><path d="M155 212 Q215 232 275 212M155 288 Q215 268 275 288"/></g>
<rect x="340" y="140" width="220" height="190" fill="#f3e4bf"/><ellipse cx="450" cy="140" rx="110" ry="14" fill="#e6c880"/><ellipse cx="450" cy="330" rx="110" ry="14" fill="#e6c880"/>
<g stroke="#d9a94f" stroke-width="5"><line x1="375" y1="185" x2="525" y2="185"/><line x1="375" y1="210" x2="525" y2="210"/><line x1="375" y1="235" x2="480" y2="235"/></g>
<circle cx="450" cy="270" r="22" fill="#e0614a"/><path d="M438 285 l-8 40 l20 -12 l20 12 l-8 -40z" fill="#c9503b"/>
<path d="M610 305 Q690 220 780 190 Q720 240 640 310Z" fill="#fff" opacity=".95"/>
<g fill="#f4b942"><path d="M135 120 l6 14 l14 6 l-14 6 l-6 14 l-6 -14 l-14 -6 l14 -6z"/><path d="M820 150 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4z"/><path d="M290 90 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3 l8 -3z"/></g></g>`;
const head=`<div class="pill p1">SRJ EDU APP</div><div class="pill p2">${esc(P.tag)}</div><svg class="il" viewBox="0 0 1080 420">${ill}</svg>`;
const ill2=`<g><defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f4b942" stop-opacity=".45"/><stop offset="1" stop-color="#f4b942" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="540" cy="250" rx="380" ry="190" fill="url(#g)"/>
<path d="M0 400 Q540 300 1080 400 L1080 420 L0 420Z" fill="#0b1536"/><path d="M0 400 Q540 300 1080 400" fill="none" stroke="#e9b44c" stroke-width="3" opacity=".8"/>
<circle cx="540" cy="250" r="128" fill="#16224d" stroke="#e9b44c" stroke-width="6"/><circle cx="540" cy="250" r="146" fill="none" stroke="#f4b942" stroke-width="2" opacity=".5"/>
<g fill="#f4b942"><path d="M250 150 l7 16 l16 7 l-16 7 l-7 16 l-7 -16 l-16 -7 l16 -7z"/><path d="M850 140 l5 12 l12 5 l-12 5 l-5 12 l-5 -12 l-12 -5 l12 -5z"/><path d="M780 330 l4 9 l9 4 l-9 4 l-4 9 l-4 -9 l-9 -4 l9 -4z"/><path d="M300 330 l4 9 l9 4 l-9 4 l-4 9 l-4 -9 l-9 -4 l9 -4z"/></g></g>`;
const head2=p=>`<div class="pill p1">SRJ EDU APP</div><div class="pill p2">${esc(P.tag)}</div><svg class="il" viewBox="0 0 1080 420">${ill2}</svg><div style="position:absolute;left:0;right:0;top:${90+250-100}px;height:200px;text-align:center;font-size:180px;line-height:200px;font-family:'Noto Color Emoji',sans-serif">${p.ico}</div>`;
const poll=p=>(p.ico?head2(p):head)+`<div class="day">${esc(p.label)}</div><div class="box pq"><div>${hl(p.q)}</div></div><div class="opts">${p.o.map((t,i)=>`<div class="opt"><span class="b" style="background:${cols[i]}">${'ABCD'[i]}</span><span style="${t.length>24?'font-size:33px;line-height:1.15':''}">${esc(t)}</span></div>`).join('')}</div><div class="f1" style="top:1206px;font-size:44px">നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇</div><div class="f2" style="top:1280px">ഇഷ്ടപ്പെട്ടാൽ ഷെയർ ചെയ്യൂ • SRJ EDU APP</div>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});fs.mkdirSync(outDir,{recursive:true});
 for(const p of POLLS){const out=path.join(outDir,p.file+'.png');if(fs.existsSync(out)){console.log('exists, skip',out);continue}
 await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${poll(p)}</body></html>`);await pg.waitForTimeout(400);await pg.screenshot({path:out});console.log('wrote',out)}
 await b.close()})();
