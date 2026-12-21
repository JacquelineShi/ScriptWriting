// Dating, Explained. end card text layer (transparent 1080x1920). Matched to the EP01 card.
// node endcard.js params.json text.png, then composite over the EP01 card with the text bands cleared.
// usage: node card.js params.json out.png   (text layer only, transparent)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const F = '/home/user/ScriptWriting/.claude/skills/dating-story-post-production/assets/fonts/';
const p = JSON.parse(fs.readFileSync(process.argv[2]));
const u = f => 'data:font/woff2;base64,' + fs.readFileSync(F + f).toString('base64');
const html = `<html><head><style>
@font-face{font-family:PD;src:url(${u('playfair-display-latin.woff2')});font-style:normal;font-weight:400 900}
@font-face{font-family:PD;src:url(${u('playfair-display-latin-italic.woff2')});font-style:italic;font-weight:400 900}
@font-face{font-family:Sat;src:url(${u('satoshi-400.woff2')});font-weight:400}
@font-face{font-family:Sat;src:url(${u('satoshi-500.woff2')});font-weight:500}
html,body{margin:0;background:transparent;width:1080px;height:1920px;position:relative;overflow:hidden}
.c{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap}
</style></head><body>
<div class=c id=label style="top:${p.labelTop}px;font:500 ${p.labelSize}px/1 Sat;letter-spacing:${p.labelLS}em;color:#8f74c9">${p.label}</div>
<div class=c id=head style="top:${p.headTop}px;font:italic ${p.headW} ${p.headSize}px/1 PD;letter-spacing:${p.headLS}em;color:#1e293b">${p.head}</div>
<div class=c id=syll style="top:${p.syllTop}px;font:400 ${p.syllSize}px/1 Sat;color:#6a7182">${p.syll}<span style="display:inline-block;width:${p.nounGap}px"></span><span style="font:italic 400 ${p.nounSize}px/1 PD;color:#8f74c9">noun</span></div>
${p.def.map((l,i)=>`<div class=c style="top:${p.defTop+i*p.defLead}px;font:italic 400 ${p.defSize}px/1.2 PD"><span style="background:linear-gradient(90deg,#7a58c2,#9277d0);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 8px 14px">${l}</span></div>`).join('')}
</body></html>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await pg.setContent(html);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:process.argv[3],omitBackground:true});await b.close();})();
