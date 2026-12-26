#!/usr/bin/env python3
"""Left in 2026 end card: the EP06 card with its dictionary entry cleared and one line in its place. usage: endcard.py out.png"""
import base64, os, sys, tempfile, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d as G
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '../../..'); F = R + '/.claude/skills/dating-story-post-production/assets/fonts/'
a = np.asarray(Image.open(H + '/../../ep06/post/EP06_endcard.png').convert('RGB')).astype(float).copy(); y0, y1 = 505, 1150
top, bot = (G(a[s].mean(0), 25, axis=0, mode='nearest') for s in (slice(y0-8, y0), slice(y1, y1+8))); mid = G(a[826:836, :].mean(0), 25, axis=0, mode='nearest'); mid[440:640] = mid[430:440].mean(0) * .5 + mid[640:650].mean(0) * .5
for y in range(y0, y1):
    k = (y - y0) / (y1 - y0); a[y] = top*(1-2*k) + mid*2*k if k < .5 else mid*(2-2*k) + bot*(2*k-1)
b = G(a[y0-20:y1+20], 18, axis=0, mode='nearest'); a[y0:y1] = b[20:-20] + np.random.default_rng(6).uniform(-.5, .5, (y1-y0, a.shape[1], 1))
u = lambda f: 'data:font/woff2;base64,' + base64.b64encode(open(F + f, 'rb').read()).decode()
html = f"""<style>@font-face{{font-family:PD;src:url({u('playfair-display-latin-italic.woff2')});font-style:italic;font-weight:400 900}}@font-face{{font-family:Sat;src:url({u('satoshi-500.woff2')});font-weight:500}}
body{{margin:0;width:1080px;height:1920px;position:relative}}div{{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap}}</style>
<div style="top:700px;font:500 28.8px/1 Sat;letter-spacing:.3em;text-indent:.3em;color:#8f74c9">DATING, EXPLAINED.</div><div style="top:778px;font:italic 460 116px/1.2 PD;color:#1e293b">Happy New Year.</div>"""
t = tempfile.mktemp('.png')
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = br.new_page(viewport={'width':1080,'height':1920}); g.set_content(html); g.evaluate('document.fonts.ready'); g.screenshot(path=t, omit_background=True); br.close()
im = Image.fromarray(a.clip(0, 255).round().astype('uint8')).convert('RGBA'); im.alpha_composite(Image.open(t).convert('RGBA')); im.convert('RGB').save(sys.argv[1])
