const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const A = process.argv[2], bgFile = process.argv[3], text = process.argv[4], out = process.argv[5], top = parseFloat(process.argv[6] || '1446');
const b64 = f => fs.readFileSync(f).toString('base64');
const css = `@font-face{font-family:'Satoshi';src:url(data:font/woff2;base64,${b64(path.join(A,'fonts','satoshi-400.woff2'))}) format('woff2');font-weight:400}
*{margin:0;padding:0} body{width:1080px;height:1920px;position:relative;overflow:hidden}`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
<img src="data:image/png;base64,${b64(bgFile)}" style="position:absolute;left:0;top:0;width:1080px;height:1920px">
<span id="m" style="position:absolute;left:-5000px;top:0;font:400 34px/1 'Satoshi';white-space:nowrap">follow for more thoughts on love and dating</span>
<div id="t" style="position:absolute;left:0;width:1080px;text-align:center;top:${top}px;white-space:nowrap;color:#6a7182"></div></body></html>`);
  await pg.evaluate(() => document.fonts.ready);
  const w34 = await pg.evaluate(() => document.getElementById('m').getBoundingClientRect().width);
  const size = 34 * 662 / w34;
  await pg.evaluate(([t, s]) => { const e = document.getElementById('t'); e.textContent = t; e.style.font = `400 ${s}px/1 'Satoshi'`; }, [text, size]);
  console.log(JSON.stringify({ old_width_at_34: w34, font_px: +size.toFixed(2) }));
  await pg.screenshot({ path: out }); await b.close();
})();
