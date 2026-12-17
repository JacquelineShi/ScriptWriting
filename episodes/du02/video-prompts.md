# DU. 02 · The Romantic Walk · 图生视频 Prompt（TapNow / Seedance）

2026-12-16。依据 `script.md` V5 和四张已确认的分镜图。四条视频，四张图，每张图是对应那条的首帧。写法规则见 `.claude/skills/dating-story-production/references/prompt-formats.md`。

## 怎么用

- 每条的标题、Length、Storyboard frame、References 都在复制框里，整块粘进 TapNow。每个节点只挂一张图，就是它自己的分镜图，所以都写 {{Image 1}}。
- 声音参考：S1.2 和 S1.4 挂两段音频，顺序固定，第一段 `voice_refs/emma_voice_ref.mp3`，第二段 `voice_refs/adam_voice_ref.mp3`；S1.3 只有 Adam 说话，只挂他的一段。prompt 里的 {{Audio N}} 换成 TapNow 插入的实际标签。S1.1 已经生成，不用重做。
- 每条只挂对应的分镜图，不挂角色图。画风、长相、衣服、包全部以图为准，prompt 里只写位置、姿势、表情和手里的东西。
- 标题后的时间是成片里的位置，方括号里是单条内部的时间。每条最后一段是 hold，生成时长比成片多 1 到 2 秒。模型没有 7 秒档位就选 10 秒。
- 图里的手机屏幕是空白的光，视频里也保持空白，不要出现任何可读的界面。
- S1.4 的图里 Emma 的表情偏担忧，视频里让她说话时收成干巴巴的、带一点讽刺的样子。

## S1.2 改用 S1.1 的最后一帧（2026-12-16）

S1.1 生成出来后，两人边走边说，到结尾已经走到街角人行道边上，前面是斑马线和出租车。原来的 S1.2 分镜图是从 S1.1 首帧图生图的，背景位置对不上，而且再往前走就进马路了。所以 S1.2 的首帧改用 S1.1 视频的最后一帧（`S1.2_first_frame_from_S1.1.png`），两人走两步停在路边等，其余动作照旧。S1.1 成片用满 7 秒，全片变成约 26.5 秒（含片尾卡）。原来的 S1.2 分镜图不用了。

## 剪辑点

| 切 | 上一条结尾 | 下一条开头 |
|---|---|---|
| S1.1 → S1.2 | Emma 松开抱着的手臂，手伸向大衣口袋 | Emma 已经把手机举在胸前 |
| S1.2 → S1.3 | 两人牵着手走，Adam 低头看自己的手机，雨变小 | Adam 单人，看手机，雨刚停 |
| S1.3 → S1.4 | 他把手机收进口袋，仰头看天 | 同一街角的正面宽景，他还在仰头看天，手插在口袋里（S1.4 首帧用 S1.2、S1.3 的最后一帧加原 S1.4 构图图生图） |
| S1.4 → 片尾 | Emma 一个人在阳光里叫车 | 切黑，DATING, UNFORTUNATELY. |

---

### S1.1 · The Sidewalk, Heavy Rain · 0:00–0:06

```
S1.1 · The Sidewalk, Heavy Rain · 0:00–0:07

Length: 7 s (final cut uses all 7 s) · Format: vertical 9:16

Storyboard frame: {{Image 1}} (first frame)

References: none. The storyboard frame is the only reference for the characters.

Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, fine pencil contour, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style and palette. Emma and Adam are exactly the people in the storyboard frame: same faces, hair, body proportions, soaked outfits, the satchel wrapped in a clear raincoat and the phone. Take all of it from the image. Do not redesign, recolor or restyle anything about them. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. The phone screen stays a blank glow, never readable.

Setting held throughout: the sidewalk along the park railing in heavy rain, exactly as framed in the storyboard, a yellow cab passing in the wet street behind. Emma on the left, arms folded, soaked, her head turned to Adam. Adam on the right, eyes on the path ahead, the wrapped satchel hanging between them, his phone in his right hand at his side, screen toward him. Both walk toward the right. The camera tracks right with them at walking pace so the framing holds.

Transition in: no fade. The clip opens on action: both already mid-stride, rain pouring.

[0:00–0:01.5] Walking. Emma, pleading more than complaining: "Can we just get an Uber?"

[0:01.5–0:02.5] Adam glances down at the phone in his right hand. His eyebrows twitch once. He tilts the phone away from her.

[0:02.5–0:04.5] He looks at her, soft and coaxing, as if offering her something nice: "Come on, babe. Walking in the rain is romantic."

[0:04.5–0:06] Transition out: he faces front and keeps walking, untouched by the rain. Emma looks at him a moment longer, says nothing, then unfolds her arms and her right hand goes toward her coat pocket.

[0:06–0:07] Hold: they walk on, her hand at the pocket.

Sound: heavy rain, tyres through puddles, footsteps on wet pavement, Emma's voice (warm, mid-low, natural American English, asking), Adam's voice (calm, warm, pleased with himself). No music, no narration.
```

