// Rasterise static scene layers once (backgrounds that only move with the camera), so each video frame
// draws one image instead of hundreds of vector shapes. Input: a JSON list of {svg, out, w, h, scale, jpeg}.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: Math.ceil(j.w), height: Math.ceil(j.h) }, deviceScaleFactor: j.scale });
    await page.setContent(`<html><body style="margin:0;background:transparent">${j.svg}</body></html>`);
    await page.screenshot({ path: j.out, type: j.jpeg ? 'jpeg' : 'png', quality: j.jpeg ? 90 : undefined, omitBackground: !j.jpeg });
    await page.close();
  }
  await browser.close();
  console.log(`baked ${jobs.length}`);
})();
