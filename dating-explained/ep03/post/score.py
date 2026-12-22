#!/usr/bin/env python3
"""EP03 Ghosting: original score, written to the finished 51.3 s film. usage: score.py outdir
His letter is a rising question (Q), her reply a falling answer (A), in G, 120 bpm so the cuts at 14 s fall on the bar.
Letter 1: Q, A. Letter 2: her answer is cut off by the window at 20.07 s. Letter 3: Q on a tuba, too heavy to fly.
End: Q alone on a clarinet, held on its open note. Needs: pip install mido; apt install fluidsynth fluid-soundfont-gm (MIT licence)."""
import sys, os, subprocess, random, mido
import numpy as np
random.seed(3); out = sys.argv[1]; TPB = 480; T = lambda s: int(round(s * 960))     # 120 bpm: 960 ticks a second
PIZ, CLA, FLU, BSN, TUB, GLO, HRP, STR, TRE, DRM, BAS, TIM, WHI = range(13)
PROG = {PIZ:45, CLA:71, FLU:73, BSN:70, TUB:58, GLO:9, HRP:46, STR:48, TRE:44, BAS:45, TIM:47, WHI:78}
PAN = {PIZ:50, CLA:44, FLU:80, BSN:86, TUB:64, GLO:76, HRP:36, STR:64, TRE:64, BAS:64, TIM:70, WHI:64, DRM:64}
VOL = {PIZ:104, CLA:92, FLU:84, BSN:96, TUB:108, GLO:70, HRP:78, STR:66, TRE:84, BAS:112, TIM:92, WHI:70, DRM:78}
ev = []
def n(ch, t, p, d=.16, v=80, loose=True):
    j = random.uniform(-.006, .006) if loose and t > .02 else 0
    v = max(1, min(127, int(v + random.uniform(-4, 4))))
    for q in (p if isinstance(p, (list, tuple)) else [p]):
        ev.append((T(t + j), 1, mido.Message('note_on', channel=ch, note=q, velocity=v))); ev.append((T(t + j + d), 0, mido.Message('note_off', channel=ch, note=q)))
def cc(ch, t, c, v): ev.append((T(t), 0, mido.Message('control_change', channel=ch, control=c, value=int(max(0, min(127, v))))))
def ramp(ch, t0, t1, a, b, c=11):
    k = max(2, int((t1 - t0) / .03))
    for i in range(k + 1): cc(ch, t0 + (t1 - t0) * i / k, c, a + (b - a) * i / k)
def bend(ch, pts):                                           # (time, semitones), range set to 12
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        k = max(2, int((t1 - t0) / .015))
        for i in range(k + 1):
            x = i / k; s = a + (b - a) * (3 * x * x - 2 * x ** 3); ev.append((T(t0 + (t1 - t0) * x), 0, mido.Message('pitchwheel', channel=ch, pitch=int(max(-8192, min(8191, s / 12 * 8191))))))
for ch, p in PROG.items(): ev.append((0, -2, mido.Message('program_change', channel=ch, program=p)))
for ch in PAN: ev += [(0, -1, mido.Message('control_change', channel=ch, control=c, value=v)) for c, v in ((10, PAN[ch]), (7, VOL[ch]), (11, 127), (91, 34))]
for ch in (BSN, WHI): ev += [(0, -1, mido.Message('control_change', channel=ch, control=c, value=v)) for c, v in ((101, 0), (100, 0), (6, 12), (38, 0))]
CH = {'G':(43, [59, 62, 67]), 'D7':(38, [60, 62, 66]), 'C':(36, [60, 64, 67]), 'Em':(40, [59, 64, 67]), 'Am':(45, [60, 64, 69])}
def oompah(t, chords, v=74):                                 # one chord a beat: bass, then the off-beat
    for i, c in enumerate(chords):
        if c: b, ch = CH[c]; n(BAS, t + i * .5, b, .22, v + 14); n(PIZ, t + i * .5 + .25, ch, .12, v - 12); n(DRM, t + i * .5 + .25, 76, .05, 26)
Q = [(0, 67), (.25, 71), (.5, 74), (.75, 79), (1, 78), (1.5, 81)]       # the question, left on its open note
A = [(0, 83), (.25, 81), (.5, 79), (.75, 76), (1, 74), (1.5, 79)]       # the answer, home
def tune(ch, t, m, v=84, tr=0, s=1.0, skip=()):
    for i, (o, p) in enumerate(m):
        if i not in skip: n(ch, t + o * s, p + tr, (.34 if o >= 1 else .17) * s, v + (6 if o in (0, 1) else 0))
