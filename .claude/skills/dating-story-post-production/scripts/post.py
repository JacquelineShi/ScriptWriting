#!/usr/bin/env python3
"""Post-production pipeline for Love & Other Uncertainties episodes.

Subcommands (run them in this order; each one reads episode.json and a work folder):

  probe        inspect the clips: format, frame/audio lengths, tail pops, colour at each join, contact sheets
  match-color  give one clip the colour of the clip before it (per-channel tone curves)
  audio        join the clips' audio, silencing tail pops  ->  work/full.wav, work/timeline.json
  transcribe   recognise the dialogue with timings          ->  work/cues.json, work/out/EPnn_subtitles.srt
  render       build the finished videos (needs the overlays from render.js)
  verify       check the finished video: cut positions, audio at joins, contact sheet

Needs: ffmpeg/ffprobe, Python 3 with numpy and Pillow. `transcribe` also needs `pip install faster-whisper`
and network access for the speech model.
"""
import argparse, json, os, subprocess, sys
import numpy as np
from PIL import Image


# ---------- small helpers ----------
def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def load_episode(path):
    ep = json.load(open(path))
    base = os.path.dirname(os.path.abspath(path))
    ep["clips"] = [c if os.path.isabs(c) else os.path.join(base, c) for c in ep["clips"]]
    ep.setdefault("labels", [])
    ep.setdefault("dissolve_into", [])
    ep.setdefault("pop_fix", "auto")
    ep.setdefault("end_card_seconds", 1.0)
    ep.setdefault("cover_first_frame", False)
    return ep


def tag(ep):
    return "EP%02d" % int(ep["episode"])


