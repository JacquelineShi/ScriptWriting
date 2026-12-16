#!/usr/bin/env node
/* Renders every piece of text and both stills for an episode, with the series fonts.

   node render.js overlays <episode.json> --work <dir>   subtitles, opening title and labels, as transparent PNGs at the video's size
   node render.js endcard  <episode.json> --work <dir>   the end card (1080x1920) and a video-sized copy for the film
   node render.js cover    <episode.json> --work <dir>   the cover image (1080x1920)

   Needs Node with Playwright and Chromium. Everything is embedded in the page, so it runs from any folder. */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ASSETS = path.resolve(__dirname, '../assets');
const b64 = (f) => fs.readFileSync(f).toString('base64');
const mime = (f) => ({ '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp' }[path.extname(f).toLowerCase()] || 'image/png');
const uri = (f) => `data:${mime(f)};base64,${b64(f)}`;
const font = (file, family, weight, style) =>
  `@font-face{font-family:'${family}';src:url(data:font/woff2;base64,${b64(path.join(ASSETS, 'fonts', file))}) format('woff2');font-weight:${weight};font-style:${style}}`;
const BASE_CSS = [
  font('playfair-display-latin.woff2', 'Playfair Display', '400 900', 'normal'),
  font('playfair-display-latin-italic.woff2', 'Playfair Display', '400 900', 'italic'),
  font('satoshi-400.woff2', 'Satoshi', '400', 'normal'),
  font('satoshi-500.woff2', 'Satoshi', '500', 'normal'),
  '*{margin:0;padding:0;box-sizing:border-box} html,body{background:transparent}',
  '.c{position:absolute;left:0;text-align:center;white-space:nowrap}',
].join('\n');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

const [mode, episodePath] = process.argv.slice(2);
const work = process.argv[process.argv.indexOf('--work') + 1];
if (!mode || !episodePath || !work) { console.error('usage: node render.js overlays|endcard|cover <episode.json> --work <dir>'); process.exit(1); }
const ep = JSON.parse(fs.readFileSync(episodePath, 'utf8'));
const epDir = path.dirname(path.resolve(episodePath));
const tag = 'EP' + String(ep.episode).padStart(2, '0');
// "series" and "cta" in episode.json select the series; the defaults are Love & Other Uncertainties.
const seriesName = ep.series || 'LOVE & OTHER UNCERTAINTIES';
const seriesLabel = `${esc(seriesName)} · EP. ${String(ep.episode).padStart(2, '0')}`;
const DEFAULT_CTA = 'follow for more stories of love and its uncertainties';
const cta = ep.cta || DEFAULT_CTA;
const [line1, line2] = ep.title;

// Shrinks both title lines together if either is wider than the space available, so long titles still fit.
const FIT = `(maxW) => { const els=[...document.querySelectorAll('.tl')]; if(!els.length) return 1;
  const w=Math.max(...els.map(e=>e.getBoundingClientRect().width)); if(w<=maxW) return 1; const k=maxW/w;
  const lines=[...document.querySelectorAll('.tline')];
  lines.forEach(e=>{e.style.fontSize=(parseFloat(getComputedStyle(e).fontSize)*k)+'px'});
  if(lines.length===2){ const t1=parseFloat(lines[0].style.top), t2=parseFloat(lines[1].style.top); lines[1].style.top=(t1+(t2-t1)*k)+'px'; }
  return k; }`;

async function shot(browser, { width, height, scale, html, out, transparent, fitMax }) {
  const pg = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale || 1 });
  await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${BASE_CSS}
