"""web_video.py film cover.png out.mp4 [crf]: the bondary.ai version of an episode.
720x1280, opens on the cover (1.25 s, then a 0.25 s fade into the film), with the film's sound moved to match."""
import subprocess, sys
film, cover, out = sys.argv[1:4]; crf = sys.argv[4] if len(sys.argv) > 4 else '27'
HOLD, FADE = 1.25, 0.25
fc = (f"[0:v]scale=720:1280:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,fps=24,settb=1/24,setpts=N[c];"
      f"[1:v]scale=720:1280:flags=lanczos,format=yuv420p,setsar=1,fps=24,settb=1/24[f];"
      f"[c][f]xfade=transition=fade:duration={FADE}:offset={HOLD}[v];[1:a]adelay={int(HOLD*1000)}:all=1[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '24', '-t', str(HOLD + FADE), '-i', cover, '-i', film,
    '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-profile:v', 'high', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-g', '48', '-c:a', 'aac', '-b:a', '112k', '-ar', '44100', '-ac', '2',
    '-movflags', '+faststart', '-map_metadata', '-1', out], check=True)
