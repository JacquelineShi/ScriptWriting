#!/usr/bin/env python3
"""Dating, Explained.: move the pale panel and its words up on a finished cover, so Instagram's grid (rows 240 to 1680) shows the whole entry.
usage: raise_cover.py old_cover.png params.json out.png [up]      (params.json: the cover's own params, old positions; up defaults to 80)
The picture is taken from the old cover itself: rows above 1240 as they are, rows 1240 to 1340 with the old fade taken off again.
Then tools/cover.js draws the fade, the panel and the words at their new height. With up 0 it gives the old cover back, which is the check."""
import json, os, subprocess, sys, tempfile, numpy as np
from PIL import Image
old, params, out = sys.argv[1:4]; up = int(sys.argv[4]) if len(sys.argv) > 4 else 80; H = os.path.dirname(os.path.abspath(__file__))
ST = [(0, 0), (1240, 0), (1260, .09), (1280, .24), (1300, .40), (1320, .53), (1340, .65), (1360, .78), (1380, .87), (1400, .96), (1420, 1)]
a = np.asarray(Image.open(old).convert('RGB')).astype(float); al = np.interp(np.arange(1920), *zip(*ST))[:, None, None]; panel = np.array([246., 243, 252])
art = a.copy(); r = slice(1240, 1345); art[r] = (a[r] - al[r] * panel) / (1 - al[r]); art[1345:] = art[1344]
t = tempfile.mktemp('.png'); Image.fromarray(art.clip(0, 255).round().astype('uint8')).save(t)
p = json.load(open(params)); p.update(art=t, zoom=1, x=0, y=0, topScrim=0, noTop=True, up=up)
for k in ('labelTop', 'headTop', 'syllTop', 'lineTop'): p[k] -= up
j = tempfile.mktemp('.json'); json.dump(p, open(j, 'w')); subprocess.run(['node', H + '/cover.js', j, out], check=True)