# ---- clip 1: the pigeon, the splat, letter one
for i in range(12): n(PIZ, i * .05, 62 + i * 2, .06, 58 + i * 4); n(FLU, i * .05, 74 + i * 2 if 74 + i * 2 < 97 else 96, .05, 44 + i * 3)
n(BAS, .63, [31, 38], .3, 118, False); n(TIM, .63, 43, .4, 104, False); n(PIZ, .63, [61, 62, 67], .1, 100, False); n(DRM, .63, 77, .1, 90, False)
for i, p in enumerate([55, 59, 62, 67, 71, 74, 79, 83]): n(HRP, 1.80 + i * .032, p, .5, 60 + i * 3)
oompah(2, ['G', 'G', 'D7', 'D7']); tune(CLA, 2, Q, 88)
oompah(4, ['G', 'C', 'D7', 'G']); tune(FLU, 4, A, 86); tune(PIZ, 4, A, 56, -12)
for i, p in enumerate([72, 74, 76, 79, 78, 76, 74, 72]): n(CLA, 4.5 + i * .125, p, .09, 48)
oompah(6, ['G', 'D7', None, None])
for i, p in enumerate([79, 81, 83, 84, 86, 88, 90, 91]): n(FLU, 6.2 + i * .085, p, .08, 58 + i * 3)
n(GLO, 7.5, [91, 95], .6, 74); n(HRP, 7.5, [79, 83, 86], .6, 64); n(PIZ, 7.75, [60, 62, 66], .12, 60)
oompah(8, ['G', 'C', 'D7', 'G']); tune(FLU, 8, A, 88); tune(CLA, 8, [(0, 79), (.25, 78), (.5, 76), (.75, 72), (1, 72), (1.5, 71)], 72)
for i, p in enumerate([66, 69, 72, 69, 67, 71, 74, 71]): n(PIZ, 9 + i * .125, p, .07, 54)
for t, b, c in ((10, 48, [64, 67, 72]), (10.5, 47, [62, 67, 71]), (11, 45, [60, 64, 69]), (11.5, 38, [60, 66, 69])): n(STR, t, c, .5, 62); n(BAS, t, b - 12 if b > 45 else b, .3, 78)
for t, p, d in ((10, 76, .7), (10.75, 74, .24), (11, 72, .48), (11.5, 69, .42)): n(CLA, t, p, d, 78)
for i, p in enumerate([86, 90, 93]): n(GLO, 11.98 + i * .11, p, .3, 58)
n(GLO, 12.40, 98, .7, 80); n(PIZ, 12.40, 74, .1, 66); n(BAS, 12.91, 43, .2, 88); n(PIZ, 12.91, [55, 59], .1, 78); n(DRM, 12.91, 76, .05, 48)
oompah(13, ['G', 'D7'], 66)
for i, p in enumerate([67, 71, 74, 79, 78, 81, 78, 74]): n(CLA, 13 + i * .125, p, .09, 66 + i)
# ---- clip 2: letter two, the yawn, the answer cut off
n(BAS, 14, 43, .2, 80); tune(CLA, 14, Q[:2], 78)
for i, p in enumerate([91, 86, 83, 79, 78, 74, 71, 69, 66, 62, 59, 57, 54, 50]): n(PIZ, 14.55 + i * .044, p, .06, 74 - i); n(CLA, 14.55 + i * .044, p, .05, 60 - i)
n(BAS, 15.2, 38, .25, 86)
for t in (15.6, 16.1): n(PIZ, t, 66, .08, 44)
n(BSN, 16.62, 52, 1.32, 84, False); ramp(BSN, 16.62, 17.1, 70, 120); ramp(BSN, 17.4, 17.94, 120, 50); bend(BSN, [(16.60, 0), (17.12, 9), (17.3, 9), (17.92, -8)]); bend(BSN, [(18.02, 0), (18.05, 0)]); cc(BSN, 18.02, 11, 127)
oompah(18, ['G', 'C', None, 'D7']); tune(FLU, 18, A[:4], 88); n(GLO, 18, [83, 91], .3, 50)
for i, p in enumerate([86, 83, 79, 76, 74, 71, 67, 64, 62, 59, 55, 52]): n(HRP, 19.0 + i * .04, p, .2, 66)
n(FLU, 19.5, 74, .5, 88); n(PIZ, 19.5, 62, .12, 60)           # the home note is due at 20.0 and never comes
# ---- clip 3: three small questions, the collapse, the big idea
for t, tr in ((23.62, 0), (24.32, 2), (25.08, 4)):
    for i, p in enumerate([67, 71, 74]): n(PIZ, t + i * .11, p + tr, .09, 58 + i * 6)
