"""EP07 end card: EP04 card with its words cleared, new words from tools/endcard.js, footer kept.
usage: endcard_base.py ep04_card.png text_layer.png out.png"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d as G
src,txt,out=sys.argv[1:4]
a=np.asarray(Image.open(src).convert('RGB')).astype(float).copy()
for y0,y1 in((515,565),(590,800),(885,1135)):
    top=G(a[y0-6:y0].mean(0),25,axis=0,mode='nearest'); bot=G(a[y1:y1+6].mean(0),25,axis=0,mode='nearest'); k=np.linspace(0,1,y1-y0)[:,None,None]
    a[y0:y1]=top*(1-k)+bot*k+np.random.default_rng(6).uniform(-.5,.5,(y1-y0,a.shape[1],1))
im=Image.fromarray(a.round().astype('uint8')).convert('RGBA'); im.alpha_composite(Image.open(txt).convert('RGBA')); im.convert('RGB').save(out)