body{width:${width}px;height:${height}px;position:relative;overflow:hidden} .c{width:${width}px}</style></head><body>${html}</body></html>`, { waitUntil: 'load' });
  await pg.evaluate(() => document.fonts.ready);
  if (fitMax) { const k = await pg.evaluate(`(${FIT})(${fitMax})`); if (k < 1) console.log(`  title shrunk to ${(k * 100).toFixed(0)}% to fit`); }
  fs.mkdirSync(path.dirname(out), { recursive: true });
  await pg.screenshot({ path: out, omitBackground: !!transparent });
  await pg.close();
  console.log('wrote', out);
}

// Title block shared by the cover and the end card (1080 wide): series label, dark first line, pink italic second line.
const stillTitle = (labelTop, l1Top, l2Top, size) => `
<div class="c" style="top:${labelTop}px;font:500 29px/1.2 'Satoshi';letter-spacing:.29em;padding-left:.29em;color:#ce6c8e">${seriesLabel}</div>
<div class="c tline" style="top:${l1Top}px;font:500 ${size}px/1.2 'Playfair Display';letter-spacing:-.01em;color:#1e293b"><span class="tl">${esc(line1)}</span></div>
<div class="c tline" style="top:${l2Top}px;font:italic 400 ${size}px/1.2 'Playfair Display';letter-spacing:-.01em"><span class="tl" style="background:linear-gradient(90deg,#f08fb1 0%,#f7adc6 45%,#ee8db0 100%);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 12px 14px">${esc(line2)}</span></div>`;

(async () => {
  const browser = await chromium.launch();

  if (mode === 'overlays') {
    // Designed on a 720x1280 canvas and rendered at the video's real size.
    const tl = JSON.parse(fs.readFileSync(path.join(work, 'timeline.json'), 'utf8'));
    const scale = tl.width / 720; const dir = path.join(work, 'overlays');
    const base = { width: 720, height: 1280, scale, transparent: true };
    const soft = `filter:drop-shadow(0 0 2px rgba(15,10,8,.75)) drop-shadow(0 1px 6px rgba(15,10,8,.6)) drop-shadow(0 2px 18px rgba(15,10,8,.45))`;
    // Opening title: sits above the subtitle line, so the first spoken line can show under it.
    await shot(browser, { ...base, fitMax: 620, out: path.join(dir, 'title.png'), html: `<div style="${soft}">
<div class="c" style="top:672px;font:500 19px/1.2 'Satoshi';letter-spacing:.29em;padding-left:.29em;color:rgba(255,255,255,.95)">${seriesLabel}</div>
<div class="c tline" style="top:692px;font:500 56px/1.2 'Playfair Display';letter-spacing:-.01em;color:#fff"><span class="tl">${esc(line1)}</span></div>
<div class="c tline" style="top:754px;font:italic 400 56px/1.2 'Playfair Display';letter-spacing:-.01em"><span class="tl" style="background:linear-gradient(90deg,#ff9dbd 0%,#ffc6d9 45%,#ff99ba 100%);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 10px 12px">${esc(line2)}</span></div></div>` });
    // Optional on-screen labels (a month, a place, "Three weeks later"): white Playfair at the top, like the title.
    for (const [i, lb] of (ep.labels || []).entries()) {
      await shot(browser, { ...base, out: path.join(dir, `label_${i}.png`), html: `<div style="${soft}">
<div class="c" style="top:214px;font:500 40px/1.2 'Playfair Display';letter-spacing:-.005em;color:#fff">${esc(lb.text)}</div></div>` });
    }
    // Subtitles: white Satoshi with a dark edge so they stay readable on white tablecloths and bedsheets.
    // "inner": true sets the line in italics (inner voice, a voice heard through a phone, a sound or action caption).
    // "tag" adds a small letter-spaced line above it ("Theo · voice message"); the subtitle's bottom edge stays at 945.
    const cuesFile = path.join(work, 'cues.json');
    const cues = fs.existsSync(cuesFile) ? JSON.parse(fs.readFileSync(cuesFile, 'utf8')) : [];
    for (const [i, c] of cues.entries()) {
      const tag = c.tag ? `<div style="font:500 16px/1.2 'Satoshi';font-style:normal;letter-spacing:.22em;padding-left:.22em;text-transform:uppercase;color:rgba(255,255,255,.92);margin-bottom:7px;-webkit-text-stroke:2px rgba(20,14,10,.45);paint-order:stroke fill">${esc(c.tag)}</div>` : '';
      await shot(browser, { ...base, out: path.join(dir, `cue_${i}.png`), html: `
