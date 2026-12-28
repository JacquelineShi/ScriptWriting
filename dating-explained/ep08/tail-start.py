"""EP08: start frame for the re-shot tail. Frame 620 (0:25.83) of take 1, with the drill
that had fallen on the floor (bottom right edge) painted out: on the end frame it is on the table.
Usage: python3 tail-start.py take1.mp4"""
import subprocess, sys, numpy as np
from PIL import Image
raw = subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',"select='eq(n,620)'",'-frames:v','1',
                      '-f','rawvideo','-pix_fmt','rgb24','-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(848,480,3).astype(float)
x0, x1, y0, y1 = 420, 480, 738, 788                   # plain sunlit floor above and below the drill
top, bottom = a[732:738, x0:x1].mean((0, 1)), a[788:791, x0:x1].mean((0, 1))
k = np.linspace(0, 1, y1-y0)[:, None, None]
src = top*(1-k) + bottom*k + np.random.default_rng(1).normal(0, 1.2, (y1-y0, x1-x0, 1))
m = np.ones((y1-y0, x1-x0))
for i in range(5):
    m[i] *= i/5; m[-1-i] *= i/5; m[:, i] *= i/5
a[y0:y1, x0:x1] = a[y0:y1, x0:x1]*(1-m[...,None]) + src*m[...,None]
a = a.clip(0, 255)
Image.fromarray(a.round().astype('uint8')).save(__file__.replace('.py','.png'))