---

### S1.2 · Hand in Hand

```
S1.2 · Hand in Hand, at the Corner · 0:07–0:12.5

Length: 7 s (final cut uses the first 5.5 s) · Format: vertical 9:16

Storyboard frame: {{Image 1}} (first frame: the last frame of the generated S1.1 clip)

References: none. The first frame is the only reference for the characters.

Voice references: {{Audio 1}} is Emma's voice and {{Audio 2}} is Adam's voice. Each character speaks in exactly the timbre, pitch and accent of their reference; do not change either voice. The delivery notes below change only the tone, never the voice.

Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, fine pencil contour, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The first frame is the last frame of the previous clip: keep its exact composition, painting style and palette, and continue straight on from it. Emma and Adam are exactly the people in the first frame: same faces, hair, body proportions, soaked outfits, the satchel wrapped in a clear raincoat and his phone. Take all of it from the image. Do not redesign, recolor or restyle anything about them. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Both phone screens stay a blank glow, never readable.

Setting held throughout: the end of the sidewalk at a street corner in steady rain, exactly as in the first frame: the crosswalk stripes on the right, a yellow cab driving past in the street, the park railing and lamp post behind them. Emma on the left, her right hand in her coat pocket. Adam on the right, his phone in his right hand, smiling ahead. They slow down and stop right where they are, at the edge of the kerb; they never step forward into the street. The camera eases to a stop with them and holds.

Transition in: no fade. The clip opens mid-stride, exactly where the previous clip ended, Emma's hand already in her pocket.

[0:00–0:01] They slow and stop on the spot, at the kerb. The yellow cab passes in front of them, splashing. Emma takes her phone out of her pocket and holds it up at chest height, screen toward her.

[0:01–0:02.2] Thumb on the screen, decided, not asking: "Okay. I'm getting an Uber."

[0:02.2–0:03] Adam turns to her and holds out his left hand, palm up, gently. Soft, one word, almost a smile: "Babe."

[0:03–0:04.5] Emma hesitates: a glance at his hand, a glance at him. Then she lowers the phone, slides it back into her coat pocket and puts her hand in his. Their fingers close.

[0:04.5–0:05.5] Transition out: the moment her hand is in his, Adam looks down at the phone in his other hand, not at her. Emma looks at their joined hands, then at his lowered head. The rain thins.

[0:05.5–0:07] Hold: standing at the kerb, hand in hand, his eyes on his phone, the rain easing.

Sound: steady rain thinning, a cab splashing past, distant traffic, Emma's voice exactly as in her voice reference (a woman in her early thirties, warm mid-low, natural American English), Adam's voice exactly as in his voice reference (a man in his early thirties, calm and easy, natural American English). No music, no narration.
```

### S1.3 · Surge · 0:12.5–0:17.5

