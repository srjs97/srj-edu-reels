// Usage: node render.js post.json OUTDIR   (needs playwright; run from anywhere)
// post.json: {"day":5,"date":"2026-11-30","tag":"INDIAN GEOGRAPHY","accent":"#f4b942"(optional),"slides":[{"t":"fact text with *gold* words","k":"English key point","ico":"🌍"} x10],
//             "poll":{"q":"..","o":[4 options],"ico":"🇮🇳"}}   ico = ONE topic emoji per slide (ALWAYS set it, vary it so each slide shows its own picture)   Output: OUTDIR/<date>-s01..s10.png + <date>-poll.png (1080x1350)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [,,jsonPath,outDir]=process.argv;const P=JSON.parse(fs.readFileSync(jsonPath,'utf8'));
const fonts=path.resolve(__dirname,'../../current-affairs/tools/fonts');
const cols=['#f4b942','#e8765a','#4fb286','#5b8def'];
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const hl=s=>esc(s).replace(/\*(.+?)\*/g,'<span style="color:#f4b942">$1</span>');
const css=`@font-face{font-family:M;src:url(file://${fonts}/NSM-800.ttf);font-weight:800}
@font-face{font-family:L;src:url(file://${fonts}/NS-800.ttf);font-weight:800}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;font-family:L,M,sans-serif;font-weight:800;position:relative;overflow:hidden;color:#fff;background:radial-gradient(circle at 50% 18%,rgba(244,185,66,.22) 0,rgba(244,185,66,0) 42%),radial-gradient(circle at 12% 70%,rgba(91,141,239,.22) 0,rgba(91,141,239,0) 40%),radial-gradient(circle at 92% 88%,rgba(232,118,90,.20) 0,rgba(232,118,90,0) 38%),linear-gradient(180deg,#2d4690 0%,#1a2a5e 28%,#0e1a42 55%,#070d26 100%)}
body:before{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.10) 2px,transparent 2px);background-size:54px 54px;opacity:.55}
.pill{position:absolute;top:40px;height:68px;border-radius:34px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#14233d;padding:0 36px}
.p1{left:48px;background:#fff}.p2{right:48px;background:#f4b942}
svg.il{position:absolute;left:0;top:90px;width:1080px;height:420px}
.day{position:absolute;left:50%;transform:translateX(-50%);top:484px;height:56px;padding:0 30px;border-radius:28px;background:#f4b942;color:#14233d;font-size:28px;display:flex;align-items:center;z-index:3;white-space:nowrap}
.box{position:absolute;left:48px;right:48px;top:512px;height:486px;border-radius:34px;background:linear-gradient(160deg,#341d49,#24132f);border:4px solid #f4b942;box-shadow:0 0 36px rgba(244,185,66,.28),0 10px 30px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;text-align:center;padding:60px 44px 30px;font-size:50px;line-height:1.55;white-space:pre-line}
.key{position:absolute;left:48px;right:48px;top:1030px;height:96px;border-radius:48px;background:linear-gradient(90deg,#fff,#ffeec2);color:#14233d;box-shadow:0 6px 20px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;font-size:42px;padding:0 30px;text-align:center}
.f1{position:absolute;left:0;right:0;top:1176px;text-align:center;color:#f4b942;font-size:50px}
.f2{position:absolute;left:0;right:0;top:1252px;text-align:center;color:#fff;font-size:28px}
.pq{top:512px;height:280px;font-size:46px;padding:48px 44px 16px}
.opts{position:absolute;left:48px;right:48px;top:812px}
.opt{height:80px;border-radius:40px;background:#fff;margin-bottom:14px;display:flex;align-items:center;padding-left:10px;color:#14233d;font-size:40px}
.num{position:absolute;left:30px;top:486px;width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#ffd96b,#f08a24);color:#14233d;font-size:36px;display:flex;align-items:center;justify-content:center;z-index:4;border:4px solid #fff;box-shadow:0 6px 18px rgba(0,0,0,.45)}
.dots{position:absolute;left:0;right:0;top:118px;display:flex;justify-content:center;gap:12px}.dots i{width:14px;height:14px;border-radius:7px;background:rgba(255,255,255,.28)}.dots i.on{width:42px;background:#f4b942}
.emo{position:absolute;left:0;right:0;top:140px;height:200px;text-align:center;font-size:170px;line-height:200px;font-family:'Noto Color Emoji',sans-serif;z-index:2}
.b{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#14233d;font-size:34px;margin-right:30px}`;
const ill=`<g><defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f4b942" stop-opacity=".5"/><stop offset="1" stop-color="#f4b942" stop-opacity="0"/></radialGradient><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd96b"/><stop offset="1" stop-color="#f08a24"/></linearGradient></defs>
<ellipse cx="540" cy="250" rx="420" ry="200" fill="url(#g)"/>
<path d="M0 400 Q540 300 1080 400 L1080 420 L0 420Z" fill="#0b1536"/><path d="M0 400 Q540 300 1080 400" fill="none" stroke="#f4b942" stroke-width="3" opacity=".8"/>
<circle cx="540" cy="250" r="150" fill="#16224d" stroke="url(#rg)" stroke-width="8"/><circle cx="540" cy="250" r="172" fill="none" stroke="#f4b942" stroke-width="2.5" stroke-dasharray="4 12" opacity=".8"/><circle cx="540" cy="250" r="196" fill="none" stroke="#5b8def" stroke-width="2" opacity=".35"/>
<circle cx="712" cy="250" r="11" fill="#4fb286"/><circle cx="368" cy="250" r="9" fill="#e8765a"/><circle cx="540" cy="78" r="9" fill="#5b8def"/>
<g fill="#f4b942"><path d="M250 150 l7 16 l16 7 l-16 7 l-7 16 l-7 -16 l-16 -7 l16 -7z"/><path d="M850 140 l5 12 l12 5 l-12 5 l-5 12 l-5 -12 l-12 -5 l12 -5z"/><path d="M800 330 l4 9 l9 4 l-9 4 l-4 9 l-4 -9 l-9 -4 l9 -4z"/><path d="M280 335 l4 9 l9 4 l-9 4 l-4 9 l-4 -9 l-9 -4 l9 -4z"/><path d="M140 250 l3 7 l7 3 l-7 3 l-3 7 l-3 -7 l-7 -3 l7 -3z"/><path d="M940 250 l3 7 l7 3 l-7 3 l-3 7 l-3 -7 l-7 -3 l7 -3z"/></g></g>`;
const head=(ico,dots)=>`<div class="pill p1">SRJ EDU APP</div><div class="pill p2">${esc(P.tag)}</div>${dots||''}<svg class="il" viewBox="0 0 1080 420">${ill}</svg><div class="emo" style="top:${90+250-100}px">${ico||'📚'}</div>`;
const dotsFor=i=>'<div class="dots">'+Array.from({length:P.slides.length},(_,k)=>`<i class="${k===i?'on':''}"></i>`).join('')+'</div>';
const fact=(s,i)=>head(s.ico,dotsFor(i))+`<div class="num">${String(i+1).padStart(2,'0')}</div><div class="day">DAY ${P.day} • ${i+1}/10</div><div class="box"><div>${hl(s.t)}</div></div><div class="key">${esc(s.k)}</div><div class="f1">Save ചെയ്ത് പഠിക്കൂ</div><div class="f2">ഇഷ്ടപ്പെട്ടാൽ ഷെയർ ചെയ്യൂ • SRJ EDU APP</div>`;
const poll=p=>head(p.ico||'🗳️','')+`<div class="day">DAY ${P.day} • DAILY POLL</div><div class="box pq"><div>${hl(p.q)}</div></div><div class="opts">${p.o.map((t,i)=>`<div class="opt"><span class="b" style="background:${cols[i]}">${'ABCD'[i]}</span><span>${esc(t)}</span></div>`).join('')}</div><div class="f1" style="top:1206px;font-size:44px">ശരിയായ ഉത്തരം കമന്റ് ചെയ്യൂ</div><div class="f2" style="top:1280px">ഇഷ്ടപ്പെട്ടാൽ ഷെയർ ചെയ്യൂ • SRJ EDU APP</div>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});fs.mkdirSync(outDir,{recursive:true});
 const shots=P.slides.map((s,i)=>[`${P.date}-s${String(i+1).padStart(2,'0')}`,fact(s,i)]);
 if(P.poll)shots.push([`${P.date}-poll`,poll(P.poll)]);
 for(const [f,h] of shots){await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${h}</body></html>`);await pg.waitForTimeout(400);await pg.screenshot({path:path.join(outDir,f+'.png')});}
 await b.close()})();
