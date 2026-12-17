---
name: dating-story-post-production
description: Finish an episode of Love & Other Uncertainties (Bondary Originals' animated dating series with Emma and Ben) once its scene clips are generated - join the clips in order, find and fix pops at the cuts and drifting sync, match colour between clips, add subtitles, the opening title and optional on-screen text, the 1-second end card, and make the cover image. Use whenever the user uploads generated scene clips for this series, or asks to stitch, join, assemble or export an episode, add subtitles, fix a noise or colour jump at a cut, or make the cover, thumbnail or end card, even if they only ask for one of these steps. Scripts and storyboard/video prompts belong to dating-story-production, and captions and hashtags to bondary-content-writing.
compatibility: Needs a shell with ffmpeg, Python 3 (numpy, Pillow), Node with Playwright and Chromium, and for subtitles `pip install faster-whisper` with network access to download its speech model.
---

# Bondary animated series: post-production (Love & Other Uncertainties; Dating, Unfortunately.)

The clips come from a video generator (TapNow) one scene at a time. Each clip is fine on its own; the problems appear where they meet. Most of the work here is making the joins invisible, then dressing the film in the series' text and stills. Regenerating a clip costs the user credits, so fix what can be fixed in post and ask before suggesting a new generation.

## What to deliver

Unless the user asks otherwise, deliver these five files, named by episode (`EP02_...`):

1. the finished video with subtitles
2. the same video without subtitles
3. the subtitle file (`.srt`), which the user can import into CapCut/剪映 to restyle
4. the cover image, 1080x1920
5. the end card, 1080x1920

## The series' fixed choices

These were decided with the user; keep them unless she changes them.

- **Opening title.** The series label and episode title sit over the first shot from frame one and fade out by 2.6 s. Viewers in the feed see the video from its first frame, so the title must be on the opening beat itself, not on a separate title screen.
- **Subtitles.** White Satoshi with a dark edge, low in the frame. Plain white text disappears on white tablecloths and bedsheets, so the edge stays. A character's inner voice is set in italics, so someone watching muted can tell a thought from a spoken line.
- **On-screen text is optional.** Months ("March", "Late April"), places, "Three weeks later": white Playfair Display at the top of the frame, about 2.4 s, only when the script calls for it. The default is none.
- **End card.** 1 second, after the last shot, silent.
- **Cover.** Uses the same layout as every episode's cover, with a character's face and a clear expression: the user found that a thumbnail of only graphics and letters does not make people tap. The cover is never shown in the video, not even for one frame: playback starts on Scene 1. The user uploads it as a separate image when scheduling, in Metricool's post editor: the three dots on the attached video, then **Upload video thumbnail** (a separate image file). **Select cover** next to it only picks a frame from inside the video. Metricool's help page says TikTok uses an uploaded image only for Business accounts; Instagram Reels take it on any account. Adding the cover in CapCut/剪映 instead makes it blurry.
  - `"cover_first_frame": true` in `episode.json` puts the cover on frame 0 of the video (one frame, about 40 ms) for platforms where only a frame can be chosen. The user turned this down on EP03 (2026-12-15): she notices the flash at the start and on every loop. Leave it off unless she asks for it.
- **Style.** Never describe or change the art style; the clips are the style.

## Before you start

Collect, from the user or the conversation:

- the clips, in screen order (ask if the order is not obvious; do not guess from file names alone)
- the episode number and the title as two lines (the second line is the pink italic one)
- which lines are inner voice, from the approved script
- any on-screen text the script calls for, and on which clip
- the picture for the cover (see step 5)

Work in a fresh folder, and copy this skill's `scripts/` path into a variable; every command below takes the episode file and `--work <folder>`.

## The episode file

Write `episode.json` next to the work folder. Clip paths may be absolute or relative to the file.

```json
{
  "episode": 2,
  "title": ["The Man Who", "Always Comes Back"],
  "clips": ["clips/scene_1.mp4", "clips/scene_2.mp4", "clips/scene_3.mp4"],
  "labels": [{"text": "March", "clip": 1}, {"text": "April", "clip": 2}],
  "dissolve_into": [],
  "pop_fix": "auto",
  "end_card_seconds": 1.0,
  "cover_first_frame": false,
  "cover": {"art": "cover_art.png", "zoom": 1.2, "x": -196, "y": -400, "top_scrim": 0.45}
}
```

- `series` and `cta`: the series label and the end-card line. Leave both out for Love & Other Uncertainties (defaults: "LOVE & OTHER UNCERTAINTIES" and "follow for more stories of love and its uncertainties"). For **Dating, Unfortunately.** always set `"series": "DATING, UNFORTUNATELY."` and the CTA Jackie chose; never show the Love & Other Uncertainties name on a Dating, Unfortunately. episode. Any CTA other than the default is set as text on `assets/end_card_blank.png` (the same card with the old line painted out) in the same Satoshi 34.6 px, `#6a7182`. Dating, Unfortunately. titles are the mini-series and the part, e.g. `["The Cheap Man", "Part 1"]`; work in `episodes/duNN/post/` and name the delivered files `DUNN_...` so they do not collide with the drama series' `EPNN_...`.
- `cover_first_frame`: off by default and off for this user (see "Cover" above). When on, it puts the cover on frame 0 of both finished videos and needs the cover rendered first (step 4).

- `labels`: leave empty unless the script has on-screen text. `"clip": N` shows it when clip N starts; use `"at": seconds` for any other moment, and `"seconds"` to change how long it stays.
- `dissolve_into`: clip numbers that should dissolve in (about 0.25 s) instead of cutting; see step 1.
- `pop_fix`: `"auto"` silences the last 0.1 s of any clip that ends in a pop; a list of clip numbers forces it.
- `cover`: `art` is the picture; `zoom`, `x`, `y` place it on the 1080x1920 canvas (the bottom third is covered by the title block, so the face belongs in the upper two thirds); `top_scrim` darkens the top edge when it is too bright for the white "BONDARY ORIGINALS" line.

## Step 1: inspect the clips

```bash
python3 $S/post.py probe episode.json --work work
```

It prints each clip's size and frame rate, how much shorter its picture is than its sound, whether it ends in a pop, and the colour on both sides of every join. It writes `work/probe/clip_NN.png` (eight frames across each clip) and `join_AA_BB.png` (the frames either side of each cut). Look at every picture, because the numbers cannot see what matters most:

- **Order.** Do the clips tell the story in the script's order? If the user sends an extra clip, find where it belongs from its first and last frames.
- **Wardrobe and props.** A character must wear the same thing throughout a continuous moment. Generators drift: in EP02 a close-up showed a rust sweater cuff while the next shot had an olive coat. A small region like a cuff can be recoloured to match (mask it by colour, keep only the region touching the frame edge, check a few frames); a whole outfit cannot. If it cannot be fixed in post, tell the user and let her decide whether to regenerate.
- **Colour between clips of the same setting.** If two consecutive clips show the same place but one is cooler or greyer (in the probe numbers, more than about 3 per channel or 4 in saturation), match the later clip to the end of the earlier one:

  ```bash
  python3 $S/post.py match-color --src scene_6.mp4 --ref scene_5.mp4 --out work/scene_6_matched.mp4
  ```

  Put the new file in `episode.json` in place of the original and look at its middle and last frames: skin should still look natural. Large colour differences between different scenes are intended; leave them.
- **Framing jumps.** When a clip continues the previous one but starts slightly closer or wider, the cut jumps. Add its number to `dissolve_into`.

## Step 2: join the sound

```bash
python3 $S/post.py audio episode.json --work work
```

Two problems are handled here, both caused by how each clip was generated, not by the joining:

- **Pops.** Some clips end with a burst of 20 ms or so in their last 0.1 s. Alone it is inaudible, because the clip ends; once the next clip follows, it lands on the cut and sounds like a bad join. The script finds these and silences the last 0.1 s of those clips.
- **Drift.** Each clip's picture is a few frames shorter than its sound. Joined naively, the sound runs later and later (about 0.2 s by the end of EP02, enough to see on lips). The script plans every clip's picture to the length of its own sound; `render` uses that plan.

## Step 2b: clean the generated sound (hum, and no echo in its place)

Do this on every episode, before subtitles, on each cut piece. The full reasoning is under "Hum in generated audio" below; the procedure is:

1. **Measure, do not guess.** Average the spectrum of a speech-free stretch of each clip and list narrow peaks more than about 9 dB above their neighbourhood. Fixed tones that recur across clips (DU. 02: 200, 600, 800, 1000 Hz) are the hum. Rain, traffic and room tone are broadband and are not.
2. **Notch only those tones**, with `scripts/denotch.py piece.mov piece.wav 200,600,800,1000 20`: wide (Q about 20), single causal pass, 60 Hz high-pass, nothing else. Then re-mux the wav into the piece.
3. **Prove the filter cannot ring before you use it.** Run a 300 ms tone burst 10 to 20 Hz away from each notch through the exact filter chain and read the level 50, 100 and 200 ms after the burst and 50 ms before it, relative to the burst. Anything above about 40 dB down at 50 ms, or any energy before the burst, will be heard as an echo. The chain in `denotch.py` passes this test; a narrower notch or a zero-phase (`filtfilt`) pass does not.
4. **No broadband noise reduction** by default. It lowers the floor between lines and exposes the room tail inside the generated voices, which also reads as echo.
5. **Check what came out:** tone levels before and after on the same quiet stretch; the speech-tail envelope after a line end, which must match the original to within a dB or two; a fresh transcription of every line.
6. **Tell Jackie what to listen for**, since Claude cannot hear: whether the hum is gone, and whether any line now has a tail or pre-echo. If she hears either, widen or drop a notch rather than add processing.

## Step 3: subtitles

```bash
pip install faster-whisper      # once per session
python3 $S/post.py transcribe episode.json --work work
```

This recognises the dialogue with word timings, splits it into one sentence per subtitle, and times each line so it never appears on the shot before a cut. It writes `work/cues.json` and the `.srt`. Then edit `cues.json` by hand against the approved script:

- fix misheard words and punctuation (the recogniser sometimes turns a statement into a question); words it was unsure of are listed under `unsure_words`
- set `"inner": true` on inner-voice lines, and apply the subtitle rules below (tags for messages, italics for voices through a phone, captions for story sounds)
- keep lines the clips contain even if the script does not (the generator sometimes adds dialogue), and tell the user which ones

You cannot hear the audio. Say so, and ask the user to watch once and confirm that the subtitles match the voices and lips. If the speech model cannot be downloaded, write `cues.json` yourself from the script, using the times where each line's sound starts (the probe and the audio join tell you where clips start).

### Subtitle rules: who is speaking, and what a muted viewer would miss

Many people watch with the sound off. Every line has to say not only what is said but where the voice comes from, and story sounds have to be written out. The user set these rules on EP03 (2026-12-15).

| What is heard | How it is set | Example cue |
|---|---|---|
| A character speaking in the scene | upright, no tag | `{"text": "One sec."}` |
| A character recording a voice message on screen | upright, tag above | `{"text": "Hey. How's your week?", "tag": "Emma · voice message"}` |
| A voice heard through a phone (a voice message playing, a video message, a call) | italic, tag above | `{"text": "Ha, nice. Thank you.", "inner": true, "tag": "Theo · voice message"}` |
| A character's inner voice | italic, no tag | `{"text": "...", "inner": true}` |
| A sound or an action the story depends on | italic, in parentheses | `{"text": "(phone buzzing)", "inner": true, "sfx": true}`, `"(deleted)"`, `"(sent)"`, `"(camera click)"`, `"(photo sent)"` |

- **Italic means "not said aloud in the scene"**: a voice through a phone, a thought, a sound. A character on screen recording a message speaks aloud, so that line stays upright and only gets the tag.
- **Tags** are `Name · voice message` or `Name · video message` (rendered in small letter-spaced capitals above the line). They let a muted viewer tell a message from a spoken line, and make a later line that repeats it (someone imitating it) read as a repeat.
- **One message, one tag.** When a message runs over two cues only because of length, keep both tagged; when it is short enough, merge it into one cue so the tag appears once.
- **Sound and action captions** only where a muted viewer would otherwise miss a story beat: a phone buzzing that a character ignores, a voice message deleted before it is sent and the shorter one that is sent instead, a photo taken and sent as a reply. Not for every sound, and not for a send that the tag already makes clear. Keep them short and lowercase, and say what was sent when the picture does not: `(phone buzzing)`, `(deleted)`, `(sent)`, `(camera click)`, `(photo sent)`.
- **Check every phone action before rendering.** List each moment a character uses a phone, from the script and from the clips: recording, deleting, sending, taking a photo, sending it, a message arriving, a buzz ignored, a screen turned face-down or switched off. For each one, decide how a muted viewer learns it: from the picture, from a tag, or from a caption. In EP03 the photo Emma takes and sends as her reply was missed on the first pass, and it is the beat that answers him.
- **Captions must match the clip.** Write a sound caption only where the sound is in the audio. A phone vibration is a steady tone of about 170 to 180 Hz whose pitch hardly moves (speech moves by tens of Hz); find it in the audio rather than in the script, because generated clips add buzzes the script does not have and leave out ones it does. Speech recognition sometimes transcribes a buzz as "Hm…": delete that cue.
- **Timing.** A sound caption starts with the sound and stays at least about 1.2 s. An action caption follows its action (`(deleted)` once the thumb has cancelled, `(sent)` as the phone comes down). When two story sounds come less than a second apart (a photo sent, then the reply buzzing), start the first caption on the cut or slightly before its sound so each gets about a second. No cue overlaps the next one. Short clicks and whooshes show best in the band above about 2.5 kHz: look for a short jump there over the 0.2 s before it.
- The `.srt` keeps the tag as a `[Name · voice message]` line and italics as `<i>…</i>`, so the user can restyle it in CapCut/剪映.

## Step 4: text, end card and cover

```bash
node $S/render.js overlays episode.json --work work     # subtitles, opening title, on-screen text
node $S/render.js endcard  episode.json --work work
node $S/render.js cover    episode.json --work work
```

Run `overlays` again whenever `cues.json` or the labels change. Long titles shrink automatically to fit.

**Choosing the cover picture.** Make the cover last, from what is actually in the finished film. Its outfit and setting must match the video: a storyboard frame made before generation may show clothes the clips no longer have (EP02's first cover showed a sweater that became a coat, and had to be redone). Prefer an approved still or a frame from the final clips that shows a face and an expression, and avoid a composition that repeats the previous episode's cover. A still from the user is sharper than a video frame; ask for one if she has it. Remove brand logos visible in the picture (a laptop lid, for example). Then look at the result: the face must sit in the upper two thirds, and on TikTok's profile grid the cover is cropped to about 3:4 from the centre, so keep the face and title away from the top and bottom edges.

## Step 5: render and check

```bash
python3 $S/post.py render episode.json --work work
python3 $S/post.py verify episode.json --work work
```

`verify` compares every picture cut with its sound cut (they should agree within about one frame; a dissolve or two similar shots shows no hard cut, which is fine), measures the sound at every join, and writes contact sheets to `work/verify/` with a frame for the title, every subtitle, every label, each dissolve and the end card. Look at every sheet before delivering: text readable on its background, nothing covering a face, wardrobe and colour consistent across cuts.

## Delivering

Send the five files from `work/out/`. Then mention, briefly:

- that the user should watch it once with sound, since you cannot hear it
- that the cover goes in as the thumbnail, not into the video. In Metricool: the three dots on the attached video, then **Upload video thumbnail** (not Select cover, which only picks a frame). On TikTok a custom image may need a Business account, otherwise a frame of the video is used. Platforms change these options, so check current help pages rather than relying on this.
- for captions and hashtags, use the `bondary-content-writing` skill

## Hum in generated audio: what was learned (DU. 02, 2026-12-17)

Seedance clips can carry a steady whine or hum under the dialogue: fixed tones, most often at about 800 and 1000 Hz, sometimes also 100, 200, 600 and 1400 Hz. Jackie heard it clearly on DU. 02 and noticed it had been in earlier episodes too. Check every episode for it before delivering:

- Find the tones: average the spectrum over a speech-free stretch of each clip and list narrow peaks more than about 9 dB above their neighbourhood. Tones that recur across clips are the hum; broadband rain is not.
- Remove them per clip with `scripts/denotch.py in.mov out.wav freqs [Q]` (needs `scipy`): one causal pass of notches at Q about 20 (40 to 50 Hz wide at 800 to 1000 Hz), plus a 60 Hz high-pass. Notch only the tones that are clearly there (on DU. 02: 200, 600, 800, 1000 Hz). Nothing else.
- **Notches must be wide and single-pass.** The first attempt used Q = f/5 (about 5 Hz wide) applied zero-phase twice: such a filter rings for over 100 ms before and after every syllable with energy near the notch, only 15 to 35 dB under the voice, and Jackie heard it as an echo on every line. At Q 20, one causal pass, the ring is gone within 50 ms and there is no pre-ring. Test any new filter chain on a tone burst next to the notch before using it.
- **Do not add broadband noise reduction** (`scripts/dehum.py` does; keep it only for a clip whose floor is unbearable): it lowers the floor between lines and exposes the room tail baked into generated voices.
- Re-transcribe afterwards to confirm every line survived. Normalise the joined film with `loudnorm=I=-16:TP=-1.5:LRA=11`.
## When something goes wrong

- **Clips of different sizes or frame rates.** `probe` warns; `render` scales everything to the first clip.
- **Delivering 1080x1920 from 720x1280 clips.** Upscale every clip first (`ffmpeg -i in.mp4 -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 14 -preset slow -c:a copy out.mp4`) and point `episode.json` at the upscaled files. The overlays, the end card and the cover frame then render at 1080 and stay sharp; upscaling the finished 720 video instead would soften the text.
- **A pop the script missed, or one it should leave alone** (a deliberate sound right at the end, like a message tone): set `pop_fix` to the list of clip numbers that need it.
- **`faster-whisper` fails with an error about `metadata_errors`.** The script already decodes the audio with ffmpeg to avoid this; if a newer version fails another way, decode to a float array the same way and pass the array.
- **Layout adjustments.** Sizes, colours and positions of every element are in `references/layout.md`, with the reasons behind them.
