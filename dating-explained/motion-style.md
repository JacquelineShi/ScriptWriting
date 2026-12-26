# Dating, Explained. motion style · 动作写法

Jackie, 2026-12-19: every image-to-video prompt for Dating, Explained. is written this way.
It comes from comparing EP1 (lively) with the first two takes of EP2 (stiff). The difference
was not the style paragraph: it was that EP1 wrote every beat as choreography.

This guide is for Dating, Explained. only. Love & Other Uncertainties is a different series,
a delicate romance drama; do not write it in this exaggerated way (Jackie, 2026-12-19).

Jackie，2026-12-19：Dating, Explained. 每一集的视频提示词都按这里写。来源是对比第一集（灵动）
和第二集前两条（僵）。差别不在风格那一段，而在每一拍是不是写成了有冲力的编排动作。

只适用于 Dating, Explained.。Love & Other Uncertainties 是完全不同的系列，是细腻的爱情 drama，
不能用这种夸张的写法。

## 中文速览

- 开头放固定的动作段（下面原文照抄），再加一行本集的画风，再写人物和道具。
- 每个时间段都写成编排：角色做大的、有冲力的动作，上一个动作的惯性带出下一个。
- 镜头一直在动：跟拍、环绕、推近、拉远、俯冲，跟着动作的节奏走。
- 环境从第一帧就在动：风、头发、围巾、衣摆、落叶、鸟。
- 人物也从第一帧就在做动作，第一秒内接上下一个动作，开头不浪费时间（Jackie，2026-12-25）。只有头发和围巾在飘不算。
- 节奏有反差：加速、急停、定格一拍。
- 每个情绪节点写明表情和它怎么变，靠脸讲的那一拍要写推特写。每一拍先写角色此刻的情绪，再写把它演出来的动作和表情（Jackie，2026-12-26），细则在 production skill 的 "Emotion first"。
- 道具写一次规则（比如“底座始终在地上，不会飘”），避免模型自己发挥。
- 不要用写实逻辑去审：只查会让模型看不懂的矛盾。
- 视频提示词用中文写；写之前先列动作时间表，算清楚每个动作要几秒，塞不下就删动作或加长，不硬挤（Jackie，2026-12-25）。做法见 production skill 的 "Pacing" 一节。

## 1. The fixed motion paragraph

Paste this right after the look line, unchanged:

```
Fluid, continuous, choreographed motion: every action is carried by the momentum of the one before; full follow-through on hair, clothing, scarves and coat hems; smear frames on fast moves; anticipation, squash and stretch, speed ramps. One continuous take, no cuts. No dialogue, no text anywhere, no morphing.
```

Drop "One continuous take, no cuts" for a clip that is one of several.

## 2. The look line

The look comes from the approved start and end frames; this line only names it so the video
model does not drift. Then state: "Style, faces and clothes follow the start frame throughout."

```
Mature, flat 2D editorial illustration style of the start and end frames: fluid tapered brush-like linework, a few bold flat colour blocks with strong contrast, bright clear daylight, subtle paper grain. The events are surreal and exaggerated; the people stay adult and understated. Not Ghibli or Miyazaki, not shoujo anime, not Disney.
```

Bright, never a dark night mood (Jackie, 2026-12-19: night looks oppressive).

## 2a. Adult look (from EP03 on)

Jackie, 2026-12-19: EP02 came out looking like a Miyazaki film, not as adult as EP1. EP02
shipped as it is; from EP03 on, frames and video prompts hold these four points.

Jackie，2026-12-19：EP02 看起来像宫崎骏，没有 EP1 成熟。EP02 照发，从 EP03 起首尾帧和视频提示词都守这四点。

- **Face**: her EP1 face. A longer oval face with defined cheekbones, narrow phoenix eyes that
  lift at the outer corners, small dark irises, straight thin brows under the bangs, a small
  mouth, tall adult proportions (about eight heads). No round face, no big sparkly eyes, no
  heavy lashes, no blush. Write this in every frame prompt, even with a reference attached.
- **Expressions**: understated. Name the emotion and its change, but in an adult register: a
  small smile, eyes lowering, the smile falling away, a held breath. Carry big feelings in the
  body and the motion, not in a wide-open cartoon mouth. Avoid words like "laughing",
  "thrilled", "gasps", "eyes wide", "playful" for her face.
- **Backgrounds**: modern New York reduced to a few flat planes and silhouettes. Not a
  European storybook town (stone facades, mansard roofs, old lamp posts).
- **Colour**: bright, but graphic: a few saturated flat colours with strong contrast, a clear
  sky blue, and a warm accent where the episode has one (her red scarf up to EP06; from EP07
  on her outfit and its colour are chosen per episode). Not pastel or watercolour.

