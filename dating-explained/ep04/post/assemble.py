#!/usr/bin/env python3
"""EP04 Mama's Boy: one 45 s take, 1080x1920, 24 fps, end card.
usage: assemble.py out.mp4 clip.mp4
- no extra hold before the card: 0.8 s was tried and the ending felt too long (Jackie, 2026-12-22)
- end card: fades in over 0.3 s on the held frame, stays 0.5 s (as EP03)
- the clip's own sound, faded out under the card
"""
import subprocess, sys, os
CARD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EP04_endcard.png')
out, clip = sys.argv[1:3]
FPS, EXTRA, FADE, STAY = 24, 0, 7, 12
n = 1080                                          # frames used of the clip (45 s)
film = n + EXTRA + FADE; final = film + STAY
f = (f"[0:v]fps=24,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS,"
     f"tpad=stop_mode=clone:stop={EXTRA+FADE},settb=1/24[film];"
     f"[1:v]scale=1080:1920,setsar=1,fps=24,format=yuv420p,trim=end_frame={FADE+STAY},setpts=PTS-STARTPTS,settb=1/24[card];"
     f"[film][card]xfade=transition=fade:duration={FADE/FPS}:offset={(film-FADE)/FPS}[v];"
     f"[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{n/FPS},afade=t=in:d=0.012,afade=t=out:st={n/FPS-0.4}:d=0.4,apad,atrim=0:{final/FPS}[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i',clip,'-loop','1','-framerate','24','-t','2','-i',CARD,'-filter_complex',f,'-map','[v]','-map','[a]',
  '-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
  '-c:a','aac','-b:a','256k','-movflags','+faststart',out], check=True)
print('frames', final, 'seconds', round(final/FPS, 2))
