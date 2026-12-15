"""Assemble EP. 03 (V6). Frame-accurate in/out points, per-clip video filters (colour match, crop),
per-clip audio filters, an optional ambience bed carried over from another clip, short audio edge fades,
a room-tone bed under digital silence, two-pass loudness to -14 LUFS.
Usage: python3 assemble.py <part> <out.mp4>   (parts: part1, part2, part3, full)"""
import subprocess, json, sys
FPS = 24
COLORMATCH_S43 = "curves=r='0.000/0.000 0.075/0.078 0.118/0.110 0.145/0.125 0.173/0.137 0.200/0.161 0.227/0.184 0.247/0.208 0.282/0.231 0.310/0.255 0.337/0.290 0.369/0.322 0.404/0.353 0.443/0.396 0.498/0.439 0.565/0.490 0.635/0.576 0.714/0.655 0.812/0.757 0.871/0.867 1.000/1.000':g='0.000/0.000 0.051/0.059 0.078/0.075 0.106/0.094 0.125/0.106 0.145/0.122 0.165/0.137 0.200/0.165 0.231/0.188 0.263/0.212 0.298/0.235 0.341/0.267 0.384/0.314 0.412/0.349 0.443/0.384 0.486/0.420 0.522/0.463 0.565/0.498 0.624/0.553 0.706/0.651 0.984/0.976 1.000/0.992':b='0.000/0.000 0.051/0.059 0.071/0.071 0.090/0.078 0.106/0.094 0.129/0.110 0.165/0.129 0.208/0.157 0.247/0.192 0.286/0.227 0.318/0.259 0.349/0.286 0.376/0.314 0.404/0.337 0.439/0.365 0.471/0.396 0.498/0.427 0.537/0.467 0.576/0.514 0.651/0.580 1.000/0.933',eq=saturation=0.98"   # S4.3-4.4 histogram-matched to S4.1
CROP_S42A = "crop=520:924:200:220,scale=720:1280:flags=lanczos"   # push in on Maya; Emma's mis-drawn phone goes out of frame
PUSHIN_S51 = ("scale=2160:3840:flags=lanczos,zoompan=z='1+0.5*pow(clip((in-24)/30,0,1),2)*(3-2*clip((in-24)/30,0,1))'"
              ":x='max(0,min(iw-iw/zoom,600-iw/zoom/2))':y='max(0,min(ih-ih/zoom,2520-ih/zoom/2))':d=1:s=720x1280:fps=24")
# digital push-in on Emma and the phone (1.0 s to 2.25 s, to 1.5x): the generated push-in after frame 55 redraws her sweater as a cardigan over a white top
PHONE_SPEAKER = "highpass=f=250,lowpass=f=5000"                   # his selfie video, heard from her phone at the table

def clip(name, a, b, vf=None, af=None, tone=False, bed=None):
    """bed = (source clip, start s, end s, gain dB): ambience laid under the start of this clip, fading out."""
    return dict(name=name, a=a, b=b, vf=vf, af=af, tone=tone, bed=bed)

