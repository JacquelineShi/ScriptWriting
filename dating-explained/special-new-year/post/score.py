#!/usr/bin/env python3
"""Left in 2026: original theme for piano and one cello, on recorded single notes. usage: score.py samples_dir music.wav
Approved by Jackie, 2026-12-26. Quiet throughout, no swell. 80 bpm in 4/4, so four bars are the film's 12 s and its turns fall on
beats: 2.25 palm on his chest, 7.5 hands part, 8.25 she turns, 10.5 he is alone. Chords: G A | F#m7 Bm | Em7 A | G Dadd9.
Samples (npm pack --ignore-scripts, unpack both into samples_dir): @audio-samples/piano-velocity5 1.0.5 (Salamander Grand Piano,
Alexander Holm) and tonejs-instrument-cello-wav 1.1.0 (tonejs-instruments). Both CC BY 3.0: credit them where the film is published."""
import glob, os, re, subprocess, sys
import numpy as np
S, OUT = sys.argv[1:3]; sr = 48000; N = int(12.03 * sr); PRE = 2 * sr; L = N + PRE + 3 * sr; rng = np.random.default_rng(5)
NM = {'C':0,'Cs':1,'D':2,'Ds':3,'E':4,'F':5,'Fs':6,'G':7,'Gs':8,'A':9,'As':10,'B':11}
def bank(pattern, ch):
    b = {}
    for f in sorted(glob.glob(os.path.join(S, '**', pattern), recursive=True)):
        m = re.match(r'([A-G][s#]?)(\d)(v5)?\.\w+$', os.path.basename(f))
        if m: b[12 * (int(m[2]) + 1) + NM[m[1].replace('#', 's')]] = np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i','file:'+f,'-f','f32le','-ac',str(ch),'-ar',str(sr),'-'], capture_output=True).stdout, 'f4').reshape(-1, ch).astype('f8')
    return b
PNO, CEL = bank('*v5.ogg', 2), bank('*.wav', 1); CEL.pop(70)          # that A#4 is almost a semitone sharp
tune = [(0,71,58),(1,74,62),(2,78,70),(4,76,62),(6,81,68),            # climbs three notes, leaps at the palm, hangs
        (10,78,58),(11,76,56),(12,74,60),(14,71,52),(15,73,56),       # comes down by step
        (16,74,60),(18,79,68),(20,78,66),(22,76,60),(23,73,54),       # the sigh, twice
        (24,71,54),(25,74,58),(26,78,64),(28,81,56)]                  # the climb again, softer, now at rest
left = [(0,43,36),(1,50,28),(2,59,30),(3,50,26),(4,45,34),(5,52,28),  # stops at the palm
        (8,42,32),(8.08,49,26),(8.16,52,26),                          # one chord while they look at each other
        (12,47,34),(13,54,28),(14,62,28),(15,54,26),(16,40,34),(17,47,28),(18,55,30),(19,59,26),(20,45,34),(21,52,28),(22,57,30),(23,52,26),
        (24,43,34),(25,50,28),(26,59,28),(27,50,24),(28,38,32),(29,45,26),(30,54,26),(31,57,22)]
cello = [(-.3,1.5,59),(1.5,3,61),(3,4.5,57),(4.5,6,59),(6,7.5,55),(7.5,9,57),(9,10.5,59),(10.5,12.6,57)]
PEDAL = [0, 4, 8, 12, 16, 20, 24, 28]
rub = lambda i: i * .375 + (.05 if i in (6, 18) else 0) + .03 * max(0, i - 27)      # leans on the two high notes, slows at the end
def read(x, ratio, start, n):
    i = np.minimum(start * sr + np.arange(n) * ratio, len(x) - 2); k = i.astype(int); f = (i - k)[:, None]; return x[k] * (1 - f) + x[k + 1] * f
def cents(x, note):                                                                  # how far a recording is from its name
    a = x[int(.6*sr):int(1.6*sr), 0]; F = np.abs(np.fft.rfft(a * np.hanning(len(a)), 1 << 20)); f = np.fft.rfftfreq(1 << 20, 1/sr); f0 = 440 * 2 ** ((note - 69) / 12)
    c = np.arange(-80, 81); return int(c[int(np.argmax([sum(F[np.searchsorted(f, f0 * 2 ** (k/1200) * h)] ** .5 for h in range(1, 7)) for k in c]))])
B, C = np.zeros((L, 2)), np.zeros((L, 2))
def key(i, p, v, late=0):
    k = min(PNO, key=lambda q: abs(q - p)); r = 2 ** ((p - k) / 12); x = PNO[k]; t0 = max(0, rub(i) + late + (rng.uniform(-.007, .007) if i else 0))
    off = min([rub(q) for q in PEDAL if q > i and q > int(i)] or [14]); n = int((min(off + .12, 13.8) - t0 + .45) * sr); t = np.arange(n) / sr
    y = read(x, r, 0, n) * (np.clip((n/sr - t) / .45, 0, 1) * np.clip(((len(x) - 2) / r / sr - t) / .2, 0, 1))[:, None] * (v / 60) ** 1.7
    o = PRE + int(t0 * sr); B[o:o+n] += y
def bow(a, z, p, fi=.3, fo=.34, start=.22):                                          # one bowed note, levelled, overlapping the next
    k = min(CEL, key=lambda q: abs(q - p)); r = 2 ** ((p - k) / 12 - (cents(CEL[k], k) + rng.uniform(-3, 3)) / 1200); n = int((z - a + (fi + fo) / 2) * sr); t = np.arange(n) / sr
    y = read(CEL[k], r, start, n); w = int(.18 * sr); e = np.sqrt(np.convolve(np.pad((y**2).mean(1), (w, w), 'edge'), np.ones(w) / w, 'same')[w:-w] + 1e-9)
    y = y * (.1 / np.maximum(e, .02) * np.sin(np.pi/2 * np.clip(t / fi, 0, 1)) * np.sin(np.pi/2 * np.clip((n/sr - t) / fo, 0, 1)))[:, None]
    o = PRE + int((a - fi / 2) * sr); C[o:o+n] += y * np.array([np.cos(.31 * np.pi), np.sin(.31 * np.pi)]) * 1.41
for i, p, v in tune: key(i, p, v, .012 if i else 0)
for i, p, v in left: key(i, p, v)
for q in cello: bow(*q)
f = np.fft.rfftfreq(2 * L, 1/sr); f[0] = 1; m = int(2.6 * sr); ir = rng.normal(size=(m, 2)) * np.exp(-np.arange(m) / sr * 2.6)[:, None]; ir[:int(.018 * sr)] = 0
IR = np.fft.rfft(ir, 2 * L, axis=0) * (1 / np.sqrt(1 + (f/3200)**4) / np.sqrt(1 + (180/f)**4))[:, None] / np.sqrt((ir**2).sum() / 2)
def room(x, wet, cut):
    X = np.fft.rfft(x, 2 * L, axis=0) * (1 / np.sqrt(1 + (f/cut)**4) / np.sqrt(1 + (70/f)**4))[:, None]; y = np.fft.irfft(X + wet * X * IR, axis=0)[PRE:PRE+N]; return y / np.sqrt((y**2).mean())
M = room(B, .35, 5000) + room(C, .6, 2200) * 10 ** (-9/20); t = np.arange(N) / sr
M *= (np.clip((N/sr - t) / .9, 0, 1) ** 1.5)[:, None]; M *= .5 / np.abs(M).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(sr),'-i','-','-c:a','flac' if OUT.endswith('.flac') else 'pcm_s24le','-sample_fmt','s32',OUT], input=M.astype('f4').tobytes(), check=True)
