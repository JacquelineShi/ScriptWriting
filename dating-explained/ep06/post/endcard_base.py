"""EP06 end card: EP04 card with its words cleared, new words from tools/endcard.js, shorter footer.
usage: endcard_base.py ep04_card.png text_layer.png out.png"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter1d as G
from fontTools.ttLib import TTFont
src,txt,out=sys.argv[1:4]; F='/home/user/ScriptWriting/.claude/skills/dating-story-post-production/assets/fonts/'
a=np.asarray(Image.open(src).convert('RGB')).astype(float).copy()
for y0,y1 in((515,565),(590,800),(885,1135),(1495,1555)):
    top=G(a[y0-6:y0].mean(0),25,axis=0,mode='nearest'); bot=G(a[y1:y1+6].mean(0),25,axis=0,mode='nearest'); k=np.linspace(0,1,y1-y0)[:,None,None]; a[y0:y1]=top*(1-k)+bot*k+np.random.default_rng(6).uniform(-.5,.5,(y1-y0,a.shape[1],1))
im=Image.fromarray(a.round().astype('uint8')).convert('RGBA'); im.alpha_composite(Image.open(txt).convert('RGBA'))
f=TTFont(F+'satoshi-400.woff2'); f.flavor=None; f.save('/tmp/sat400.ttf'); ft=ImageFont.truetype('/tmp/sat400.ttf',35)
ImageDraw.Draw(im).text((540,1524),'follow for more of dating, explained',font=ft,fill='#6a7182',anchor='mm')
im.convert('RGB').save(out)
