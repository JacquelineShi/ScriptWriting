# Storyboard and video prompt formats (Jackie's TapNow pipeline)

Rules Jackie set while making EP. 02, EP. 03 and DU. 01 (2026-12-12 to 2026-12-16). Follow them for every
episode of either series without being told again. A worked example of the whole pack is
`episodes/du01/` (script.md, storyboard-prompts.md, video-prompts.md).

Pipeline: Claude writes the script, then the storyboard keyframe prompts (Seedream, text-to-image or
image-to-image in TapNow), then one image-to-video prompt per clip (Seedance in TapNow). Jackie
generates everything by hand and sends back the frames and clips.

## 1. Storyboard keyframe prompts (Output 2)

Language: Chinese, the way Jackie writes them. One fenced code block per frame so it copies in one
click. Reference wiring goes above the block, in a line starting "挂图：".

Shape of each prompt, in this order:

1. 开头一句：`竖屏 9:16，单幅静态画面，沿用系列细腻手绘 2D 画风【系列画风参考】。` For a later frame:
   `整幅画严格沿用【S1.1 定稿图】的画风、笔触、色调、环境、两人的长相、发型、服装和道具。`
2. 参考图的用途写死：
   - 角色图只管长相：`【Emma Front】只用于参考 Emma 的五官、发型和身材比例，不要沿用图中的衣服。`
     The character sheets wear different clothes from the episode and the models copy clothing from
     any attached person image. Only when a sheet's outfit is the episode outfit may it be referenced
     for clothes too (Adam in DU. 01).
3. 场景段：时间、地点、天气、机位（在哪一侧、平视、取到哪里：腰部以上双人中景 / 胸部以上单人中近景）、光、
   前景和背景里有什么、什么是虚化的。
4. 每个人物一段：在画面左还是右，穿什么（写出每一件），发型状态，手和身体在做什么，眼睛看向哪里，
   表情是什么，表情不是什么。
5. 结尾一句：画面聚焦什么，几张脸要清晰，哪个道具要和人一样清楚，`无手机、文字或拼格。`

Content rules:

- A still describes one moment. Each keyframe is the first frame of its video, so draw the state just
  before the action starts (he is already smoothing the plastic; she is already waiting), not the
  climax and not a sequence.
- No readable text anywhere: signs, price tags, screens. Information goes into dialogue.
- The first frame of an episode sets the location, the new character and the props. Generate it
  first. Later frames attach the approved previous frame as the main reference; character sheets
  are optional and face-only, added only if a face drifts.
- One frame per setup. A new angle in the same place is image-to-image from the approved frame.
- Screen direction: decide which way the characters walk and keep it. A character who leaves frame
  left comes back from frame left. Swap left/right between two-shots only when the action justifies
  it (he came back from the left, so he now stands on the left), and say so in the prompt.
- The prop the reversal depends on must be as clear as the faces in the first frame, so the viewer
  can look back and find it.
- Write wet/dry, day/night and other state changes explicitly per frame.

### Shot design across the episode (Jackie, 2026-12-16)

Before writing the keyframe prompts, lay out the shot list as a table: shot, size, angle, camera
move, what this shot is for. Then read the table top to bottom and check whether consecutive
shots are all the same setup (same side, same size, same two people in the same frame). On DU. 02
the first draft had four side-on waist-up two-shots in a row for 25 s; Jackie caught it.

- Short video is the medium: viewers' tolerance for one unchanging setup is low. A 20 to 25 s
  episode with four shots usually wants at least two different sizes and one change of angle.
- Vary by purpose, not for its own sake: a close single when a beat belongs to one face (her
  hesitation, his delight), a wide when the ending is about someone being left alone in space,
  a tracking two-shot when the point is two people moving together.
- A long take or a repeated setup is allowed when the story earns it (a deadpan hold, a scene
  that plays better uncut). Say why in the shot table; if there is no reason, change the shot.
- Keep screen direction and eyelines consistent across the changes, and plan the cut points
  (what ends one shot, what opens the next) at the same time.
