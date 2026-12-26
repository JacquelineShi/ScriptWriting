#!/usr/bin/env python3
"""Goodbye (New Year special) end card: the EP06 card with its words cleared and the words of endcard_params.json in their place.
usage: endcard.py out.png   (needs node with playwright, for tools/endcard.js)"""
import os, subprocess, sys, tempfile, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d as G
H = os.path.dirname(os.path.abspath(__file__)); t = tempfile.mktemp('.png')
subprocess.run(['node', H + '/../../tools/endcard.js', H + '/endcard_params.json', t], check=True)
a = np.asarray(Image.open(H + '/../../ep06/post/EP06_endcard.png').convert('RGB')).astype(float).copy()
for y0, y1 in ((515, 565), (590, 800), (885, 1135)):
    top = G(a[y0-6:y0].mean(0), 25, axis=0, mode='nearest'); bot = G(a[y1:y1+6].mean(0), 25, axis=0, mode='nearest'); k = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1] = top * (1 - k) + bot * k + np.random.default_rng(6).uniform(-.5, .5, (y1 - y0, a.shape[1], 1))
im = Image.fromarray(a.clip(0, 255).round().astype('uint8')).convert('RGBA'); im.alpha_composite(Image.open(t).convert('RGBA')); im.convert('RGB').save(sys.argv[1])
