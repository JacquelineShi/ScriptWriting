import numpy as np
from PIL import Image, ImageDraw, ImageFilter
S='/tmp/claude-0/s/910297201322/scratchpad/'
cur=Image.open('frame-B.webp').convert('RGB'); A=np.asarray(cur).astype(float); T=np.asarray(Image.open('frame-B-take1.webp').convert('RGB')).astype(float)
x0,y0,x1,y1=845,1020,1125,1310
# register on the plate rim and belt below the woman
best=None
for dy in range(-8,9):
    for dx in range(-8,9):
        reg=(slice(1215,1290),slice(860,1110)); t=T[1215-dy:1290-dy,860-dx:1110-dx]
        e=np.abs(A[reg]-t).mean()
        if best is None or e<best[0]: best=(e,dx,dy)
print(best); _,dx,dy=best
sh=A.copy(); ys,xs=np.mgrid[0:2000,0:1125]; sh=T[np.clip(ys-dy,0,1999),np.clip(xs-dx,0,1124)]
k=6; crop=Image.fromarray(np.clip(sh[y0:y1,x0:x1],0,255).astype('uint8')).resize(((x1-x0)*k,(y1-y0)*k),Image.LANCZOS)
crop.save(S+'t.png'); print(crop.size)
def P(p): return [((x-x0)*k,(y-y0)*k) for x,y in p]
def mk(p,bl):
    m=Image.new('L',crop.size); ImageDraw.Draw(m).polygon(P(p),fill=255); return m.filter(ImageFilter.GaussianBlur(bl*k))
import sys
a=np.asarray(crop).astype(float); rng=np.random.default_rng(3)
def grain(s): 
    g=np.asarray(Image.fromarray((rng.random((a.shape[0]//4,a.shape[1]//4))*255).astype('uint8')).resize((a.shape[1],a.shape[0]),Image.BICUBIC)).astype(float); return (g-127)/127*s
def paint(p,col,bl,al=1.):
    global a; m=np.asarray(mk(p,bl)).astype(float)/255*al; a=a*(1-m[...,None])+(np.array(col)+grain(9)[...,None])*m[...,None]
LEG=[(1106,1153),(1112,1148),(1130,1140),(1130,1216),(1122,1212),(1113,1203),(1106,1188),(1103,1170)]
paint([(x+dx,y+dy) for x,y in LEG],[176,28,32],.6)
def stripe(p,w,al):
    q=[(x+dx,y+dy) for x,y in p]; paint([(x-w/2,y) for x,y in q]+[(x+w/2,y) for x,y in q[::-1]],[240,150,132],.45,al)
def arc(x,top,bot,bend,n=24): return [(x+bend*np.sin(np.pi*i/(n-1)) -6*(i/(n-1)-.5)*-1, top+(bot-top)*i/(n-1)) for i in range(n)]
stripe(arc(1094,1095,1166,5),1.6,.45); stripe(arc(1108,1096,1190,6),2.6,.8)
new=Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((x1-x0,y1-y0),Image.LANCZOS)
m=Image.new('L',cur.size); ImageDraw.Draw(m).polygon([(895,1038),(1126,1038),(1126,1222),(1060,1211),(985,1200),(925,1172),(893,1150)],fill=255); m=np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype(float)/255
m[:,1118:]=m[:,1117:1118]
full=A.copy(); full[y0:y1,x0:x1]=np.asarray(new); out=A*(1-m[...,None])+full*m[...,None]
im=Image.fromarray(np.clip(out,0,255).astype('uint8')); im.save('frame-B-final.png'); im.crop((x0,y0,x1,y1)).resize((1120,1160),Image.LANCZOS).save(S+'q.png')