- Singles are cheap: image-to-image from the approved two-shot, with the same frame as the
  reference. A new wide or a new angle is a new composition and may need more attempts.

### Storyboards for continuous shots (Jackie, 2026-12-17)

Storyboard frames do two jobs: they let Jackie see and approve the composition of every shot before
any video credit is spent, and some of them become the first frame of a video clip. Both matter;
never skip storyboards to save time. In a continuous moment (the same place, no time jump) the two
jobs split, because the video model decides where the characters walk, turn and stop, and a frame
made in advance cannot know that. DU. 02 learned this twice: S1.1 walked them to a kerb, and the
S1.2 and S1.3 frames made in advance no longer matched position, direction or background.

1. Make a storyboard frame for every shot up front, as now, so Jackie can read the whole episode.
2. The first shot of each continuous stretch (a new place, a time jump, the opening of a scene):
   its storyboard frame is also the video's first frame.
3. Later shots in the same continuous moment: their storyboard frame is a **composition reference
   only** (size, angle, who is left and right, expression). Label it so in the storyboard pack:
   `仅构图参考，首帧等上一条视频出来再做`. After the previous clip is generated:
   - same setup, action carrying on: use the previous clip's last frame as the first frame, no new
     image (export it with ffmpeg; check faces and hands are clean);
   - new size or angle (a close single, a wide): image-to-image with two references, the previous
     clip's last frame for position, background, weather and props, and the approved storyboard
     frame for composition and expression.
4. Before writing the next clip's video prompt, look at that last frame: where did they end up, which
   way do they face, what is in their hands, is the weather where the script expects. If they have
   run out of path (a kerb, a wall), the next clip stops them there.
5. Drift accumulates when each clip starts from the previous one. Every one or two clips, compare
   faces and clothes with the first approved frame; if a face drifts, add the character sheet back,
   face only.
6. Better still, plan it in the shot list: end a walking shot on a stop, or cut to a different size
   or angle so the background does not have to match exactly.

Generation therefore runs one clip at a time within a continuous stretch. Tell Jackie which frames
are composition-only when delivering the storyboard pack.

After Jackie sends a generated frame: look at it, then adapt the later prompts and the script to what
the model actually drew (DU. 01: the backpack came out as a crossbody satchel, which was better, so
the script and the later frames switched to it). Do not fight a good accident.

## 2. Image-to-video prompts (Output 3)

Language: English. Exactly this layout per clip. **Everything from the clip title down to the Sound
line goes inside one fenced code block**, so Jackie copies the whole clip in one click (Jackie,
2026-12-16). Outside the block, above it, only a markdown heading with the clip name for
navigation. Each TapNow node has one image attached, its own storyboard frame, so it is always
`{{Image 1}}`.

    ### S1.2 · [Location, beat] · [global start]–[global end]

    ```
    S1.2 · [Location, beat] · [global start]–[global end]

    Length: 5 s (final cut uses the first 4.5 s) · Format: vertical 9:16

    Storyboard frame: {{Image 1}} (first frame)

    References: none. The storyboard frame is the only reference for the characters.

    Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on
    cold-press paper grain, fine pencil contour, flat-lit matte brushwork, crisp clean edges, no
    glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting
    style and palette. Emma and Adam are exactly the people in the storyboard frame: same faces,
    hair, body proportions, outfits and [props]. Take all of it from the image. Do not redesign,
    recolor or restyle anything about them. One continuous shot, camera [static / tracking ...]: no
    cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions.

    Setting held throughout: [place, weather, exactly as framed in the storyboard. Who is on which
    side, pose, what is in their hands, expression. Nothing about faces, hair or clothes.]

    Transition in: no fade. The clip opens on action: [what is already moving in frame one].

    [0:00–0:01.5] [action, eyeline, expression change]
    [0:01.5–0:02.5] [delivery note]: "[exact line]"
    ...
    [x–y] Transition out: [the last thing that happens before the cut]
    [y–end] Hold. End on that.

    Sound: [ambience, synced effects, each voice with a delivery note (natural American English),
    what is absent]. No music, no narration.
    ```

