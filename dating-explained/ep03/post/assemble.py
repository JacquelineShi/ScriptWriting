#!/usr/bin/env python3
"""EP03 Ghosting: join the four clips, 1080x1920, 24 fps, hard cuts, end card.
usage: assemble.py out.mp4 clip1 clip2 clip3 clip4
- clip 3: 8.25-10.375 s (the pigeon looks up) is sped up to 1.4 s
- clip 2 is about 4 dB louder than the rest and is brought down
- any clip that ends in a pop has its last 0.1 s silenced
- clip 4: from 14.25 s, when the camera has stopped, clip4_end_patch.png (the man and the pigeon from frame E)
  fades in over the two small faces the upscale lost; the last frame is held 13 frames longer so the reveal stays clear for 1 s
- end card: fades in over 0.3 s on the held last frame, stays 0.5 s (Jackie, 2026-12-22)
"""
import subprocess, sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.join(HERE, 'EP03_endcard.png')
out, clips = sys.argv[1], sys.argv[2:6]
FPS = 24; LEN = [336, 216, 312, 360]              # frames used of each clip
GAIN = [0.0, -3.9, 0.8, -0.6]                     # dB, to about -23.8 LUFS each
SLOW = (198, 249, 34)                             # clip 3: frames 198-249 become 34 frames
PATCH = os.path.join(HERE, 'clip4_end_patch.png'); STOP, EXTRA = 342, 13   # clip 4: camera stops here; extra held frames
FADE, HOLD = 7, 12                                # end card, in frames

def pop(path, end):
    a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path,'-t',str(end),'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout, 'f4')
    w = 480; tail = a[-4800:]; r = [float(np.sqrt((tail[i:i+w]**2).mean())) for i in range(0, 4800, w)]
    before = float(np.sqrt((a[-14400:-4800]**2).mean())) + 1e-6
    return max(r) > 6 * before and max(r) > 0.02, [round(x, 4) for x in r], round(before, 4)

V = "scale=-2:1920:flags=lanczos,crop=1080:1920,setsar=1,fps=24,format=yuv420p"
A = "aresample=48000,aformat=channel_layouts=stereo"
f, pads, n = [], [], 0
for i, c in enumerate(clips):
    end = LEN[i] / FPS; p = pop(c, end); print(f'clip {i+1}', os.path.basename(c), 'pop at end:', p)
    tail = f",volume=0:enable='gte(t,{end-0.1})'" if p[0] else ''
    fades = f"afade=t=in:d=0.012,afade=t=out:st={end-0.012}:d=0.012{tail},volume={GAIN[i]}dB"
    if i == 3:
        f.append(f"[3:v]{V},trim=end_frame={LEN[3]},setpts=PTS-STARTPTS[c4];[5:v]format=rgba,fade=t=in:st={STOP/FPS}:d=0.25:alpha=1[pt];[c4][pt]overlay=format=auto:shortest=0:eof_action=repeat,format=yuv420p,trim=end_frame={LEN[3]},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop={EXTRA}[v{n}];[3:a]{A},atrim=0:{end},asetpts=PTS-STARTPTS,{fades},apad,atrim=0:{end+EXTRA/FPS}[a{n}]"); pads.append(n); n += 1
    elif i != 2:
        f.append(f"[{i}:v]{V},trim=end_frame={LEN[i]},setpts=PTS-STARTPTS[v{n}];[{i}:a]{A},atrim=0:{end},asetpts=PTS-STARTPTS,{fades}[a{n}]"); pads.append(n); n += 1
    else:
        s, e, k = SLOW; r = (e - s) / k
        f.append(f"[2:v]{V},split=3[x][y][z];[2:a]{A},atrim=0:{end},asetpts=PTS-STARTPTS,{fades},asplit=3[p][q][w]")
        f.append(f"[x]trim=end_frame={s},setpts=PTS-STARTPTS[v{n}];[p]atrim=0:{s/FPS},asetpts=PTS-STARTPTS[a{n}]"); pads.append(n); n += 1
        f.append(f"[y]trim=start_frame={s}:end_frame={e},setpts=(PTS-STARTPTS)/{r},fps=24,trim=end_frame={k},setpts=PTS-STARTPTS[v{n}];[q]atrim={s/FPS}:{e/FPS},asetpts=PTS-STARTPTS,atempo={r},apad,atrim=0:{k/FPS}[a{n}]"); pads.append(n); n += 1
        f.append(f"[z]trim=start_frame={e}:end_frame={LEN[2]},setpts=PTS-STARTPTS[v{n}];[w]atrim={e/FPS}:{end},asetpts=PTS-STARTPTS[a{n}]"); pads.append(n); n += 1
total = sum(LEN) - (SLOW[1] - SLOW[0]) + SLOW[2] + EXTRA; final = total + HOLD
f.append(''.join(f'[v{i}][a{i}]' for i in pads) + f"concat=n={n}:v=1:a=1[film0][snd];[film0]settb=1/24,fps=24[film]")
f.append(f"[4:v]scale=1080:1920,setsar=1,fps=24,format=yuv420p,trim=end_frame={FADE+HOLD},setpts=PTS-STARTPTS,settb=1/24[card]")
f.append(f"[film][card]xfade=transition=fade:duration={FADE/FPS}:offset={(total-FADE)/FPS}[v]")
f.append(f"[snd]volume=4dB,alimiter=limit=0.84:attack=2:release=60:level=disabled,apad,atrim=0:{final/FPS}[a]")
cmd = ['ffmpeg','-v','error','-y'] + sum([['-i', c] for c in clips], []) + ['-loop','1','-framerate','24','-t','2','-i',CARD,'-loop','1','-framerate','24','-t','15','-i',PATCH,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',out]
subprocess.run(cmd, check=True); print('frames expected', final, 'seconds', round(final/FPS, 3))