```
S1.3 · Surge · 0:12.5–0:17.5

Length: 6 s (final cut uses the first 5 s) · Format: vertical 9:16

Storyboard frame: {{Image 1}} (first frame: the new S1.3 close-up made from the last frame of S1.2)

References: none. The storyboard frame is the only reference for Adam.

Voice reference: {{Audio 1}} is Adam's voice. He speaks in exactly the timbre, pitch and accent of the reference; do not change his voice. The delivery notes below change only the tone, never the voice.

Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, fine pencil contour, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style and palette. Adam is exactly the person in the storyboard frame: same face, hair, body proportions, soaked outfit, the satchel wrapped in a clear raincoat and the phone. Take all of it from the image. Do not redesign, recolor or restyle anything about him. One continuous shot, camera static: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. The phone screen stays a blank glow, never readable. Emma does not appear in this shot.

Setting held throughout: medium close-up of Adam alone at the same street corner, exactly as framed in the storyboard: he faces the camera, head tipped slightly toward the left of frame, the brick apartment building and towers behind him, the rain just stopping, the sky opening, light brightening on his wet face. He holds his phone in his right hand at his chest, looking down at it, a smile starting. His left arm hangs toward the lower left, out of frame, where Emma stands.

Transition in: no fade. The clip opens on the last few raindrops and a drip from his hair.

[0:00–0:01] The rain stops. The light on his face warms. His eyes move over the screen and his smile widens into real delight.

[0:01–0:03] Looking at the phone, then up and off to the left, to Emma, bright and genuinely delighted, announcing good news: "Oh! Surge is gone. You can get an Uber now."

[0:03–0:04.5] Transition out: he slides the phone into his jacket pocket, done, and tips his head back to look up at the sky, pleased, the wrapped satchel settling at his hip.

[0:04.5–0:06] Hold: face up to the sky, a small satisfied smile, drops falling from the leaves behind him.

Sound: the rain fading out to dripping, distant traffic, Adam's voice exactly as in his voice reference (a man in his early thirties, calm and easy, natural American English). No music, no narration.
```

---

### S1.4 · Before the Surge Comes Back · 0:17.5–0:25.5

```
S1.4 · Before the Surge Comes Back · 0:17.5–0:25.5

Length: 10 s (final cut uses the first 8 s) · Format: vertical 9:16

Storyboard frame: {{Image 1}} (first frame: the new S1.4 wide made from the last frames of S1.2 and S1.3)

References: none. The storyboard frame is the only reference for the characters.

Voice references: {{Audio 1}} is Emma's voice and {{Audio 2}} is Adam's voice. Each character speaks in exactly the timbre, pitch and accent of their reference; do not change either voice. The delivery notes below change only the tone, never the voice.

Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, fine pencil contour, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style and palette. Emma and Adam are exactly the people in the storyboard frame: same faces, hair, body proportions, soaked outfits and the satchel wrapped in a clear raincoat. Take all of it from the image. Do not redesign, recolor or restyle anything about them. One continuous shot, camera static for the whole clip: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. When a phone appears, its screen stays a blank glow, never readable.

Setting held throughout: the same street corner, wide shot from the front, slightly low, exactly as framed in the storyboard: the crosswalk and wet street behind them, the brick apartment building and towers behind on the right, a lamp post and yellow trees on the left, sun breaking through the clouds, the last drops falling from the leaves. Emma on the left, hands at her sides, soaked, head turned to Adam, looking at him. Adam on the right, his right hand in his jacket pocket, head tipped back, looking up at the sky with a satisfied smile, the wrapped satchel on his shoulder.

Transition in: no fade. The clip opens on action: Adam is still looking up; Emma's eyes are already on him.

[0:00–0:01] A beat. Emma's face settles from worry into something drier.

[0:01–0:03] Dry, a little sarcasm, a little tired, not angry: "I thought you liked our romantic walk?"

[0:03–0:04.5] Adam glances from the sky to her, friendly, as if reminding her of something practical: "Babe. Before the surge comes back."

[0:04.5–0:06] Emma looks at him one beat longer. Then she looks down, takes her phone out of her coat pocket and taps the screen a few times. Adam turns and walks off toward the kerb, out of the right edge of frame, craning up the street for the car, the wrapped satchel swinging at his back.

[0:06–0:08] Transition out: the camera holds. Emma is alone in the wide frame at the corner, soaked, sun on her, thumb on the phone. She does not look up.

[0:08–0:10] Hold on her, unmoving but for the thumb, drops falling from the trees. End on that.

Sound: dripping after rain, distant traffic, Emma's voice exactly as in her voice reference (a woman in her early thirties, warm mid-low, natural American English), Adam's voice exactly as in his voice reference (a man in his early thirties, calm and easy, natural American English), his footsteps walking away on wet pavement, then one soft phone tap. No music, no narration.
```