The same applies to storyboard keyframe prompts: the text Jackie pastes is one block; reference
wiring that she does by hand (which image to attach) stays outside it as a "挂图：" line.

Rules:

- The storyboard frame is the only reference. Do not attach character sheets to video prompts: it
  made the model copy the sheets' outfits (EP. 03). Do not describe faces, hair, clothes or colours
  in words either: once the frame is right, text only competes with it. Keep only what motion needs
  as its starting point: positions, poses, hands, props held, expressions.
- Exception: a character who is not in the frame but enters. Describe the minimum (an arm in the
  same wet navy sleeve he wears in the earlier frames) and keep the face out of frame if possible.
- Local timecodes in square brackets; global position in the title. Generate 1 to 2 s longer than
  the final cut and make the last beat a hold, so the editor has room.
- Every clip states Transition in and Transition out. After the prompts, give one cut table: each
  cut, the outgoing last image, the incoming first image. The two sides must match in position,
  hand and prop state, eyeline and screen direction.
- Prefer an elliptical cut over a hard action: cut from the reach to the result (the poncho already
  on the bag) rather than generating fiddly hand work with transparent plastic.
- Dialogue is voiced by the video model. Use common words the model can pronounce. Seedance said
  "ponomas" for "ponchos" (DU. 01, 2026-12-16); the line became "raincoats". Avoid rare nouns,
  brand names and unusual proper names in spoken lines, or test them first.
- Every line gets a delivery note in the beat where it is spoken. The Sound line carries each character's fixed voice description (see Voice consistency below), identical in every clip.

### Voice consistency across clips (Jackie, 2026-12-16)

Each clip is generated on its own and the model re-guesses every voice from the picture and the
words in the prompt; in DU. 02 Emma's voice changed between S1.1 and S1.2. Three rules:

- **Voice reference audio.** TapNow's Seedance node takes up to 3 audio references (the music-note
  slot in "Select references from canvas", next to 9 images and 3 videos). Once a clip has a voice
  Jackie likes, cut a clean 2 to 4 s sample of each speaking character from it (ffmpeg with `-ss`
  before `-i`, so the fades land on the cut), check it by transcription, save it under
  `episodes/<ep>/voice_refs/`, and send it to Jackie. Emma's reference should come from the
  earliest approved episode so she sounds the same across episodes. Avoid samples with music;
  ambience from the scene is acceptable for the same location, cleaner samples are better indoors.
- **Wire it in the prompt**, right after the References line, inside the copy block:
  `Voice references: {{Audio 1}} is Emma's voice and {{Audio 2}} is Adam's voice. Each character
  speaks in exactly the timbre, pitch and accent of their reference; do not change either voice.
  The delivery notes below change only the tone, never the voice.` Attach only the voices that
  speak in that clip, in the order the line names them. Tell Jackie to replace `{{Audio N}}` with
  the tags TapNow inserts if they differ.
- **One fixed voice description per character, word for word in every clip's Sound line**, e.g.
  `Emma's voice exactly as in her voice reference (a woman in her early thirties, warm mid-low,
  natural American English)`. Put tone (firm, dry, delighted) in the timed beat where the line is
  spoken, never in the voice description: changing adjectives there invites the model to change
  the voice.

If a voice still drifts: regenerate, or swap the voice in the edit with a speech-to-speech voice
changer (keeps delivery and lip timing). The second is post-production; offer it, do not assume it.

## 3. Reviewing generated clips

Claude cannot hear. To check what a clip actually says, transcribe it:

```bash
python3 -m venv "$SCRATCH/venv" && "$SCRATCH/venv/bin/pip" install -q faster-whisper
ffmpeg -v error -y -i clip.mp4 -ac 1 -ar 16000 clip.wav
```

Load the wav into a numpy float array and pass the array to `WhisperModel("small.en").transcribe(...,
word_timestamps=True)`; passing the file path failed on an `av` version mismatch. Report each line as
heard, with timings, and flag mispronounced words. For picture, sample frames with ffmpeg.