<div style="position:absolute;left:50%;bottom:${1280 - 945}px;transform:translateX(-50%);width:max-content;max-width:540px;text-align:center;
text-shadow:0 0 4px rgba(15,10,8,.85),0 0 10px rgba(15,10,8,.7),0 2px 18px rgba(15,10,8,.55),0 0 28px rgba(15,10,8,.35)">${tag}<div style="text-wrap:balance;
font:500 35px/1.24 'Satoshi';color:#fff;${c.inner ? 'font-style:italic;' : ''}letter-spacing:.005em;-webkit-text-stroke:3px rgba(20,14,10,.55);paint-order:stroke fill">${esc(c.text)}</div></div>` });
    }
  }

  if (mode === 'endcard') {
    // end_card_template.png holds the background, hearts, logo, divider and the Love & Other Uncertainties line.
    // Any other CTA goes on end_card_blank.png (the same card with that line painted out), set in the same type.
    const own = cta === DEFAULT_CTA;
    const bg = path.join(ASSETS, own ? 'end_card_template.png' : 'end_card_blank.png');
    const ctaHtml = own ? '' : `<div class="c" style="top:1446px;font:400 34.6px/1 'Satoshi';color:#6a7182;white-space:nowrap">${esc(cta)}</div>`;
    const html = `<img src="${uri(bg)}" style="position:absolute;left:0;top:0;width:1080px;height:1920px">` + ctaHtml + stillTitle(1073, 1124, 1206, 76);
    await shot(browser, { width: 1080, height: 1920, html, fitMax: 940, out: path.join(work, 'out', `${tag}_end_card.png`) });
    const tlFile = path.join(work, 'timeline.json');
    const vw = fs.existsSync(tlFile) ? JSON.parse(fs.readFileSync(tlFile, 'utf8')).width : 720;
    await shot(browser, { width: 1080, height: 1920, scale: vw / 1080, html, fitMax: 940, out: path.join(work, 'overlays', 'endcard.png') });
  }

  if (mode === 'cover') {
    const cv = Object.assign({ zoom: 1.2, x: 0, y: 0, top_scrim: 0 }, ep.cover || {});
    if (!cv.art) { console.error('episode.json needs cover.art (the picture to use)'); process.exit(1); }
    const art = path.isAbsolute(cv.art) ? cv.art : path.join(epDir, cv.art);
    const lw = 196;
    const html = `
<div style="position:absolute;inset:0;background:linear-gradient(180deg,#fef5f8 0,#fef5f8 1400px,#fef1f8 1750px,#fbeff5 1920px)"></div>
<img src="${uri(art)}" style="position:absolute;left:${cv.x}px;top:${cv.y}px;width:${1080 * cv.zoom}px;height:auto">
${cv.top_scrim ? `<div style="position:absolute;left:0;top:0;width:1080px;height:260px;background:linear-gradient(180deg,rgba(45,28,18,${cv.top_scrim}) 0%,rgba(45,28,18,${cv.top_scrim * 0.55}) 45%,rgba(45,28,18,0) 100%)"></div>` : ''}
<div style="position:absolute;left:0;top:1180px;width:1080px;height:210px;background:linear-gradient(180deg,rgba(254,245,248,0) 0%,rgba(254,245,248,.18) 30%,rgba(254,245,248,.62) 62%,rgba(254,245,248,.93) 86%,#fef5f8 100%)"></div>
<div style="position:absolute;left:0;top:1390px;width:1080px;height:530px;background:linear-gradient(180deg,#fef5f8 0,#fef5f8 10px,#fef1f8 360px,#fbeff5 530px)"></div>
<div class="c" style="top:64px;font:500 27px/1.2 'Satoshi';letter-spacing:.352em;padding-left:.352em;color:#fff">BONDARY ORIGINALS</div>
${stillTitle(1368, 1409, 1504, 90)}
<div style="position:absolute;top:1699px;left:50%;width:${lw}px;transform:translateX(-50%)"><img src="${uri(path.join(ASSETS, 'bondary-logo.png'))}" style="width:${lw * 730 / 647}px;margin-left:${-lw * 44 / 647}px;margin-top:${-lw * 34 / 647}px;display:block"></div>`;
    await shot(browser, { width: 1080, height: 1920, html, fitMax: 960, out: path.join(work, 'out', `${tag}_cover.png`) });
  }

  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
