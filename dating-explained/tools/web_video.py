"""web_video.py film out.mp4 [crf]: the bondary.ai version of an episode, 720x1280 and small enough to load on a page.
No cover in the file: the page shows the cover image for 1.25 s before the video starts, once, and it must not come back
when the video loops (Jackie, 2026-12-22)."""
import subprocess, sys
film, out = sys.argv[1:3]; crf = sys.argv[3] if len(sys.argv) > 3 else '27'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', film, '-vf', 'scale=720:1280:flags=lanczos,setsar=1', '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-profile:v', 'high', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-g', '48', '-c:a', 'aac', '-b:a', '112k', '-ar', '44100', '-ac', '2',
    '-movflags', '+faststart', '-map_metadata', '-1', out], check=True)
