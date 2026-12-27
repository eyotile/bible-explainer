const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1350}, deviceScaleFactor:1});
 for (let i=1;i<=7;i++) { await p.goto('file://'+__dirname+'/slide'+i+'.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
   await p.screenshot({path:__dirname+'/../out/slide'+i+'.png'}); }
 await b.close(); })();
