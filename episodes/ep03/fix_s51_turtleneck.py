"""EP. 03 S5.1: the generated push-in redraws Emma's blue sweater as a cardigan over a cream turtleneck.
Find the cream pixels of the turtleneck (narrow vertical cream components inside a box that stays above the
table edge), smooth the mask over time, and tint them to the sweater blue with ffmpeg maskedmerge.
Usage: python3 fix_s51_turtleneck.py S5.1.mp4 S5.1_fix.mp4"""
import sys, subprocess, numpy as np
src, dst = sys.argv[1], sys.argv[2]
H, W = 1280, 720
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(int); nF = len(V)
def cream(im):
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    return (r > 180) & (g > 165) & (b > 145) & (r - b > 5) & (r - b < 55) & (r - g < 32) & (g - b < 32)
def label(m):
    lab = np.zeros(m.shape, int); n = 0
    for y, x in zip(*np.nonzero(m)):
        if lab[y, x]: continue
        n += 1; stack = [(y, x)]; lab[y, x] = n
        while stack:
            cy, cx = stack.pop()
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = cy + dy, cx + dx
                if 0 <= ny < m.shape[0] and 0 <= nx < m.shape[1] and m[ny, nx] and not lab[ny, nx]:
                    lab[ny, nx] = n; stack.append((ny, nx))
    return lab, n
BOX = (110, 285, 680, 1000)   # x0, x1, y0, y1: her chest and the cardigan opening; the table stays right of x1
masks = np.zeros((nF, H, W), bool)
for n in range(nF):
    X0, X1, Y0, Y1 = BOX
    sub = cream(V[n])[Y0:Y1, X0:X1]; lab, k = label(sub); keep = np.zeros_like(sub)
    for i in range(1, k + 1):
        c = lab == i; ys, xs = np.nonzero(c); area = len(xs)
        if area < 150: continue
        w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        if w <= 160 and h >= 50 and xs.max() < (X1 - X0 - 2) and area < 20000:   # narrow and tall: the turtleneck, never the table
            keep |= c
    masks[n, Y0:Y1, X0:X1] = keep
sm = masks.copy()
for n in range(1, nF - 1): sm[n] = (masks[n - 1].astype(int) + masks[n].astype(int) + masks[n + 1].astype(int)) >= 2
d = sm.copy()
for dy in (-2, -1, 0, 1, 2):
    for dx in (-2, -1, 0, 1, 2):
        d |= np.roll(np.roll(sm, dy, 1), dx, 2)
print("turtleneck px per frame (every 8th):", [int(sm[n].sum()) for n in range(0, nF, 8)])
(d.astype(np.uint8) * 255).tofile("s51_mask.gray")
# cream (241,225,205) -> sweater blue in the same light (190,200,213): per-channel gains
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", "24", "-i", "s51_mask.gray",
    "-filter_complex", "[0:v]format=gbrp,split[o][t];[t]lutrgb=r='val*0.79':g='val*0.89':b='val'[tint];[1:v]boxblur=2:1,format=gbrp[m];[o][tint][m]maskedmerge,format=yuv420p[v]",
    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-r", "24", "-pix_fmt", "yuv420p", "-c:a", "copy", dst], check=True)
print("wrote", dst)
