"""add_explainer.py slug (after web_video.py has written explained.mp4 and explained-cover.jpg is in place): put a Dating, Explained. episode on its pattern page, the way EP1 sits on /patterns/breadcrumbing/."""
import re, json, sys, subprocess, colorsys
from PIL import Image
R = '/home/user/bondary-waitlist/public/'; slug = sys.argv[1]
PL = 'https://www.youtube.com/playlist?list=PLFhB5seuLglk'
EP = {
 'ghosting': dict(n=3, name='Ghosting', line='still waiting on that reply', yt=None,
   aria='Animation with no dialogue: a man sends love letters across the street by carrier pigeon. A woman in a red scarf answers the first one, then drops the next two down a hatch without replying.',
   desc='A short animation with no dialogue that shows ghosting: he keeps sending letters by carrier pigeon, and after the first one nobody writes back.'),
 'love-bombing': dict(n=2, name='Love Bombing', line='swept off your feet, left up there', yt='oSo4XKEero0',
   aria='Animation with no dialogue: a man’s bigger and bigger gestures lift a woman in a red scarf up into the clouds. He takes it all back with one snap of his fingers and she is left on top of a tall pillar with no way down.',
   desc='A short animation with no dialogue that shows love bombing: his gestures lift her higher and higher, then stop all at once and leave her up there.'),
}[slug]
src = open(R + 'patterns/breadcrumbing/index.html', encoding='utf-8').read(); f = R + f'patterns/{slug}/index.html'; t = open(f, encoding='utf-8').read()
assert 'class="explainer"' not in t
base = f'/patterns/{slug}/'; n2 = f"{EP['n']:02d}"; day = __import__('datetime').date.today().isoformat()
def one(pat, s): m = re.findall(pat, s, re.S); assert len(m) == 1, (pat[:40], len(m)); return m[0]
# styles, figure and script come from EP1's page as they are
css = one(r'(\.lead\{display:grid.*?@media \(max-width:680px\)\{[^\n]*\})\n?</style>', src)
px = Image.open(R + f'patterns/{slug}/explained-cover.jpg').convert('RGB').resize((1, 1), Image.BOX, (0, 60, 300, 400)).getpixel((0, 0)); bg = '#%02x%02x%02x' % px
assert css.count('background:#1b2a6b') == 1; css = css.replace('background:#1b2a6b', 'background:' + bg)
fig = one(r'(<figure class="explainer">.*?</figure>)', src)
fig = fig.replace(one(r'<video [^>]*aria-label="([^"]*)"', fig), EP['aria']).replace('/patterns/breadcrumbing/', base)
fig = fig.replace(one(r'<img [^>]*alt="([^"]*)"', fig), f"Dating, Explained. Ep. {n2}: {EP['name'].lower()}, {EP['line']}.")
cap = f'<a href="https://www.youtube.com/shorts/{EP["yt"]}" target="_blank" rel="noopener">Watch on YouTube</a>' if EP['yt'] else f'<a href="{PL}" target="_blank" rel="noopener">Watch the series on YouTube</a>'
fig = re.sub(r'<figcaption>.*?</figcaption>', f'<figcaption><b>Dating, Explained. · Ep. {n2}</b>{cap}</figcaption>', fig, flags=re.S)
js = one(r'(<script>\n  // The explainer animation is a file.*?</script>)', src)
t = t.replace('</style>', '\n' + css + '\n</style>', 1)
head = one(r'<main><div class="wrap">\n(<p class="eyebrow"><a href="/patterns/">.*?<p class="def">.*?</p>)\n', t); body = one(r'(<h2>What it looks like</h2>\n<ul>.*?</ul>)', t)
old = head + '\n\n' + body; assert t.count(old) == 1
t = t.replace(old, f'<div class="lead">\n<div class="lead-head">\n{head}\n</div>\n{fig}\n<div class="lead-body">\n{body}\n</div>\n</div>')
assert t.count('</div></footer>\n</body>') == 1; t = t.replace('</div></footer>\n</body>', '</div></footer>\n' + js + '\n</body>')
raw = one(r'<script type="application/ld\+json">(.*?)</script>', t); j = json.loads(raw); v = dict(json.loads(one(r'<script type="application/ld\+json">(.*?)</script>', src))[2])
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', R + f'patterns/{slug}/explained.mp4'], capture_output=True, text=True).stdout)
v.update(name=f"What {EP['name']} Looks Like | Dating, Explained. Ep. {EP['n']}", description=EP['desc'], thumbnailUrl=f'https://bondary.ai{base}explained-cover.jpg', contentUrl=f'https://bondary.ai{base}explained.mp4', uploadDate=day, duration=f'PT{round(dur)}S')
j[0]['dateModified'] = day; j.append(v); t = t.replace(raw, json.dumps(j, ensure_ascii=False))
open(f, 'w', encoding='utf-8').write(t)
s = open(R + 'sitemap.xml', encoding='utf-8').read(); s2 = re.sub(rf'(<loc>https://bondary\.ai{base}</loc><lastmod>)[\d-]+', rf'\g<1>{day}', s); assert s != s2; open(R + 'sitemap.xml', 'w', encoding='utf-8').write(s2)
print(slug, 'done', bg, v['duration'], v['name'])