n(TUB, 28.2, 31, .5, 76); 
for t, p, d in ((28.25, 53, .3), (28.6, 52, .3), (28.95, 51, .3), (29.2, 50, .24)): n(BSN, t, p, d, 62)
for i in range(10): n(PIZ, 29.49 + i * .048, 55 + i * 2, .06, 62 + i * 5); n(STR, 29.49 + i * .048, 55 + i * 2, .06, 60 + i * 4)
for i in range(9): n(TIM, 29.98 + i * .044, 38, .05, 52 + i * 6, False)
for ch, p, v in ((TUB, 38, 112), (STR, [54, 60, 62, 66, 69, 74], 108), (PIZ, [62, 66, 72], 112), (BSN, 50, 104), (TIM, 38, 112), (GLO, 90, 74)): n(ch, 30.38, p, .22, v, False)
ramp(TRE, 31.2, 32.55, 34, 112); n(TRE, 31.22, [50, 57, 60, 66], 1.36, 82, False); n(TRE, 31.9, 75, .68, 76, False); cc(TRE, 32.7, 11, 127)
n(PIZ, 32.92, 54, .1, 84, False); n(BAS, 33.06, 38, .2, 92, False)
# ---- clips 3 and 4: letter three, his question on a tuba, dragging across the cut
S = .42
for k in range(2):
    for i, (tb, ch) in enumerate([(31, 'g'), (34, 'g'), (38, 'g'), (43, 'g'), (42, 'd'), (45, 'd')]):
        t = 33.42 + (k * 6 + i) * S; n(TUB, t, tb, .3, 104 - k * 8); n(TIM, t, 31 if ch == 'g' else 38, .2, 58 - k * 10) if i % 2 == 0 else None
        c = [58, 62, 67] if ch == 'g' else [57, 60, 66]; n(BSN, t + S / 2, c[0], .12, 72 - k * 10); n(CLA, t + S / 2, c[1:], .12, 60 - k * 8)
for t, p in ((33.84, 74), (34.68, 75), (35.52, 74), (36.36, 77), (37.2, 78), (38.04, 79)): n(STR, t, p, .7, 50)
for ch, p, v in ((TUB, 26, 118), (TIM, 31, 116), (BAS, [31, 32], 112), (DRM, 36, 100)): n(ch, 38.55, p, .4, v, False)
n(PIZ, 38.95, [55, 56], .1, 74, False)
for t in (39.45, 39.9, 40.3): n(PIZ, t, 74, .08, 42)
n(WHI, 40.62, 86, .62, 74, False); bend(WHI, [(40.6, 0), (40.68, 0), (41.24, -12)]); ramp(WHI, 41.0, 41.24, 110, 20)
# ---- the end: the question, alone
cc(CLA, 46.9, 11, 124); cc(CLA, 46.9, 91, 72)
for t, p, d in ((47.30, 67, .32), (47.65, 71, .32), (48.0, 74, .32), (48.35, 79, .42), (48.82, 78, .55), (49.42, 81, 1.0)): n(CLA, t, p, d, 84, False)
ramp(CLA, 49.7, 50.45, 122, 8)

mid = mido.MidiFile(ticks_per_beat=TPB); trk = mido.MidiTrack(); mid.tracks.append(trk); trk.append(mido.MetaMessage('set_tempo', tempo=500000)); last = 0
# 13 parts plus percussion on channel 10: percussion constants use channel 9
for t, _, m in sorted(ev, key=lambda e: (e[0], e[1])): trk.append(m.copy(time=max(0, t) - last)); last = max(0, t)
mid.save(os.path.join(out, 'score.mid')); wav = os.path.join(out, 'raw.wav')
subprocess.run(['fluidsynth', '-ni', '-g', '0.55', '-r', '48000', '-o', 'synth.reverb.room-size=0.45', '-o', 'synth.reverb.level=0.35', '-o', 'synth.chorus.active=0', '-F', wav, '/usr/share/sounds/sf2/FluidR3_GM.sf2', os.path.join(out, 'score.mid')], check=True, capture_output=True)
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '2', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').reshape(-1, 2).copy()
N = int(51.3333 * 48000); b = np.zeros((N, 2), 'f4'); b[:min(N, len(a))] = a[:N]; t = np.arange(N) / 48000; g = np.ones(N)
for cut, back in ((20.07, 23.5), (40.55, 40.6), (41.3, 47.2)):   # dead stops: the room goes too
    g[(t >= cut) & (t < back)] = 0; f = (t >= cut - .03) & (t < cut); g[f] = (cut - t[f]) / .03
b *= g[:, None]; print('peak', round(float(np.abs(b).max()), 3)); b *= .7 / np.abs(b).max()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', '48000', '-i', '-', '-c:a', 'pcm_s24le', os.path.join(out, 'music.wav')], input=b.tobytes(), check=True)
