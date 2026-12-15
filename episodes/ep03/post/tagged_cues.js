/* Re-renders the subtitle PNGs that carry a "tag" (e.g. "Theo · voice message"): a small letter-spaced tag line
   above the italic line, same font, stroke and shadow as the dating-story-post-production subtitles, same bottom edge. */
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const [A, work] = [process.argv[2], process.argv[3]];
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (file, fam, w, st) => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(path.join(A, 'fonts', file))}) format('woff2');font-weight:${w};font-style:${st}}`;
const css = [font('satoshi-400.woff2', 'Satoshi', '400', 'normal'), font('satoshi-500.woff2', 'Satoshi', '500', 'normal'),
  '*{margin:0;padding:0;box-sizing:border-box} html,body{background:transparent} body{width:720px;height:1280px;position:relative;overflow:hidden}'].join('\n');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const shadow = 'text-shadow:0 0 4px rgba(15,10,8,.85),0 0 10px rgba(15,10,8,.7),0 2px 18px rgba(15,10,8,.55),0 0 28px rgba(15,10,8,.35)';
(async () => {
  const cues = JSON.parse(fs.readFileSync(path.join(work, 'cues.json'), 'utf8'));
  const tl = JSON.parse(fs.readFileSync(path.join(work, 'timeline.json'), 'utf8')); const scale = tl.width / 720;
  const b = await chromium.launch();
  for (const [i, c] of cues.entries()) {
    if (!c.tag) continue;
    const pg = await b.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: scale });
    await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
<div style="position:absolute;left:50%;bottom:${1280 - 945}px;transform:translateX(-50%);width:max-content;max-width:540px;text-align:center">
 <div style="font:500 16px/1.2 'Satoshi';letter-spacing:.22em;padding-left:.22em;text-transform:uppercase;color:rgba(255,255,255,.92);margin-bottom:7px;-webkit-text-stroke:2px rgba(20,14,10,.45);paint-order:stroke fill;${shadow}">${esc(c.tag)}</div>
 <div style="text-wrap:balance;font:italic 500 35px/1.24 'Satoshi';color:#fff;letter-spacing:.005em;-webkit-text-stroke:3px rgba(20,14,10,.55);paint-order:stroke fill;${shadow}">${esc(c.text)}</div>
</div></body></html>`, { waitUntil: 'load' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(work, 'overlays', `cue_${i}.png`), omitBackground: true }); await pg.close();
    console.log('tagged', i, c.tag, '|', c.text);
  }
  await b.close();
})();
