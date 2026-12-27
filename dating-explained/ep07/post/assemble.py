#!/usr/bin/env python3
"""EP07 Playing Hard to Get: two takes, one join, 1080x1920, 24 fps, end card.
usage: assemble.py out.mp4 take1.mp4 ending_zoomed.mp4   (ending_zoomed.mp4 comes from zoom_turn.py)
- take 1, frames 0 to 870 (0:00-0:36.29), up to him holding up the leaf
- the re-run ending from its first frame; its start frame is take 1's frame 871
- his head turns the wrong way in the ending. Cutting frames 56 to 78 left half a turn on each side (Jackie,
  2026-12-26), so nothing is cut any more: zoom_turn.py pushes in on her face while he turns. TURN=cut is the old cut
- the join falls in the silence after the leaf; 60 ms crossfade in the sound only
- end card: fades in over 0.3 s on the held last frame, stays 0.5 s (as EP04)
"""
import subprocess, sys, os
CARD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'EP07_endcard.png')
out,A,B=sys.argv[1:4]
FPS,NA,FADE,STAY,X=24,871,7,12,0.06
C1,C2,END=(56,79,336) if os.environ.get("TURN")=="cut" else (56,56,336); NB=END-(C2-C1)
SHARP=os.environ.get('SHARP','1')=='1'            # light sharpening when the takes are the 480p originals
film=NA+NB+FADE; final=film+STAY; ta=NA/FPS; tv=(NA+NB)/FPS
size="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"+(",unsharp=5:5:0.6:5:5:0" if SHARP else "")+",format=yuv420p"
f=(f"[0:v]trim=end_frame={NA},setpts=PTS-STARTPTS,fps=24,{size}[a];[1:v]trim=end_frame={END},select='lt(n,{C1})+gte(n,{C2})',setpts=N/24/TB,fps=24,{size}[b];"
   f"[a][b]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop={FADE},settb=1/24[film];"
   f"[2:v]scale=1080:1920,setsar=1,fps=24,format=yuv420p,trim=end_frame={FADE+STAY},setpts=PTS-STARTPTS,settb=1/24[card];"
   f"[film][card]xfade=transition=fade:duration={FADE/FPS}:offset={(film-FADE)/FPS}[v];"
   f"[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{ta+X/2},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={ta-X/2}:d={X}[sa];"
   f"[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit[b1][b2];[b1]atrim=0:{C1/FPS+X},asetpts=PTS-STARTPTS[c1];[b2]atrim={C2/FPS}:{END/FPS},asetpts=PTS-STARTPTS[c2];[c1][c2]acrossfade=d={X}:c1=tri:c2=tri,afade=t=in:d={X},adelay={round(ta*48000)}S:all=1[sb];"
   f"[sa][sb]amix=inputs=2:duration=longest:normalize=0,afade=t=out:st={tv-0.35}:d=0.35,apad,atrim=0:{final/FPS}[s]")
subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',B,'-loop','1','-framerate','24','-t','2','-i',CARD,'-filter_complex',f,'-map','[v]','-map','[s]',
  '-c:v','libx264','-preset',os.environ.get('PRESET','medium'),'-crf',os.environ.get('CRF','17'),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
  '-c:a','aac','-b:a','256k','-movflags','+faststart',out],check=True)
print('frames',final,'seconds',round(final/FPS,2))
