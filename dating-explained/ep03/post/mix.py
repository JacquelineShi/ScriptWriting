#!/usr/bin/env python3
"""EP03: lay score.py's music under the sound effects. usage: mix.py film_sfx.mp4 music.wav out.mp4
The picture is copied untouched. The music dips under each sound effect and comes straight back; the whole is brought to about -15 LUFS."""
import subprocess, sys, re
film, music, out = sys.argv[1:4]
G = "[0:a]aresample=48000,asplit=2[fx][key];[1:a]volume=1.5dB[m];[m][key]sidechaincompress=threshold=0.05:ratio=3:attack=4:release=140:knee=4[md];[fx][md]amix=inputs=2:normalize=0:duration=first[x]"
def lufs(chain):
    e = subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',film,'-i',music,'-filter_complex',G+f";[x]{chain}ebur128=peak=true[o]",'-map','[o]','-f','null','-'],capture_output=True,text=True).stderr
    s = e[e.index('Summary:'):]; return float(re.search(r'I:\s+(-?[\d.]+)', s)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', s)[1])
i, p = lufs(''); gain = -15 - i; L = f"volume={gain}dB,alimiter=limit=0.8:attack=2:release=80:level=disabled,"
print('before', i, p, 'gain', round(gain, 1), 'after', lufs(L))
subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-i',music,'-filter_complex',G+f";[x]{L}aresample=48000[a]",'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out],check=True)
