"""Assemble EP. 03 clips: frame-accurate in/out points, optional per-clip video filter (colour match),
short audio edge fades, a room-tone bed under digital silence, two-pass loudness to -14 LUFS.
Usage: python3 assemble.py <part> <out.mp4>   (parts: part1, part2, full)"""
import subprocess, json, sys
FPS = 24
COLORMATCH_S43 = ("format=rgb24,lutrgb=r='clip(val*0.9748+-7.054,0,255)':g='clip(val*0.9156+-4.391,0,255)'"
                  ":b='clip(val*0.8806+-2.414,0,255)',format=yuv420p")   # S4.3-4.4 matched to S4.1 per channel
# (clip, in_frame, out_frame, room_tone, video_filter)
PART1 = [
  ("S1.1", 0, 94, False, None),     # 0.000-3.917  "I love Sundays", eyes close at 1.75, rests on him
  ("S1.2", 0, 120, False, None),    # 0.000-5.000  voice message, door thud at 4.70, hold on the door
  ("S2.1", 0, 120, True, None),     # 0.000-5.000  his reply, phone dark at 2.2, brushing resumes at 4.1
  ("S2.2", 0, 192, False, None),    # 0.000-8.000  two takes, headlight flare
  ("S3.1", 0, 117, False, None),    # 0.000-4.875  market, laugh, rosemary into the bag
]
PART2 = [
  ("S3.2", 0, 144, False, None),    # 0.000-6.000  she blows on the spoon, he tastes, "Bold", chin on her shoulder
  ("S4.1", 0, 120, False, None),    # 0.000-5.000  Maya's terms, "One sec", phone up to her chin, Maya looks down
  ("S4.2a", 0, 84, False, None),    # 0.000-3.500  Maya says the line (0.6-2.3), then a 1.2 s hold
  ("S4.2b", 0, 96, False, None),    # 0.000-4.000  Emma frozen 1.4 s, says it quieter, eyes drop to the phone
  ("S4.3-4.4", 0, 238, False, COLORMATCH_S43),  # 0.000-9.917  phone down, voice message, flip, "I'm in", clink at 9.35
]
PARTS = {"part1": PART1, "part2": PART2, "full": PART1 + PART2}
cuts = PARTS[sys.argv[1]]; out = sys.argv[2]
inputs, parts, vl, al = [], [], [], []
for i, (k, a, b, tone, vf) in enumerate(cuts):
    inputs += ["-i", f"{k}.mp4"]
    ta, tb = a / FPS, b / FPS; d = tb - ta
    v = f"[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS," + (vf + "," if vf else "") + f"format=yuv420p[v{i}]"
    parts.append(v)
    chain = f"[{i}:a]atrim=start={ta:.4f}:end={tb:.4f},asetpts=PTS-STARTPTS,aresample=48000"
    if tone:
        parts.append(f"anoisesrc=color=brown:amplitude=0.004:sample_rate=48000:duration={d:.4f},lowpass=f=900,aformat=channel_layouts=stereo[n{i}]")
        parts.append(f"{chain}[r{i}]"); chain = f"[r{i}][n{i}]amix=inputs=2:duration=first:normalize=0"
    parts.append(chain + f",afade=t=in:d=0.012,afade=t=out:st={d-0.015:.4f}:d=0.015[a{i}]")
    vl.append(f"[v{i}]"); al.append(f"[a{i}]")
parts.append("".join(f"{v}{a}" for v, a in zip(vl, al)) + f"concat=n={len(cuts)}:v=1:a=1[v][a0]")
base = ["ffmpeg", "-hide_banner", "-y"] + inputs
p1 = base + ["-filter_complex", ";".join(parts + ["[v]nullsink", "[a0]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]"]), "-map", "[a]", "-f", "null", "-"]
r = subprocess.run(p1, capture_output=True, text=True)
if "input_i" not in r.stderr: print(r.stderr[-3000:]); raise SystemExit(1)
m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
p2 = base + ["-filter_complex", ";".join(parts + [f"[a0]{ln}[a]"]), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-r", str(FPS), "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", out]
subprocess.run(p2, check=True, capture_output=True)
print(sys.argv[1], "measured", m["input_i"], "LUFS; total", round(sum((b - a) for _, a, b, _, _ in cuts) / FPS, 3), "s")
