"""EP08 frame A: the spring was bolted to the outside of his jacket. Paint the jacket
back over the bolt and the last coil, so the spring runs inside the open jacket.
Usage: python3 fix-spring.py frame-A-take1.webp frame-A-fixed.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert("RGB")
a = np.asarray(im).astype(float)
X0, X1, Y0, Y1 = 779, 812, 828, 866          # the bolt, right of the jacket's front edge
top = a[Y0-5:Y0, X0:X1].mean(0)
bot = a[Y1:Y1+5, X0:X1].mean(0)
t = np.linspace(0, 1, Y1-Y0)[:, None, None]
fill = top*(1-t) + bot*t
src = a[Y0-48:Y1-48, X0+34:X1+34]             # paper grain from the jacket nearby
smooth = np.asarray(Image.fromarray(src.astype("uint8")).filter(ImageFilter.GaussianBlur(3))).astype(float)
fill += src - smooth
m = np.zeros(a.shape[:2]); m[Y0:Y1, X0:X1] = 1
s = np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8)))/255.
full = a.copy(); full[Y0:Y1, X0:X1] = fill
m = np.where(m > 0, np.maximum(s, 0.0), 0)[..., None]
m[Y0+2:Y1-2, X0+1:X1-2] = 1
out = a*(1-m) + full*m
Image.fromarray(out.clip(0, 255).astype("uint8")).save(sys.argv[2])
