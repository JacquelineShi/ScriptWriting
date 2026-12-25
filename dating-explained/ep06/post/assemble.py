#!/usr/bin/env python3
"""EP06 Modern Dating: one 45 s take, 1080x1920, 24 fps, end card.
usage: assemble.py out.mp4 clip.mp4
- the still moments while he turns into sushi are shortened by 42 frames, 1.75 s (Jackie, 2026-12-25: that part felt too long).
  It is silent there, so the music is untouched: the same length comes out of the quiet sound at 37.1 s
- the first second is left out (Jackie, 2026-12-25: nothing moves in it); the film opens as she opens her eyes,
  picture and sound cut together, so everything after stays in sync
- end card as EP04: fades in over 0.3 s, stays 0.5 s
- the clip's own sound, faded out before the card; the plate tap at 39.17 s is played once more as the card appears
"""
import subprocess, sys, os
CARD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EP06_endcard.png')
out, clip = sys.argv[1:3]
FPS, FADE, STAY = 24, 7, 12
# SHARP=1 for the 480p original: a light sharpening after the enlargement. Not needed for a Topaz clip.
SHARP = ',unsharp=7:7:0.8:7:7:0' if os.environ.get('SHARP') else ''
HEAD = int(os.environ.get('HEAD', '23'))   # frames cut from the start
DROP = list(range(869, 880)) + list(range(883, 911, 4)) + list(range(911, 935))   # frames left out
n = 1080 - HEAD - len(DROP); cut = len(DROP) / FPS
sel = "not(" + "+".join(f"eq(n\\,{i})" for i in DROP) + f"+lt(n\\,{HEAD}))"
film = n + FADE; final = film + STAY; tap = n / FPS + .08
f = (f"[0:v]fps=24,select={sel},setpts=N/24/TB,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p{SHARP},trim=end_frame={n},setpts=PTS-STARTPTS,"
     f"tpad=stop_mode=clone:stop={FADE},settb=1/24[film];"
     f"[1:v]scale=1080:1920,setsar=1,fps=24,format=yuv420p,trim=end_frame={FADE+STAY},setpts=PTS-STARTPTS,settb=1/24[card];"
     f"[film][card]xfade=transition=fade:duration={FADE/FPS}:offset={n/FPS}[v];"
     f"[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=3[m1][m2][k];"
     f"[m1]atrim={HEAD/FPS}:37.12,asetpts=PTS-STARTPTS[q1];[m2]atrim={37.08+cut},asetpts=PTS-STARTPTS[q2];[q1][q2]acrossfade=d=0.04:c1=qsin:c2=qsin[m];"
     f"[m]atrim=0:{n/FPS},afade=t=in:d=0.02,afade=t=out:st={n/FPS-0.35}:d=0.35,apad,atrim=0:{final/FPS}[music];"
     f"[k]atrim=39.165:39.37,asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st=0.1:d=0.1,adelay={int(tap*1000)}:all=1[tap];"
     f"[music][tap]amix=inputs=2:duration=first:normalize=0[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i',clip,'-loop','1','-framerate','24','-t','2','-i',CARD,'-filter_complex',f,'-map','[v]','-map','[a]',
  '-c:v','libx264','-preset','fast','-crf',os.environ.get('CRF','15'),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
  '-c:a','aac','-b:a','256k','-metadata','title=What Modern Dating Looks Like','-metadata','artist=Bondary Originals','-movflags','+faststart',out], check=True)
print('left out', len(DROP), 'frames; total', final, 'frames,', round(final/FPS, 2), 'seconds')