PART1 = [
  clip("S1.1", 0, 94),                 # 0.000-3.917  "I love Sundays", eyes close at 1.75, rests on him
  clip("S1.2", 0, 120),                # 0.000-5.000  voice message, door thud at 4.70, hold on the door
  clip("S2.1", 0, 120, tone=True),     # 0.000-5.000  his reply, phone dark at 2.2, brushing resumes at 4.1
  clip("S2.2", 0, 192),                # 0.000-8.000  two takes, headlight flare
  clip("S3.1", 0, 117),                # 0.000-4.875  market, laugh, rosemary into the bag
]
PART2 = [                              # version A (Jackie, 2026-12-15): Emma says the line, then Maya parrots it
  clip("S3.2", 0, 144),                # 0.000-6.000  she blows on the spoon, he tastes, "Bold", chin on her shoulder
  clip("S4.1", 0, 120),                # 0.000-5.000  Maya's terms, "One sec", phone up to her chin
  clip("S4.2b", 12, 96),               # 0.500-4.000  Emma hesitates, says it quieter, eyes drop to the phone
  clip("S4.2a", 0, 84, vf=CROP_S42A),  # 0.000-3.500  Maya repeats it without looking up, then a 1.2 s hold
  clip("S4.3-4.4", 0, 238, vf=COLORMATCH_S43),  # 0.000-9.917  phone down, voice message, flip, "I'm in", clink at 9.35
]
PART3 = [
  clip("S4.5", 0, 97),                 # 0.000-4.042  box out, door shut (thud 2.1), kitchen goes dark, into the bin (3.3), she stands still
  clip("S5.1_fix", 0, 97),             # 0.000-4.042  whole clip (Jackie: the early cut lost the "she is watching his video" read); cream turtleneck tinted blue by fix_s51_turtleneck.py
  clip("S5.2", 0, 90, af=PHONE_SPEAKER, bed=("S5.1", 3.0, 4.04, -12)),  # 0.000-3.750  "Surprise. I'm making the sauce." then his waiting grin; the party carries on under it
  clip("S5.3a", 0, 97),                # 0.000-4.042  she watches the video, the smile wavers, looks up at 2.0, raises the phone at 3.25
  clip("S5.3b", 0, 97),                # 0.000-4.042  the photo: three friends pose, laugh at 2.5, the view dips to the table at 3.5
  clip("S5.4", 0, 121),                # 0.000-5.042  send, phone down, a buzz off screen (1.0-1.8), "Cake?" 2.7, "Obviously." 3.7, she smiles at her friends (script s5.3c)
  clip("S5.5", 0, 121, vf="fade=t=out:st=4.042:d=1.0", af="afade=t=out:st=4.042:d=1.0"),  # 0.000-5.042  Maya serves the cake, the phone lights and buzzes (1.0), she presses it dark (3.4) as it buzzes again (3.1); all buzzes kept (Jackie: however often it buzzes, she does not answer); last second fades out
]
PARTS = {"part1": PART1, "part2": PART2, "part3": PART3, "full": PART1 + PART2 + PART3}
cuts = PARTS[sys.argv[1]]; out = sys.argv[2]
inputs, parts, vl, al = [], [], [], []
idx = 0
for i, c in enumerate(cuts):
    inputs += ["-i", f"{c['name']}.mp4"]; me = idx; idx += 1
    ta, tb = c["a"] / FPS, c["b"] / FPS; d = tb - ta
    parts.append(f"[{me}:v]trim=start_frame={c['a']}:end_frame={c['b']},setpts=PTS-STARTPTS," + (c["vf"] + "," if c["vf"] else "") + f"format=yuv420p[v{i}]")
    chain = f"[{me}:a]atrim=start={ta:.4f}:end={tb:.4f},asetpts=PTS-STARTPTS,aresample=48000" + ("," + c["af"] if c["af"] else "")
    if c["tone"]:
        parts.append(f"anoisesrc=color=brown:amplitude=0.004:sample_rate=48000:duration={d:.4f},lowpass=f=900,aformat=channel_layouts=stereo[n{i}]")
        parts.append(f"{chain}[r{i}]"); chain = f"[r{i}][n{i}]amix=inputs=2:duration=first:normalize=0"
    if c["bed"]:
        src, s0, s1, gain = c["bed"]
        inputs += ["-i", f"{src}.mp4"]; bi = idx; idx += 1
        parts.append(f"[{bi}:a]atrim=start={s0}:end={s1},asetpts=PTS-STARTPTS,aresample=48000,volume={gain}dB,afade=t=out:st={(s1-s0)*0.4:.3f}:d={(s1-s0)*0.6:.3f}[bed{i}]")
        parts.append(f"{chain}[m{i}]"); chain = f"[m{i}][bed{i}]amix=inputs=2:duration=first:normalize=0"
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
p2 = base + ["-filter_complex", ";".join(parts + [f"[a0]{ln},alimiter=limit=0.75:attack=1:release=50:level=false[a]"]), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-r", str(FPS), "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", "-shortest", out]
subprocess.run(p2, check=True, capture_output=True)
print(sys.argv[1], "measured", m["input_i"], "LUFS; total", round(sum(c["b"] - c["a"] for c in cuts) / FPS, 3), "s")
