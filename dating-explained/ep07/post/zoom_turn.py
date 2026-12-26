#!/usr/bin/env python3
"""EP07 ending take: hide his head turn (it goes the wrong way) with a push-in on her face.
usage: zoom_turn.py ending_480p.mp4 out_1080.mp4
Frames 38-46 push in to her face, 46-86 stay on her while her blush rises, 86-95 pull back out.
Nothing is cut: the take keeps its 336 frames and its own sound. He is out of frame for the whole turn (frames 44-90).
Output is 1080x1920 without sharpening; assemble.py sharpens both takes the same way afterwards.
"""
import subprocess, sys, numpy as np, cv2
src,out=sys.argv[1:3]
W,H,OW,OH=480,848,1080,1920
FULL=np.array([1.5,0,478.5,848.0])                 # what assemble.py shows of a 480x848 frame at 1080x1920
w=240.0; HER=np.array([238.5,152.0,238.5+w,152.0+w*16/9])
A0,A1,B0,B1=38,46,86,95
ease=lambda t:t*t*(3-2*t)
def rect(n):
    if n<=A0 or n>=B1: return FULL
    if n<A1: t=ease((n-A0)/(A1-A0))
    elif n<=B0:
        k=(n-A1)/(B0-A1); c=(HER[:2]+HER[2:])/2; s=1-0.035*k      # keep creeping in a little while we hold
        r=np.r_[c-(c-HER[:2])*s, c+(HER[2:]-c)*s]; return r
    else: t=1-ease((n-B0)/(B1-B0))
    return FULL*(1-t)+HER*t
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','24','-i','-','-i',src,'-map','0:v','-map','1:a',
  '-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p','-c:a','copy',out],stdin=subprocess.PIPE)
n=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); x0,y0,x1,y1=rect(n)
    M=np.float32([[ (x1-x0)/OW,0,x0+(x1-x0)/OW/2-.5],[0,(y1-y0)/OH,y0+(y1-y0)/OH/2-.5]])
    g=cv2.warpAffine(f,M,(OW,OH),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    z=(FULL[2]-FULL[0])/(x1-x0)
    if z>1.02:                                         # the enlarged part gets a little extra edge so it does not look soft
        a=0.8*min(1,(z-1)/0.95); g=cv2.addWeighted(g,1+a,cv2.GaussianBlur(g,(0,0),2.2),-a,0)
    enc.stdin.write(g.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
