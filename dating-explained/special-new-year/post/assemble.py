#!/usr/bin/env python3
"""Goodbye (New Year special, working title Left in 2026): her Topaz upscale at 1080x1920, 24 fps, its own sound left out, the approved music, and the end card.
usage: assemble.py out.mp4 clip.mp4
Her scarf leaves the picture at frame 244; he stands alone for 1 s, then the card fades in over 0.3 s. Total 289 frames, the length of the music."""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); out, clip = sys.argv[1:3]; n, FADE, TOTAL = 268, 7, 289
f = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p,trim=end_frame={n+FADE},setpts=PTS-STARTPTS,settb=1/24[film];"
     f"[1:v]scale=1080:1920,setsar=1,fps=24,format=yuv420p,trim=end_frame={TOTAL-n},setpts=PTS-STARTPTS,settb=1/24[card];"
     f"[film][card]xfade=transition=fade:duration={FADE/24}:offset={n/24}[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',clip,'-loop','1','-framerate','24','-t','2','-i',H+'/endcard.png','-i',H+'/music-approved.m4a','-filter_complex',f,'-map','[v]','-map','2:a',
  '-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy',
  '-metadata','title=What Goodbye Looks Like','-metadata','artist=Bondary Originals','-movflags','+faststart',out], check=True)
