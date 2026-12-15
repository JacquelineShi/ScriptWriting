"""Export every cut of EP. 03 as its own clip (picture trimmed by frame, fixes applied, audio processed),
in screen order, for the dating-story-post-production pipeline."""
import subprocess, json, sys, os
E = "/tmp/claude-0/s/335638271462/scratchpad/edit"; OUT = sys.argv[1]
FPS = 24
COLOR = open(f"{E}/colormatch_v2.txt").read().strip()
CROP = "crop=520:924:200:220,scale=720:1280:flags=lanczos"
PHONE = "highpass=f=250,lowpass=f=5000"
cuts = [  # name, source, in_frame, out_frame, vf, af, tone, bed
 ("01_S1.1",    "S1.1",     0,  94, None, None, False, None),
 ("02_S1.2",    "S1.2",     0, 120, None, None, False, None),
 ("03_S2.1",    "S2.1",     0, 120, None, None, True,  None),
 ("04_S2.2",    "S2.2",     0, 192, None, None, False, None),
 ("05_S3.1",    "S3.1",     0, 117, None, None, False, None),
 ("06_S3.2",    "S3.2",     0, 144, None, None, False, None),
 ("07_S4.1",    "S4.1",     0, 120, None, None, False, None),
 ("08_S4.2b",   "S4.2b",   12,  96, None, None, False, None),
 ("09_S4.2a",   "S4.2a",    0,  84, CROP, None, False, None),
 ("10_S4.3-4.4","S4.3-4.4", 0, 238, COLOR, None, False, None),
 ("11_S4.5",    "S4.5",     0,  97, None, None, False, None),
 ("12_S5.1",    "S5.1_fix", 0,  97, None, None, False, None),
 ("13_S5.2",    "S5.2",     0,  90, None, PHONE, False, ("S5.1", 3.0, 4.04, -12)),
 ("14_S5.3a",   "S5.3a",    0,  97, None, None, False, None),
 ("15_S5.3b",   "S5.3b",    0,  97, None, None, False, None),
 ("16_S5.4",    "S5.4",     0, 121, None, None, False, None),
 ("17_S5.5",    "S5.5",     0, 121, "fade=t=out:st=4.042:d=1.0", "afade=t=out:st=4.042:d=1.0", False, None),
]
names = []
for name, src, a, b, vf, af, tone, bed in cuts:
    ta, tb = a / FPS, b / FPS; d = tb - ta
    inputs = ["-i", f"{E}/{src}.mp4"]
    g = [f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS," + (vf + "," if vf else "") + "format=yuv420p[v]"]
    chain = f"[0:a]atrim=start={ta:.4f}:end={tb:.4f},asetpts=PTS-STARTPTS,aresample=48000" + ("," + af if af else "")
    n = 1
    if tone:
        g.append(f"anoisesrc=color=brown:amplitude=0.004:sample_rate=48000:duration={d:.4f},lowpass=f=900,aformat=channel_layouts=stereo[n]")
        g.append(chain + "[r]"); chain = "[r][n]amix=inputs=2:duration=first:normalize=0"
    if bed:
        s, s0, s1, gain = bed; inputs += ["-i", f"{E}/{s}.mp4"]
        g.append(f"[1:a]atrim=start={s0}:end={s1},asetpts=PTS-STARTPTS,aresample=48000,volume={gain}dB,afade=t=out:st={(s1-s0)*0.4:.3f}:d={(s1-s0)*0.6:.3f}[bed]")
        g.append(chain + "[m]"); chain = "[m][bed]amix=inputs=2:duration=first:normalize=0"
    g.append(chain + f",afade=t=in:d=0.012,afade=t=out:st={d-0.015:.4f}:d=0.015,atrim=end={d:.4f}[a]")
    out = f"{OUT}/{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(g), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-r", "24", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest", out], check=True)
    names.append(f"clips/{name}.mp4"); print("wrote", name, f"{d:.3f}s")
print(json.dumps(names))
