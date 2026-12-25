"""EP05 test mix of two Kling takes, picture only; the sound is take 2 untouched.
a.mp4 = take 1 (stiff paper, stronger spectacle), b.mp4 = take 2 (soft napkin).
0-8.7 s take 2, 8.7-27.2 s take 1, 27.2 s to the end take 2. Joins: her palm on the wall, the world closing.
Needs both takes at the same size and 24 fps; the pixel values below are for 480x848."""
import cv2,numpy as np,subprocess
def load(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        ok,f=c.read()
        if not ok:return o
        o.append(f)
a,b=load('a.mp4'),load('b.mp4');H,W=a[0].shape[:2];F=24
ease=lambda t:t*t*(3-2*t)
def zoom(f,s,src,dst):
    M=np.float32([[s,0,dst[0]-s*src[0]],[0,s,dst[1]-s*src[1]]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
out=[]
J1=8.70; D1=5            # join at the palm on the wall
z0,z1=7.95,8.70+D1/F
for i in range(int(J1*F)+D1):
    f=b[i];t=np.clip((i/F-z0)/(z1-z0),0,1)
    if t>0:
        e=ease(t);s=1+.55*e
        src=np.array([264.,340.]);dst=src+(np.array([311.,317.])-src)*e
        f=zoom(f,s,src,dst)
    out.append(f)
def ta(o):              # out time -> time in a
    if o<23.4:return o-.10
    return 23.3+(o-23.4)*(26.0-23.3)/(25.35-23.4) if o<25.35 else 26.0+(o-25.35)
start=len(out)-D1
END=27.20; D2=5
A=[a[min(len(a)-1,round(ta(i/F)*F))] for i in range(start,int(END*F)+D2)]
for k in range(D1):
    w=(k+1)/(D1+1);out[start+k]=cv2.addWeighted(out[start+k],1-w,A[k],w,0)
out+=A[D1:]
s2=len(out)-D2
B=b[s2:]
for k in range(D2):
    w=(k+1)/(D2+1);out[s2+k]=cv2.addWeighted(out[s2+k],1-w,B[k],w,0)
out+=B[D2:]
print(len(out),len(b),'a at end',ta(END))
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i b.mp4 -map 0:v -map 1:a -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a copy -movflags +faststart mix.mp4'.split(),stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
