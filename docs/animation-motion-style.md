# Animation motion style · 动画动作写法

Jackie, 2026-12-19: every image-to-video prompt for our animated series is written this way.
It comes from comparing Dating, Explained. EP1 (lively) with the first two takes of EP2 (stiff).
The difference was not the style paragraph: it was that EP1 wrote every beat as choreography.

Jackie，2026-12-19：以后所有动画片的视频提示词都按这里写。来源是对比 Dating, Explained. 第一集（灵动）
和第二集前两条（僵）。差别不在风格那一段，而在每一拍是不是写成了有冲力的编排动作。

## 中文速览

- 开头放固定的动作段（下面原文照抄），再加一行本集的画风，再写人物和道具。
- 每个时间段都写成编排：角色做大的、有冲力的动作，上一个动作的惯性带出下一个。
- 镜头一直在动：跟拍、环绕、推近、拉远、俯冲，跟着动作的节奏走。
- 环境从第一帧就在动：风、头发、围巾、衣摆、落叶、鸟。
- 节奏有反差：加速、急停、定格一拍。
- 每个情绪节点写明表情和它怎么变，靠脸讲的那一拍要写推特写。
- 道具写一次规则（比如“底座始终在地上，不会飘”），避免模型自己发挥。
- 不要用写实逻辑去审：只查会让模型看不懂的矛盾。

## 1. The fixed motion paragraph (all animated series)

Paste this right after the look line, unchanged:

```
Fluid, continuous, choreographed motion: every action is carried by the momentum of the one before; full follow-through on hair, clothing, scarves and coat hems; smear frames on fast moves; anticipation, squash and stretch, speed ramps. One continuous take, no cuts. No dialogue, no text anywhere, no morphing.
```

Drop "One continuous take, no cuts" for a clip that is one of several, and "No dialogue" for
a series with dialogue (Love & Other Uncertainties).

## 2. The look line (per series)

The look comes from the approved start and end frames; this line only names it so the video
model does not drift. Then state: "Style, faces and clothes follow the start frame throughout."

- **Dating, Explained.**: `Flat 2D hand-drawn animation in the light, airy editorial style of the start and end frames: fluid tapered brush-like linework, flat colour blocks, soft daylight, subtle paper grain. Surreal, exaggerated, playful.` Bright, never a dark night mood (Jackie, 2026-12-19: night looks oppressive).
- **Love & Other Uncertainties**: describe the approved frames' look in one line; the motion
  craft below applies, at a naturalistic scale (no surreal events).

## 3. Characters and props block

After the motion paragraph, one line per character and per recurring prop: hair, clothes,
signature accent (her red scarf), and how they behave ("every smile is open and sincere, never
sly"). For a prop the model tends to misread, write the rule once: "It grows taller from the
ground like a column; its base stays on the ground, it never floats."

## 4. Writing each time window

Each window is choreography, not a list of events.

- **Big, momentum-driven actions.** Not "she takes the rose" but "he flicks the rose up, it
  spins through the air, she catches it in both hands; he twirls her out of her chair and she
  lands on her toes on the pedestal". A character who only stands and receives things reads stiff.
- **The camera always moves with the action**: tracks, cranes, orbits, pushes in, pulls back,
  races alongside, falls away. Say how and when.
- **The world moves from the first frame**: breeze in hair and scarf, leaves drifting, birds
  taking off. A static first second looks like a still.
- **Speed contrast**: build (faster and faster), then a hard stop, then one beat of stillness.
  Name the pace: "The pace keeps accelerating until 0:17, then stops dead."
- **Expressions at every emotional beat, and how they change**: "her eyes open wide, startled,
  and her smile drops". The model keeps the last emotion it was told; it never invents the turn.
  When a face carries the beat, write the camera: "the camera pushes in to a close-up of her face".
- **Order inside a beat follows perception**: she notices, opens her eyes, then the smile drops.
- **Last window settles on the end frame**: describe what the end frame shows, in its words.
- **Sound line**: music, one sound per key action (a chime on each catch, a whoosh), and the
  silences.

## 5. What to check, and what not to

Check, before handing over a prompt:
- every recurring character and prop is tied to the reference, with hair, clothes and accent;
- every emotional beat has an expression, and face beats have a close-up;
- no two instructions that cannot both happen (standing while gripping the rim at her feet),
  and nothing that contradicts the start or end frame.

Do not check for real-world plausibility in Dating, Explained.: it is surreal on purpose. Push
exaggeration up, never down (do not shrink gifts so they "fit").

## 6. Risk

Dense choreography can morph. If one window comes out mushy, simplify that window's action
and run the whole take again; never regenerate one segment alone, because it will not cut
together naturally.

## Worked example

Dating, Explained. EP02 Love Bombing, the version Jackie approved: `dating-explained/ep02-love-bombing.md`.
