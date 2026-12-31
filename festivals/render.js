// usage: node render.js '{"big":"VISHU","ml":"വിഷു ആശംസകൾ!","sub":"...","en":"HAPPY VISHU ✨"}' out.png
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/tools/tpl.html?d='+encodeURIComponent(process.argv[2]));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:process.argv[3]});await b.close()})();
