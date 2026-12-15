"""Assemble EP. 03 clips with frame-accurate in/out points, short audio edge fades,
room tone under digital silence, then two-pass loudness normalisation to -14 LUFS."""
import subprocess, json, sys
FPS = 24
# (clip, in_frame, out_frame, needs_room_tone)
CUTS = [
  ("S1.1", 0, 94, False),    # 0.000-3.917  "I love Sundays", eyes close at 1.75, rests on him to the end
  ("S1.2", 0, 120, False),   # 0.000-5.000  voice message, door shuts, thud at 4.70, hold on the door
  ("S2.1", 0, 120, True),    # 0.000-5.000  his reply, phone dark at 2.2, she waits, brushing resumes at 4.1
  ("S2.2", 0, 192, False),   # 0.000-8.000  two takes, headlight flare
  ("S3.1", 0, 117, False),   # 0.000-4.875  market registers 0.7 s before his line; rosemary into the bag
]
out = sys.argv[1]
inputs, parts, vlabels, alabels = [], [], [], []
for i, (k, a, b, tone) in enumerate(CUTS):
    inputs += ["-i", f"{k}.mp4"]
    ta, tb = a / FPS, b / FPS; d = tb - ta
    parts.append(f"[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    chain = f"[{i}:a]atrim=start={ta:.4f}:end={tb:.4f},asetpts=PTS-STARTPTS,aresample=48000"
    if tone:
        parts.append(f"anoisesrc=color=brown:amplitude=0.004:sample_rate=48000:duration={d:.4f},lowpass=f=900,aformat=channel_layouts=stereo[n{i}]")
        parts.append(f"{chain}[r{i}]")
        chain = f"[r{i}][n{i}]amix=inputs=2:duration=first:normalize=0"
    chain += f",afade=t=in:d=0.012,afade=t=out:st={d-0.015:.4f}:d=0.015[a{i}]"
    parts.append(chain)
    vlabels.append(f"[v{i}]"); alabels.append(f"[a{i}]")
n = len(CUTS)
parts.append("".join(f"{v}{a}" for v, a in zip(vlabels, alabels)) + f"concat=n={n}:v=1:a=1[v][a0]")
base = ["ffmpeg", "-hide_banner", "-y"] + inputs
# pass 1: measure loudness
p1 = base + ["-filter_complex", ";".join(parts + ["[v]nullsink", "[a0]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]"]), "-map", "[a]", "-f", "null", "-"]
r = subprocess.run(p1, capture_output=True, text=True)
if "input_i" not in r.stderr: print(r.stderr[-3000:]); raise SystemExit(1)
js = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}")+1]; m = json.loads(js)
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
p2 = base + ["-filter_complex", ";".join(parts + [f"[a0]{ln}[a]"]), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-r", str(FPS), "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", out]
subprocess.run(p2, check=True)
print("measured input", m["input_i"], "LUFS; total", sum((b-a) for _, a, b, _ in CUTS)/FPS, "s")
