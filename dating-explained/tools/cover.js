// usage: node cover.js params.json out.png   Dating, Explained. cover, matched to the EP01 cover
const { chromium } = require('playwright'); const fs = require('fs');
const F = '/home/user/ScriptWriting/.claude/skills/dating-story-post-production/assets/fonts/';
const p = JSON.parse(fs.readFileSync(process.argv[2]));
const u = f => 'data:font/woff2;base64,' + fs.readFileSync(F + f).toString('base64');
const img = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
const stops = [[1240,0],[1260,.09],[1280,.24],[1300,.40],[1320,.53],[1340,.65],[1360,.78],[1380,.87],[1400,.96],[1420,1]];
if (!p.up && !p.noTop && p.lineTop > 1560) { console.error('Old cover layout: Instagram\'s grid cuts the last line. Use "up": 80, labelTop 1301, headTop 1350, syllTop 1490, lineTop 1538, headSize 119 (post-production skill, "Cover of Dating, Explained."). Do not copy the positions of EP01 to EP06.'); process.exit(1); }
const up = p.up || 0;   // moves the pale panel up, for Instagram's 3:4 grid crop (rows 240 to 1680 of the cover)
const fade = stops.map(([y,a])=>`rgba(246,243,252,${a}) ${y-up}px`).join(',');
const art = p.art ? `<img src="${img(p.art)}" style="position:absolute;left:${p.x||0}px;top:${p.y||0}px;width:${1080*(p.zoom||1)}px">` : `<div style="position:absolute;inset:0;background:${p.bg||'#213f86'}"></div>`;
const html = `<html><head><style>
@font-face{font-family:PD;src:url(${u('playfair-display-latin.woff2')});font-style:normal;font-weight:400 900}
@font-face{font-family:PD;src:url(${u('playfair-display-latin-italic.woff2')});font-style:italic;font-weight:400 900}
@font-face{font-family:Sat;src:url(${u('satoshi-400.woff2')});font-weight:400}
@font-face{font-family:Sat;src:url(${u('satoshi-500.woff2')});font-weight:500}
html,body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:#f6f3fc}
.l{position:absolute;left:${p.left}px;white-space:nowrap}
</style></head><body>${art}
${p.topScrim ? `<div style="position:absolute;left:0;top:0;width:1080px;height:300px;background:linear-gradient(180deg,rgba(30,41,59,${p.topScrim}),rgba(30,41,59,0))"></div>`:''}
<div style="position:absolute;left:0;top:0;width:1080px;height:${1420-up}px;background:linear-gradient(180deg,rgba(246,243,252,0) 0,${fade})"></div>
<div style="position:absolute;left:0;top:${1420-up}px;width:1080px;height:${500+up}px;background:linear-gradient(180deg,rgb(246,243,252),rgb(240,235,250))"></div>
${p.noTop ? '' : `<div style="position:absolute;left:0;width:1080px;text-align:center;top:${p.topTop}px;font:500 ${p.topSize}px/1 Sat;letter-spacing:${p.topLS}em;color:${p.topColor||'#fff'};white-space:nowrap">BONDARY ORIGINALS</div>`}
<div class=l style="top:${p.labelTop}px;font:500 ${p.labelSize}px/1 Sat;letter-spacing:.3em;color:#8f74c9">${p.label}</div>
<div class=l style="top:${p.headTop}px;font:italic 460 ${p.headSize}px/1 PD;letter-spacing:${p.headLS||0}em;word-spacing:${p.headWS||0}em;color:#1e293b">${p.head}</div>
${p.syll ? `<div class=l style="top:${p.syllTop}px;font:400 ${p.syllSize}px/1 Sat;color:#6a7182">${p.syll}<span style="display:inline-block;width:${p.nounGap}px"></span><span style="font:italic 400 ${p.nounSize}px/1 PD;color:#8f74c9">noun</span></div>` : ''}
<div class=l style="top:${p.lineTop}px;font:italic 400 ${p.lineSize}px/1.2 PD"><span style="background:linear-gradient(90deg,#7a58c2,#9277d0);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 8px 14px 0">${p.line}</span></div>
<img src="${img(require('path').join(__dirname,'bondary-logo-lavender.png'))}" style="position:absolute;left:${p.logoLeft}px;top:${p.logoTop}px;width:${p.logoW}px">
</body></html>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await pg.setContent(html);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:process.argv[3]});await b.close();})();
