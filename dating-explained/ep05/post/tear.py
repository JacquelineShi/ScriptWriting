"""EP05: replace the drop at the end of take 2 with a tear, in her point of view.
Her sight goes watery, clears as the tear falls away from the lens, the paper gets damp and the ink runs.
A second, smaller tear follows. Sound untouched. Works at any size (positions are given for 480x848).
usage: python3 tear.py in.mp4 out.mp4"""
import sys,subprocess,cv2,numpy as np
src,dst=sys.argv[1:3]
c=cv2.VideoCapture(src);W,H=int(c.get(3)),int(c.get(4));fps=c.get(5);K=W/480
FL='flags=bicubic+accurate_rnd+full_chroma_int+full_chroma_inp'
class Reader:                            # exact bt709 decode; OpenCV's own reader shifts the colour
    def __init__(s):s.p=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc:'+FL,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    def read(s):
        d=s.p.stdout.read(W*H*3);return (len(d)==W*H*3,np.frombuffer(d,np.uint8).reshape(H,W,3) if len(d)==W*H*3 else None)
c=Reader()
CLEAN=(41.34,41.50); LOW=(41.62,41.85)   # clean top (before the old drop), clean bottom (after her hand)
HIT1,HIT2=42.12,43.35
P1,P2=(200,424),(181,448); R1,R2=47,31
WELL=(40.75,41.95)                       # sight blurs over this span
fr=[];lo=[];n=0
while 1:
    ok,f=c.read()
    if not ok:break
    if CLEAN[0]<=n/fps<=CLEAN[1]:fr.append(f.astype(np.float32))
    if LOW[0]<=n/fps<=LOW[1]:lo.append(f.astype(np.float32))
    n+=1
plate=np.mean(fr,0);h=H*3//4;plate[h:]=np.mean(lo,0)[h:]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/K
rng=np.random.default_rng(5)
def noise(cell):
    g=rng.normal(size=(int(848/cell)+3,int(480/cell)+3)).astype(np.float32);return cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)
N=noise(22)*.62+noise(10)*.38+noise(4)*.06
gb=lambda im,s:cv2.GaussianBlur(im,(0,0),max(s*K,.01)) if s*K>.15 else im
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# paper without ink: closing removes thin lines; ink = what the lines take away
k=int(15*K)|1
box=(slice(int(376*K),int(476*K)),slice(int(147*K),int(246*K)))
paper=gb(cv2.morphologyEx(plate,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))),3)
ink=np.zeros_like(plate);ink[box]=np.clip(paper-plate,0,255)[box]
base=plate+ink
def wet(t,P,R,hit):
    a=t-hit
    if a<0:return np.zeros((H,W),np.float32)
    r=R*(.30+.70*(1-np.exp(-a/.55)))
    d=np.hypot(xx-P[0],(yy-P[1])*1.05)+N*r*.11
    return 1-ss(r-2.2,r+1.2,d)
def paint(t):
    w=np.maximum(wet(t,P1,R1,HIT1),wet(t,P2,R2,HIT2))
    a=max(0,t-HIT1);g=1-np.exp(-a/.55)
    w3=w[...,None];wi=ink*w3
    run=(gb(wi,1+7*g)*(.75+1.5*g)+gb(wi,.5+2.6*g)*.42)*np.array([.62,1.08,1.25],np.float32)   # ink spreads and stays inside the damp patch
    I=ink*(1-w3)+(ink*(1-g*.92)+run*g)*w3
    rim=np.clip(w-gb(w,2.2),0,1)[...,None]
    damp=1-w3*np.array([.022,.040,.055],np.float32)-rim*np.array([.03,.075,.10],np.float32)
    return base*damp-I
def tear(im,t,P,hit,size):
    n0=round((hit-t)*fps)
    if not 1<=n0<=4:return im
    z=n0/4.;r=size*(.55+2.3*z*z);x=P[0]+16*z*z;y=P[1]+70*z*z   # falls from her eye, close to the lens, to the paper
    d=np.hypot(xx-x,(yy-y)*.88)/r;soft=.3+3*z*z
    body=gb((1-ss(.86,1,d)).astype(np.float32),soft)[...,None];rim=gb((ss(.5,.95,d)*(1-ss(.95,1.05,d))).astype(np.float32),soft)[...,None]
    hi=np.exp(-(((xx-x+r*.34)/(r*.2))**2+((yy-y+r*.4)/(r*.15))**2))[...,None];lo=np.exp(-(((xx-x-r*.3)/(r*.4))**2+((yy-y-r*.45)/(r*.2))**2))[...,None]
    im=im.astype(np.float32);inner=gb(im,2+3*z)           # clear water: soft paper, a dark rim, light through it
    im=im*(1-body)+inner*body
    return np.clip(im*(1-rim*np.array([.09,.12,.14],np.float32))+hi*60+lo*22,0,255)
def watery(im,t):
    s=ss(*WELL,t)*(1-ss(HIT1-5/fps,HIT1+3/fps,t))+.45*ss(HIT1+.45,HIT2-.12,t)*(1-ss(HIT2-4/fps,HIT2+3/fps,t))
    if s<.01:return im
    low=.4+.6*ss(180,620,yy)             # tears pool at the bottom of the eye
    a=s*low*3.2*K
    mx=xx*K+a*np.sin(yy/31+t*2.1)+a*.5*np.sin(yy/13-t*3);my=yy*K+a*np.sin(xx/37+t*1.7)
    q=cv2.remap(im.astype(np.float32),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    b1=gb(q,3.4*s);m=np.clip(low*s*1.2,0,1)[...,None]
    return b1*m+gb(q,1.5*s)*(1-m)
c=Reader()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',src,'-map','0:v','-map','1:a','-vf','scale=in_range=pc:out_color_matrix=bt709:out_range=tv:'+FL,'-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart',dst],stdin=subprocess.PIPE)
for i in range(n):
    f=c.read()[1];t=i/fps
    if t>=WELL[0]:
        im=f.astype(np.float32) if t<CLEAN[1]-.02 else paint(t)
        im=tear(im,t,P1,HIT1,7);im=tear(im,t,P2,HIT2,5)
        f=np.clip(watery(im,t),0,255).astype(np.uint8)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