Seedream pulls toward a cute, Disney or Ghibli look (Jackie found it "too Disney-like" before
EP02, and EP02's Seedream frames drifted that way). Whatever image model is used, spell the
four points out in the frame prompt and compare the result against an EP1 frame before
generating video.

## 3. Characters and props block

After the motion paragraph, one line per character and per recurring prop: hair, clothes,
signature accent (for example her red scarf in EP01 to EP06), and how they behave ("every smile is open and sincere, never
sly"). For a prop the model tends to misread, write the rule once: "It grows taller from the
ground like a column; its base stays on the ground, it never floats."

### Recurring couple (from EP06 on)

Jackie, 2026-12-25: the two people of EP04 are the fixed leads of this series, so followers
recognise them. Reference for image prompts: `characters/her-sheet.webp`
and `characters/him-sheet.webp`. Video prompts attach only the approved start and end frames.

Jackie, 2026-12-26: the people are fixed, their clothes are not. The red scarf only helps
viewers who already know the series; it does nothing for a new viewer and does not always
look good.

- Fixed in every episode: each person's face, hair and build, as on the sheets.
  - Her: long black hair with blunt bangs.
  - Him: tousled dark brown hair, thick eyebrows.
- Chosen per episode: what they wear. Settle it with Jackie when the script is written, then
  write it out in the script and in every prompt. She does not need a touch of red every time
  either; that depends on the episode.
- In an image prompt, attach the character sheet and say on its line that it controls facial
  features and body shape only, not clothes. The sheets show the EP04 outfits, and a model
  copies the clothes of any person reference unless told not to.
- Outfits so far. EP04 and EP06: her black turtleneck, red scarf and gold hoop earrings; his
  navy suit, white shirt and dark red tie. EP07: her red dress with the gold hoops; his suit
  as before.

Jackie，2026-12-25：EP04 的两个人是这个系列的固定男女主，老粉一眼认得出。

Jackie，2026-12-26：人物固定，衣服可换。脸、发型、体型每集不变，衣服每集定，写进剧本和每一条提示词。
也不一定每集都要一抹红，看情况。出图时挂设定图，写明只管五官和体型，不管衣服。

## 4. Writing each time window

Each window is choreography, not a list of events.

- **Big, momentum-driven actions.** Not "she takes the rose" but "he flicks the rose up, it
  spins through the air, she catches it in both hands; he twirls her out of her chair and she
  lands on her toes on the pedestal". A character who only stands and receives things reads stiff.
- **The camera always moves with the action**: tracks, cranes, orbits, pushes in, pulls back,
  races alongside, falls away. Say how and when.
- **The world moves from the first frame**: breeze in hair and scarf, leaves drifting, birds
  taking off. A static first second looks like a still.
- **A character acts from the first frame** (Jackie, 2026-12-25): the start frame catches an
  action halfway and the next action follows within the first second. Moving hair or a scarf
  alone is not enough: EP06 opened that way and its first second had to be cut.
- **Speed contrast**: build (faster and faster), then a hard stop, then one beat of stillness.
  Name the pace: "The pace keeps accelerating until 0:17, then stops dead."
- **Expressions at every emotional beat, and how they change**, in the adult register of 2a:
  "her smile falls away, she holds her breath". The model keeps the last emotion it was told; it never invents the turn.
  Name the feeling itself before the action and the face (Jackie, 2026-12-26): a pose is not an
  emotion. The rule is "Emotion first" in the production skill, Output 3.
  When a face carries the beat, write the camera: "the camera pushes in to a close-up of her face".
- **Order inside a beat follows perception**: she notices, opens her eyes, then the smile drops.
- **Last window settles on the end frame**: describe what the end frame shows, in its words.
- **Sound line**: write it the way EP03 Ghosting did (Jackie, 2026-12-25). Open with
  "Sound: no music, sound effects only." and then list the sounds in the order of the actions,
  each described by what makes it and how long it runs, so it lasts as long as its action:
  "a long squeak down the pane", "one loud kiss", "slow, straining wing beats that keep going".
  Silence is written only at the one or two moments that need it. No ambience and no machine
  hum (the conveyor hum under EP06 take 2 was very distracting). No blanket rule such as
  "short and clean" or "silent the rest of the time": it could cut a big action's sound off.
  Music in the generation or added later: Jackie has not decided. With music baked in, a
  picture edit breaks the music (Situationship, EP06).

## 4a. Prompt layout

Jackie, 2026-12-22: video prompts for this series use the layout she set on 2026-12-15
(full examples in `episodes/ep03/tapnow-video-prompts-v6.md`). In this order:
title with the clip and its timecode in the film; Length and Format; start and end frame;
`Prompt` with the style paragraph and one line per character; `Setting held throughout`;
`Transition in` (what is already happening on the first frame); beats as `[0:00–0:02]`, each
with its camera; the last beat marked `Transition out` (what the picture and sound are doing
just before the cut); `Sound`. An episode made of several clips also gets a cut-by-cut table.

The templates for both image and video prompts are in `.claude/skills/dating-story-production/SKILL.md`, Output 2 and Output 3.

Jackie，2026-12-22：这个系列的视频提示词也用她 12 月 15 日定的格式，顺序如上。一集分几段的，再加一张转场总表。

## 5. What to check, and what not to

Check, before handing over a prompt:
- every recurring character and prop is tied to the reference, with hair, clothes and accent;
- every emotional beat has an expression, and face beats have a close-up;
- no two instructions that cannot both happen (standing while gripping the rim at her feet),
  and nothing that contradicts the start or end frame.

Do not check for real-world plausibility: the series is surreal on purpose. Push
exaggeration up, never down (do not shrink gifts so they "fit").

## 6. Risk

Dense choreography can morph. If one window comes out mushy, simplify that window's action
and run the whole take again; never regenerate one segment alone, because it will not cut
together naturally.

## Worked example

EP02 Love Bombing, the version Jackie approved: `dating-explained/ep02-love-bombing.md`.