def clip_info(path):
    j = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-count_frames", "-show_entries",
         "stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration", "-of", "json", path],
        capture_output=True, text=True, check=True).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    num, den = v["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    frames = int(v["nb_read_frames"])
    return {"path": path, "width": int(v["width"]), "height": int(v["height"]), "fps": fps, "frames": frames,
            "vdur": frames / fps, "adur": float(a["duration"]) if a and a.get("duration") else None}


def pcm(path, sr=48000):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(out, np.int16).astype(float) / 32768


def db(x):
    return 20 * np.log10(max(float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0, 1e-6))


def window_db(a, sr, win=0.005):
    w = int(win * sr)
    return np.array([db(a[i * w:(i + 1) * w]) for i in range(len(a) // w)])


def tail_pop(a, sr=48000):
    """A short burst right at the end of a clip, followed by silence. Generated clips sometimes end like this;
    alone it is inaudible, but once the next clip follows it lands on the cut and sounds like a bad join."""
    if len(a) < sr:
        return None
    lv = window_db(a[-int(0.6 * sr):], sr)                 # 5 ms windows over the last 0.6 s
    base = float(np.median(lv[:int(0.45 / 0.005)]))        # level before the last 150 ms
    tail = lv[-int(0.12 / 0.005):]
    peak = float(tail.max()); last = float(lv[-4:].mean())
    is_pop = (peak - base >= 12) and (peak > -50) and (peak - last >= 15)
    return {"pop": bool(is_pop), "baseline_db": round(base, 1), "peak_db": round(peak, 1), "final_db": round(last, 1)}


def frame_at(path, index, size=None):
    """Decode one frame by index as an RGB array."""
    vf = "select=eq(n\\,%d)" % index
    if size:
        vf += ",scale=%d:%d" % size
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf, "-vsync", "0", "-frames:v", "1",
                          "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    from io import BytesIO
    return np.asarray(Image.open(BytesIO(out)).convert("RGB"))


def colour_stats(x):
    hsv = np.asarray(Image.fromarray(x).convert("HSV")).astype(float)
    return x.reshape(-1, 3).mean(axis=0), float(hsv[..., 1].mean())


def build_timeline(ep, infos):
    """Each clip's video is usually a few frames shorter than its audio. Joined naively, sound drifts later and
    later against the picture. So every clip's picture is held (or trimmed) to the length of its own audio, with
    the rounding done on the running total so the error never exceeds half a frame."""
    fps = infos[0]["fps"]
    cum, targets, cuts = 0.0, [], []
    for c in infos:
        cum += c["adur"] if c["adur"] else c["vdur"]
        cuts.append(round(cum, 4)); targets.append(int(round(cum * fps)))
    per = [targets[0]] + [targets[i] - targets[i - 1] for i in range(1, len(targets))]
    starts = [0] + targets[:-1]
    card = int(round(ep["end_card_seconds"] * fps))
    return {"fps": fps, "width": infos[0]["width"], "height": infos[0]["height"],
            "clip_frames": per, "source_frames": [c["frames"] for c in infos],
            "start_frames": starts, "start": [round(f / fps, 4) for f in starts],
            "end_frame": targets[-1], "end": round(targets[-1] / fps, 4),
            "end_card_frames": card, "total": round((targets[-1] + card) / fps, 4), "audio_cuts": cuts}


def strip(images, out, height=320):
    ims = [Image.fromarray(i) if not isinstance(i, Image.Image) else i for i in images]
    ims = [i.resize((int(i.width * height / i.height), height)) for i in ims]
    W = sum(i.width for i in ims) + 4 * (len(ims) - 1)
    s = Image.new("RGB", (W, height), "white"); x = 0
    for i in ims:
        s.paste(i, (x, 0)); x += i.width + 4
    s.save(out)


# ---------- probe ----------
def cmd_probe(a):
    ep = load_episode(a.episode); work = a.work; os.makedirs(os.path.join(work, "probe"), exist_ok=True)
    infos = [clip_info(c) for c in ep["clips"]]
    print("clip  size        fps   video frames (s)    audio (s)   picture vs sound   tail pop")
    for i, c in enumerate(infos, 1):
        p = tail_pop(pcm(c["path"])) if c["adur"] else None
        diff = (c["vdur"] - c["adur"]) if c["adur"] else 0
        print("%-4d  %dx%-6d %-5.4g %4d (%6.3f)       %-10s  %+.3f s           %s" % (
            i, c["width"], c["height"], c["fps"], c["frames"], c["vdur"],
            ("%.3f" % c["adur"]) if c["adur"] else "none", diff,
            ("YES  peak %s dB over a %s dB floor" % (p["peak_db"], p["baseline_db"])) if p and p["pop"] else "no"))
        n = c["frames"]
        strip([frame_at(c["path"], k) for k in np.linspace(0, n - 1, 8).astype(int)],
              os.path.join(work, "probe", "clip_%02d.png" % i))
    sizes = {(c["width"], c["height"], round(c["fps"], 3)) for c in infos}
    if len(sizes) > 1:
        print("WARNING: clips differ in size or frame rate:", sizes, "- they will be scaled to clip 1.")
    print("\njoins (last frame of one clip vs first frame of the next). Large differences are expected when the "
          "scene changes;\nwhen two clips show the SAME setting, a difference of more than ~3 in a channel or ~4 in "
          "saturation is a visible colour jump.")
    pairs = []
    for i in range(len(infos) - 1):
        x = frame_at(infos[i]["path"], infos[i]["frames"] - 1); y = frame_at(infos[i + 1]["path"], 0)
        (mx, sx), (my, sy) = colour_stats(x), colour_stats(y)
        print("  %d -> %d   mean RGB %s -> %s   saturation %.1f -> %.1f   (dRGB %s, dsat %+.1f)" % (
            i + 1, i + 2, mx.round(0), my.round(0), sx, sy, (my - mx).round(1), sy - sx))
        pair = Image.new("RGB", (x.shape[1] * 2 + 8, x.shape[0]), "white")
        pair.paste(Image.fromarray(x), (0, 0)); pair.paste(Image.fromarray(y), (x.shape[1] + 8, 0)); pairs.append(pair)
        pair.resize((pair.width // 2, pair.height // 2)).save(os.path.join(work, "probe", "join_%02d_%02d.png" % (i + 1, i + 2)))
    print("\nLook at the pictures in %s: clip_NN.png (8 frames across each clip) and join_AA_BB.png." % os.path.join(work, "probe"))


# ---------- match-color ----------
def fit_curves(src, ref):
    q = np.linspace(0.2, 99.8, 250); luts = []
    for c in range(3):
        s = np.percentile(src[..., c], q); r = np.percentile(ref[..., c], q)
        xs = np.concatenate([[0], s, [255]]); ys = np.concatenate([[0], r, [255]])
        xs, idx = np.unique(xs, return_index=True); ys = ys[idx]
        lut = np.interp(np.arange(256), xs, ys)
        lut = np.convolve(np.pad(lut, 10, mode="edge"), np.ones(21) / 21, mode="valid")
        luts.append(np.maximum.accumulate(lut))
    return np.stack(luts)


def apply_curves(x, luts):
    out = np.empty(x.shape, float)
    for c in range(3):
        out[..., c] = luts[c][x[..., c]]
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def cmd_match_color(a):
    si, ri = clip_info(a.src), clip_info(a.ref)
    src0 = frame_at(a.src, 0); ref_last = frame_at(a.ref, ri["frames"] - 1, (si["width"], si["height"]))
    luts = fit_curves(src0, ref_last)
    before, after = colour_stats(src0), colour_stats(apply_curves(src0, luts)); target = colour_stats(ref_last)
    print("target (end of ref)   mean RGB %s  saturation %.1f" % (target[0].round(1), target[1]))
    print("src first frame       mean RGB %s  saturation %.1f" % (before[0].round(1), before[1]))
    print("src after correction  mean RGB %s  saturation %.1f" % (after[0].round(1), after[1]))
    W, H = si["width"], si["height"]
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    tmp = a.out + ".video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                            "-r", "%g" % si["fps"], "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                            "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    n = 0
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        enc.stdin.write(apply_curves(np.frombuffer(buf, np.uint8).reshape(H, W, 3), luts).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    if si["adur"]:
        sh(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", a.src, "-map", "0:v", "-map", "1:a", "-c", "copy", a.out])
        os.remove(tmp)
    else:
        os.replace(tmp, a.out)
    print("wrote %s (%d frames). Use it in episode.json in place of the original, then look at a frame from the "
          "middle and the end of it to make sure skin tones still look natural." % (a.out, n))


# ---------- audio ----------
def cmd_audio(a):
    ep = load_episode(a.episode); work = a.work; os.makedirs(work, exist_ok=True)
    infos = [clip_info(c) for c in ep["clips"]]
    tl = build_timeline(ep, infos)
    fix = ep["pop_fix"]; inputs, parts, labels, report = [], [], [], []
    for i, c in enumerate(infos):
        inputs += ["-i", c["path"]]
        if not c["adur"]:
            parts.append("anullsrc=r=48000:cl=stereo,atrim=duration=%.4f[a%d]" % (c["vdur"], i))
            report.append({"clip": i + 1, "audio": "none, silence used"}); labels.append("[a%d]" % i); continue
        p = tail_pop(pcm(c["path"]))
        do = (fix == "auto" and p and p["pop"]) or (isinstance(fix, list) and (i + 1) in fix)
        f = "[%d:a]aresample=48000,aformat=channel_layouts=stereo" % i
        if do:
            f += ",afade=t=out:st=%.4f:d=0.03" % (c["adur"] - 0.13)       # silence the last 0.1 s
        parts.append(f + "[a%d]" % i); labels.append("[a%d]" % i)
        report.append({"clip": i + 1, "tail": p, "silenced_last_0.1s": bool(do)})
    graph = ";".join(parts) + ";" + "".join(labels) + "concat=n=%d:v=0:a=1[a]" % len(infos)
    out = os.path.join(work, "full.wav")
    sh(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", graph, "-map", "[a]", "-ar", "48000", "-ac", "2", out])
    json.dump(tl, open(os.path.join(work, "timeline.json"), "w"), indent=1)
    json.dump(report, open(os.path.join(work, "audio_report.json"), "w"), indent=1)
    for r in report:
        print(r)
    print("joined audio: %s   clip starts (s): %s   film ends at %.3f s, %.3f s with the end card"
          % (out, tl["start"], tl["end"], tl["total"]))


# ---------- transcribe ----------
def cmd_transcribe(a):
    ep = load_episode(a.episode); work = a.work
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper is not installed. Run: pip install faster-whisper   (it downloads a speech model on "
                 "first use, so it needs network access). If that is not possible, write work/cues.json by hand.")
    wav = os.path.join(work, "full.wav")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    audio = np.frombuffer(raw, np.float32)          # decoded here: faster-whisper's own file reader fails on some setups
    model = WhisperModel(a.model, device="cpu", compute_type="int8", download_root=os.path.join(work, "models"))
    segs, _ = model.transcribe(audio, word_timestamps=True, vad_filter=False, condition_on_previous_text=False, beam_size=5)
    sents = []
    for s in segs:                                   # split a segment that holds more than one sentence
        cur = []
        for w in s.words:
            cur.append(w)
            if w.word.strip()[-1:] in ".?!" and len(" ".join(x.word.strip() for x in cur)) > 0:
                sents.append(cur); cur = []
        if cur:
            sents.append(cur)
    merged = []                                      # keep very short sentences ("I know.") with the one that follows
    for ws in sents:
        if merged and len(" ".join(x.word.strip() for x in merged[-1])) < 12 and ws[0].start - merged[-1][-1].end < 0.6:
            merged[-1] = merged[-1] + ws
        else:
            merged.append(ws)
    # Timing: start a little before the first word, but never on the shot before a cut: if the clip changes just
    # before the line begins, the subtitle starts on the cut. End a little after the last word, and before the next
    # cut if the line is already over by then.
    tl = json.load(open(os.path.join(work, "timeline.json")))
    starts, frame = tl["start"][1:], 1.0 / tl["fps"]
    cues = []
    for ws in merged:
        w0, w1 = float(ws[0].start), float(ws[-1].end)
        t0, t1 = max(0.0, w0 - 0.1), w1 + 0.35
        for st in starts:
            if t0 < st < w0 + 0.4:
                t0 = st
            if w1 < st < t1:
                t1 = st - frame
        text = " ".join(w.word.strip() for w in ws).replace("'", "\u2019")
        low = [w.word.strip() for w in ws if w.probability < 0.6]
        cues.append({"t0": round(t0, 3), "t1": round(t1, 3), "text": text, "inner": False, **({"unsure_words": low} if low else {})})
    for i, c in enumerate(cues):
        nxt = cues[i + 1]["t0"] - 0.08 if i + 1 < len(cues) else 1e9
        cut = min([st - frame for st in starts if st > c["t0"] + 0.5] + [1e9])
        c["t1"] = round(min(max(c["t1"], c["t0"] + 1.3), nxt, max(cut, c["t1"])), 3)
    json.dump(cues, open(os.path.join(work, "cues.json"), "w"), indent=1, ensure_ascii=False)
    write_srt(ep, work, cues)
    for i, c in enumerate(cues, 1):
        print("%2d  %6.2f - %6.2f  %s%s" % (i, c["t0"], c["t1"], c["text"], ("   [unsure: %s]" % c["unsure_words"]) if c.get("unsure_words") else ""))
    print("\nwrote work/cues.json. Now read it against the script: fix any misheard word, and set \"inner\": true on "
          "lines that are a character's inner voice (they are shown in italics).")


def write_srt(ep, work, cues):
    os.makedirs(os.path.join(work, "out"), exist_ok=True)

    def ts(t):
        return "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, int(t % 60), int(round((t - int(t)) * 1000)) % 1000)
    with open(os.path.join(work, "out", tag(ep) + "_subtitles.srt"), "w") as f:
        for i, c in enumerate(cues, 1):
            text = ("<i>%s</i>" % c["text"]) if c.get("inner") else c["text"]
            if c.get("tag"):                          # the tag goes on its own line above, as on screen
                text = "[%s]\n%s" % (c["tag"], text)
            f.write("%d\n%s --> %s\n%s\n\n" % (i, ts(c["t0"]), ts(c["t1"]), text))


# ---------- render ----------
def cmd_render(a):
    ep = load_episode(a.episode); work = a.work; ov = os.path.join(work, "overlays"); outd = os.path.join(work, "out")
    os.makedirs(outd, exist_ok=True)
    tl = json.load(open(os.path.join(work, "timeline.json")))
    cues = json.load(open(os.path.join(work, "cues.json"))) if os.path.exists(os.path.join(work, "cues.json")) else []
    write_srt(ep, work, cues)
    fps, W, H, total, end = tl["fps"], tl["width"], tl["height"], tl["total"], tl["end"]
    infos = [clip_info(c) for c in ep["clips"]]
    need = ["title.png", "endcard.png"] + ["cue_%d.png" % i for i in range(len(cues))] + ["label_%d.png" % i for i in range(len(ep["labels"]))]
    missing = [n for n in need if not os.path.exists(os.path.join(ov, n))]
    if missing:
        sys.exit("missing overlays %s - run: node scripts/render.js overlays ... and node scripts/render.js endcard ..." % missing)

    def build(with_subs, out):
        inp, g = [], []
        for c in infos:
            inp += ["-i", c["path"]]
        inp += ["-i", os.path.join(work, "full.wav")]; n = len(infos) + 1
        for i, c in enumerate(infos):
            pad = max(tl["clip_frames"][i] - c["frames"], 0)
            pre = "" if (c["width"], c["height"]) == (W, H) else "scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2,fps=%g," % (W, H, W, H, fps)
            g.append("[%d:v]%stpad=stop_mode=clone:stop=%d,trim=end_frame=%d,setpts=PTS-STARTPTS[c%d]" % (i, pre, pad, tl["clip_frames"][i], i))
        g.append("".join("[c%d]" % i for i in range(len(infos))) + "concat=n=%d:v=1:a=0,tpad=stop_mode=clone:stop_duration=%g[b0]" % (len(infos), ep["end_card_seconds"] + 0.1))
        cur = "b0"; k = 0

        def add(path, chain, enable, loop=True):
            nonlocal n, cur, k
            inp.extend((["-loop", "1", "-framerate", "%g" % fps, "-t", "%g" % total] if loop else []) + ["-i", path])
            src = "[%d:v]" % n
            if chain:
                g.append("%sformat=rgba,%s[o%d]" % (src, chain, n)); src = "[o%d]" % n
            k += 1
            g.append("[%s]%soverlay=0:0:enable='%s'[b%d]" % (cur, src, enable, k)); cur = "b%d" % k; n += 1

        for j in ep["dissolve_into"]:             # the previous clip's last frame, fading away over the new clip's first frames
            png = os.path.join(work, "dissolve_%d.png" % j)
            Image.fromarray(frame_at(infos[j - 2]["path"], infos[j - 2]["frames"] - 1, (W, H))).save(png)
            st = tl["start"][j - 1]
            add(png, "fade=t=out:st=%.4f:d=0.25:alpha=1" % (st - 1 / fps), "between(t,%.4f,%.4f)" % (st - 0.5 / fps, st + 0.24))
        if with_subs:
            for i, c in enumerate(cues):
                add(os.path.join(ov, "cue_%d.png" % i), "", "between(t,%g,%g)" % (c["t0"], c["t1"]), loop=False)
        add(os.path.join(ov, "title.png"), "fade=t=out:st=2.1:d=0.5:alpha=1", "lt(t,2.7)")
        for i, lb in enumerate(ep["labels"]):
            st = lb["at"] if "at" in lb else tl["start"][lb["clip"] - 1]
            dur = lb.get("seconds", 2.4)
            if st < 0.05:                         # on screen from the first frame, leaving together with the title
                add(os.path.join(ov, "label_%d.png" % i), "fade=t=out:st=2.1:d=0.5:alpha=1", "lt(t,2.7)")
            else:
                add(os.path.join(ov, "label_%d.png" % i),
                    "fade=t=in:st=%.4f:d=0.25:alpha=1,fade=t=out:st=%.4f:d=0.45:alpha=1" % (st, st + dur - 0.45),
                    "between(t,%.4f,%.4f)" % (st, st + dur))
        add(os.path.join(ov, "endcard.png"), "fade=t=in:st=%.4f:d=0.2:alpha=1" % end, "gte(t,%.4f)" % end)
        if ep.get("cover_first_frame"):          # the cover as frame 0 only: platforms take it as the thumbnail, viewers never see it
            cov = os.path.join(outd, tag(ep) + "_cover.png")
            if not os.path.exists(cov):
                sys.exit("cover_first_frame needs the cover image - run: node scripts/render.js cover ... first")
            add(cov, "scale=%d:%d:flags=lanczos" % (W, H), "lt(n,1)", loop=False)
        g.append("[%d:a]apad=pad_dur=%g[aout]" % (len(infos), ep["end_card_seconds"] + 0.2))
        sh(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(g), "-map", "[%s]" % cur, "-map", "[aout]",
            "-frames:v", str(tl["end_frame"] + tl["end_card_frames"]), "-t", "%g" % total, "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", "%g" % fps,
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
        print("wrote", out)

    build(True, os.path.join(outd, tag(ep) + "_final_subtitled.mp4"))
    build(False, os.path.join(outd, tag(ep) + "_final_no_subtitles.mp4"))


# ---------- verify ----------
def cmd_verify(a):
    ep = load_episode(a.episode); work = a.work
    tl = json.load(open(os.path.join(work, "timeline.json")))
    cues = json.load(open(os.path.join(work, "cues.json"))) if os.path.exists(os.path.join(work, "cues.json")) else []
    f = os.path.join(work, "out", tag(ep) + "_final_subtitled.mp4"); fps = tl["fps"]
    i = clip_info(f)
    print("finished video: %dx%d, %d frames = %.3f s; audio %.3f s (expected %.3f s)" % (i["width"], i["height"], i["frames"], i["vdur"], i["adur"], tl["total"]))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "scale=90:160,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(int); d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    print("\npicture cuts vs sound cuts (they should agree to within about one frame, %.3f s):" % (1 / fps))
    for k in range(1, len(tl["start_frames"])):
        sf = tl["start_frames"][k]; lo = max(sf - 4, 0); j = int(np.argmax(d[lo:sf + 4])) + lo + 1
        hard = d[j - 1] > 12
        note = "picture cut at %.3f s" % (j / fps) if hard else "no hard cut seen (dissolve, or the two shots look alike)"
        print("  clip %d starts: sound %.3f s, %s" % (k + 1, tl["audio_cuts"][k - 1], note))
    a48 = pcm(f); sr = 48000
    print("\nsound at each join (a short spike far above the level before it is an audible click):")
    for k, cut in enumerate(tl["audio_cuts"]):
        seg = a48[int(max(cut - 0.15, 0) * sr):int((cut + 0.05) * sr)]; before = a48[int(max(cut - 1.0, 0) * sr):int(max(cut - 0.2, 0) * sr)]
        peak = float(window_db(seg, sr).max()) if len(seg) else -120; base = db(before)
        print("  after clip %d (%.3f s): loudest 5 ms %.1f dB, the second before %.1f dB%s" % (
            k + 1, cut, peak, base, "   <-- CHECK" if (peak - base > 14 and peak > -45) else ""))
    times = [("title", 1.3)] + [("cue %d" % (n + 1), (c["t0"] + c["t1"]) / 2) for n, c in enumerate(cues)]
    for n, lb in enumerate(ep["labels"]):
        st = lb["at"] if "at" in lb else tl["start"][lb["clip"] - 1]
        times.append(("label %d" % (n + 1), st + 1.0))
    for j in ep["dissolve_into"]:
        times += [("dissolve %d a" % j, tl["start"][j - 1] + 1 / fps), ("dissolve %d b" % j, tl["start"][j - 1] + 4 / fps)]
    times.append(("end card", tl["end"] + 0.6))
    os.makedirs(os.path.join(work, "verify"), exist_ok=True); shots = []
    for name, t in sorted(times, key=lambda x: x[1]):
        idx = min(int(round(t * fps)), i["frames"] - 1); shots.append(frame_at(f, idx))
    per = 6
    for p in range(0, len(shots), per):
        strip(shots[p:p + per], os.path.join(work, "verify", "sheet_%d.png" % (p // per + 1)), height=640)
    print("\ncontact sheets in %s, frames in time order: %s" % (os.path.join(work, "verify"), ", ".join("%s@%.1fs" % (n, t) for n, t in sorted(times, key=lambda x: x[1]))))
    print("Look at every sheet: text readable on its background, nothing covering a face, outfits and colour consistent.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("probe", "audio", "transcribe", "render", "verify"):
        s = sub.add_parser(name); s.add_argument("episode"); s.add_argument("--work", required=True)
        if name == "transcribe":
            s.add_argument("--model", default="small.en")
    s = sub.add_parser("match-color"); s.add_argument("--src", required=True); s.add_argument("--ref", required=True); s.add_argument("--out", required=True)
    a = p.parse_args()
    {"probe": cmd_probe, "audio": cmd_audio, "transcribe": cmd_transcribe, "render": cmd_render, "verify": cmd_verify,
     "match-color": cmd_match_color}[a.cmd](a)


if __name__ == "__main__":
    main()
