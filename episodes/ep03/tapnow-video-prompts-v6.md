# EP. 03 · 周日男友 / The Sunday Boyfriend · 图生视频 Prompt（TapNow）

依据：`episodes/ep03/script-v6.md`（2026-12-15 修订版）和 ChatGPT 做的《EP03 角色与分镜 V6》里的 16 张分镜图。
一共 17 条视频：16 张分镜图各一条，加上 S4.2 拆成两镜后多出的一条。

## 怎么用

- 格式照 EP. 02 那条 Scene 1 写：标题、Length、Format、Storyboard frame、References，然后是 Prompt。方括号里的「插入…」换成 TapNow 里对应的图片节点。
- EP. 03 的分镜图已经是彩色定稿，所以默认当**首帧**用。两处例外：S4.4 的分镜图是**尾帧**；S4.2a 和 S4.2b 要先出两张补帧，prompt 在文末。
- 时间码是单条视频内部的时间。每条的最后一段都是 hold，生成时长比成片多 1 到 2 秒，剪的时候有余量。模型没有这个时长档位就选更长的一档，多出来的时间会落在 hold 上。
- 每条里的 `Transition in` 写的是这条视频第一帧起画面上已经在发生什么，`Transition out` 写的是切走之前画面上最后发生什么。两个接点怎么剪、声音怎么接，看下面的转场总表。
- 台词按模型原生配音加口型写。你如果单独配音，在 Sound 那行加一句 `No spoken audio; lips move as written.`，口型时间不变。括号里的音色描述（warm, mid-low 之类）是我按角色写的，你有前两集定下的音色描述就替换掉。
- 全片零后期的原则不变：画面里没有任何文字，手机屏幕永远不朝镜头。

## 转场总表

全片 18 个接点（含开场和片尾卡），没有叠化和特效，除了 S4.3 到 S4.4 是无缝续接，其余都是硬切。靠四样东西接：动作接动作、光接光、声音提前或拖后、以及画面里本来就有的遮挡（冰箱门、黑场、车灯）。

| 接点 | 画面怎么接 | 声音怎么接 |
|---|---|---|
| 开场 → S1.1 | 冷开场，不淡入。第一帧就是对视，台词第一秒出来。 | 无前奏，直接是他的声音。 |
| S1.1 → S1.2 | 手势接手势：他的手在她肩上轻轻一握，切到她的指尖把饭盒推到位。金色暖光切冷蓝晨光。 | “Happy Monday.” 提前 1 秒压在沙发镜头的尾巴上，反差在 3 秒内落地。 |
| S1.2 → S2.1 | 冰箱门从右边关上，奶白门板扫满画面，等于一次画面内的划像。切到浴室暖白灯下的镜子。 | 关门的闷响落在切点上，然后只剩刷牙声。 |
| S2.1 → S2.2 | 手机的光灭掉是出点。镜子里的脸切到车窗边的脸，这一场两个镜头都以她的倒影收尾。 | 浴室的安静直接切进雨声和引擎声。这里不做声音提前，那一秒安静要留着。 |
| S2.2 → S3.1 | 光接光：焦点落到玻璃倒影上，路过的车灯扫出一道暖色光晕，画面提亮，切进阳光下的市集。 | 雨声骤停，市集的人声第一帧就是满音量。 |
| S3.1 → S3.2 | 方向相反的动作：迷迭香向下落进纸袋，切到锅里的蒸汽向上升、木勺已经在他嘴边。她选的那把香草进了锅。 | 他的笑声拖过切点半秒，叠在酱汁的咕嘟声上。 |
| S3.2 → S4.1 | 蒸汽升起，画面上半部变柔，切到酒吧的琥珀色吊灯。S4.1 开在 Maya 指尖点桌面的那一下。 | 可选：Maya 的 “My birthday.” 提前半秒压在厨房上，紧跟 “Next Sunday”。同一个周日被两个人约了。 |
| S4.1 → S4.2a | 动作接动作：Emma 拿起手机往上举，切到 Maya 单人，画面左缘是那只举到一半的手机，刚好停住。 | 酒吧底噪连续。 |
| S4.2a → S4.2b | 切在静止上：Maya 话音落下，嘴角一翘，切到 Emma 僵住的近景。 | Maya 说完之后留两三帧空白再切，僵住才有分量。 |
| S4.2b → S4.3 | 动作接动作：手机向下出画，切到桌上的手机震动亮起。等回复的那段时间省在这一刀里。 | 发送的轻响接手机在木桌上的震动声。 |
| S4.3 → S4.4 | 无缝续接：S4.4 的首帧就是 S4.3 的最后一帧，看起来是一个长镜头。听语音时慢推，做决定时慢拉回双人全景。 | 不断开。 |
| S4.4 → S4.5 | 切在碰杯上。琥珀色的暖光切进只有冰箱灯的黑厨房，全片最大的一次明暗反差。 | 碰杯的“叮”拖进厨房半秒，下面是冰箱的嗡嗡声。 |
| S4.5 → S5.1 | 冰箱门关上，灯灭，画面自己落黑。全片唯一一次黑场，停 6 到 8 帧，再亮切到阳光露台，蜡烛正被吹灭。 | 黑里先进半秒生日的笑声，再出画面。 |
| S5.1 → S5.2 | 视线接画面：她低头看手机，下一个画面全屏就是她看到的视频。 | 露台的环境声压低，继续垫在他的视频下面，观众才知道这是她在桌边看的。 |
| S5.2 → S5.3A | 脸接脸：他笑着等回应，切到她的脸，笑慢慢收住。他看镜头，她看手机，视线是对上的。 | 他的声音一停，露台的笑声回到正常音量。 |
| S5.3A → S5.3B | 动作接动作：手机向上举，切到已经举好、对着朋友的手机。 | 连续。 |
| S5.3B → S5.3C | 动作接动作：手机翻面向下出画，切到全景里已经扣在桌上的手机，镜头缓慢后拉。 | 发送声之后接手机在桌上的那一震。 |
| S5.3C → 片尾卡 | 停在整张桌子上，扣着的手机在画面下方，硬切。 | 露台的笑声多拖半秒到片尾卡上。 |

---

## S1 · 周日 / 周一

### S1.1 · 沙发上的对视　｜0:00–0:02.5

周日黄昏的沙发。第一秒他就说“我最喜欢周日了”，拇指摩挲她的肩膀，她闭上眼靠得更深。

剪辑：成片用前 2.5 秒，切在他的手轻轻一握那一下。

```
S1.1 · Emma's Living Room, Sunday Dusk · 0:00–0:02.5

Length: 4 s (final cut uses the first 2.5 s) · Format: vertical 9:16
Storyboard frame: [插入 S1.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Theo must match his character reference exactly: 33, light golden-brown short straight hair with a short wispy fringe, grey-green eyes, broad rounded jaw, clean-shaven, same face. Here Emma wears an oatmeal knit sweater and Theo a forest-green knit sweater.

Setting held throughout: Emma's living room at Sunday dusk. Low golden sun from the tall window on the left, a fabric-shaded floor lamp behind the couch, a walnut bookshelf soft in the background on the right. On the cream couch, Emma on the left leans her head on Theo's shoulder and looks up at him; Theo on the right has one arm around her shoulders and looks down at her. One knitted blanket lies over both their knees. No phone anywhere.

Transition in: cold open, no fade-in. The first frame is already inside the moment: eye contact, his hand resting on her shoulder.

[0:00–0:01] Waist-up two-shot at eye level, static. Looking down at her, Theo murmurs right away, low and warm: "I love Sundays." His thumb starts moving slowly back and forth on her shoulder.
[0:01–0:02] Emma's smile widens. She closes her eyes and settles her head deeper into his shoulder. His thumb keeps stroking her shoulder. Very slow push-in.
[0:02–0:02.5] Transition out: his hand gives her shoulder one small, gentle squeeze and rests there.
[0:02.5–0:04] Hold on that pose. Her eyes stay closed, the golden light stays steady, nothing new happens.

Sound: Theo's murmured line (warm, easy baritone, natural American English, close), soft knit rustle, quiet room tone. No music, no narration.
```

### S1.2 · 上层的蓝盖饭盒　｜0:02.5–0:05.5

周一清晨的冷光。只拍她的手把蓝盖饭盒推到位，语音是画外音。冰箱门关上，奶白门板扫满画面。

剪辑：声音从头用，画面用 0:01 到 0:04：把这条的音轨往前拖 1 秒，压在 S1.1 的尾巴上。切点落在关门声上。

```
S1.2 · Emma's Kitchen, Monday Morning · 0:02.5–0:05.5

Length: 5 s (final cut uses 3 s of picture, 0:01 to 0:04) · Format: vertical 9:16
Storyboard frame: [插入 S1.2 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Only Emma's right hand and the sleeve of her light-blue work shirt are seen; her face stays out of frame for the whole clip.

Setting held throughout: the far right end of Emma's open kitchen, early Monday morning, cold blue daylight from a window out of frame on the right. Close on a cream retro fridge: the lower fridge door stands open toward the right front of the frame, the freezer door above it is closed. A clear rectangular food box with a flat blue lid, red-sauce pasta inside, sits alone on the right side of the top shelf, near the inner wall. Her hand reaches in from the left of the frame, fingertips on the near short edge of the box. Back left, out of focus: a corner of pale wood counter and a phone with its screen turned away from the camera.

Transition in: no fade. The clip opens on action: her fingertips are already pushing the box the last few centimetres into place.

[0:00–0:01] Close-up, static. Her fingertips slide the box back and square it against the right inner wall of the fridge. Off screen, Emma speaks toward the phone while she does it, bright and brisk, half her mind elsewhere: "Happy Monday."
[0:01–0:03] Her palm rests flat on the blue lid for a moment, one light pat, as she keeps talking: "You forgot your leftovers, so I'm saving you a box." Her hand withdraws and leaves the frame on the left.
[0:03–0:04] Transition out: the cream fridge door swings shut from the right and sweeps across the lens until its flat cream surface fills the whole frame. It seals with a soft thud.
[0:04–0:05] Hold on the closed cream door. Off screen, a bag is picked up and quick footsteps walk away.

Sound: Emma's off-screen voice (warm, mid-low, natural American English), fridge hum, the box sliding on the glass shelf, the door thud, footsteps leaving. No music, no narration. The phone shows no screen and no readable text.
```

## S2 · 其余六天

### S2.1 · 镜子里的停顿　｜0:05.5–0:08.5

深夜刷牙。手机亮，他两秒的语音放完，她含着牙刷等下一句，没有。手机的光灭了。

剪辑：成片用前 3 秒，切在手机光灭掉的那一刻。中间那半秒到一秒的安静不要盖任何声音。

```
S2.1 · Emma's Bathroom, Late Night · 0:05.5–0:08.5

Length: 5 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S2.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears mist-blue pajamas. Theo is never seen.

Setting held throughout: Emma's small bathroom, late at night. Over her shoulder into a wide, round-cornered mirror with a warm metal frame; a horizontal bar light above it gives soft warm-white light. Pale grey-green tiles, a white sink, a pale wood cabinet below. Only one clear face is in the frame, Emma's, in the mirror: toothbrush in her mouth, held in her right hand, eyes a little lowered. Her phone lies on the dry right side of the counter, slightly out of focus, its screen never readable. In the foreground, only the edge of her shoulder.

Transition in: the clip opens mid-brush. One last slow stroke of the toothbrush, and the phone on the counter lights up.

[0:00–0:02] Static. The phone's glow brightens on the counter. She stops brushing, toothbrush still in her mouth, and her eyes drop to it. Theo's voice plays from the phone speaker, small and tinny, warm, a little breathless, as if he is walking down a street: "Ha, nice. Thank you."
[0:02–0:02.5] Silence. She doesn't move. Her eyes stay on the phone, waiting for a second message. Nothing comes.
[0:02.5–0:03] Transition out: the phone's glow dims and goes out. Her eyes come back up to her own face in the mirror.
[0:03–0:05] Hold. Slowly, she starts brushing again, looking at herself.

Sound: quiet bathroom room tone, toothbrush bristles, the short voice message from a small phone speaker with street noise behind it (Theo: warm, easy baritone), then near silence, then slow brushing. No music, no narration.
```

### S2.2 · 没发出的邀请　｜0:08.5–0:14.5

雨天的公交车，全片唯一以手机为主体的镜头。录到一半取消，重录成一句，望向窗外，焦点落到玻璃上的倒影，一道车灯扫过。

剪辑：成片用到最后的光晕，大约 7 秒，比剧本的 6 秒长 1 秒（两句语音按正常语速放不进 6 秒）。模型单次不到 8 秒时，在 0:05 处拆开，后半段用前半段的尾帧做首帧，prompt 只留 0:05 之后的几行。

```
S2.2 · City Bus, Rainy Dusk · 0:08.5–0:14.5

Length: 8 s (final cut uses about 7 s) · Format: vertical 9:16
Storyboard frame: [插入 S2.2 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a charcoal-grey work coat.

Setting held throughout: a city bus at rainy dusk, window seat. Extreme close side view of Emma facing the wet window on the right. She holds a dark slim-cased phone at a slight angle in her right hand, its bottom edge near the corner of her mouth, thumb on the lower part of the screen. The screen faces her and is never visible: the camera sees only the phone's edge and her thumb knuckle. Blue-grey rain light; streetlights smear into soft patches on the glass; her eyes are faintly reflected in the window, upper right.

Transition in: the clip opens with her already recording: phone at her mouth, lips already moving, the bus already rolling. No settling in.

[0:00–0:03] Static, with the slow sway of the bus. She speaks quietly into the phone, hopeful, a little careful: "I walked past that Italian place you told me about."
[0:03–0:04.5] "Maybe this week we could..." She trails off, lips still parted. Her thumb slides sideways across the screen and lifts off: cancelled.
[0:04.5–0:05] She lowers the phone a few centimetres and breathes out through her nose.
[0:05–0:06.5] She brings it back to her mouth, presses her thumb down and says it lightly, as if it cost her nothing: "Hey. How's your week?" Her thumb lifts: sent.
[0:06.5–0:07.5] The phone sinks out of the bottom of the frame. She turns her eyes to the window. Focus racks from her face to her reflection in the wet glass.
[0:07.5–0:08] Transition out: a passing streetlight sweeps a warm flare across the wet glass and the whole frame blooms bright. Hold the brightness to the last frame.

Sound: bus engine hum, rain on the window, her two quiet lines (Emma: warm, mid-low, close to the phone), one soft sent tick. No music, no narration. No readable screen, no interface.
```

## S3 · 又一个周日

### S3.1 · 闻的是罗勒，指的是另一把　｜0:14.5–0:18.5

阳光下的市集。他板着脸举两把香草，她闻着罗勒，指尖点的是红绳扎的迷迭香。他笑场，把迷迭香放进纸袋。

剪辑：成片用前 4 秒，切在迷迭香落进纸袋。他的笑声留着，拖过切点。

```
S3.1 · Farmers' Market, Sunday Morning · 0:14.5–0:18.5

Length: 5 s (final cut uses the first 4 s) · Format: vertical 9:16
Storyboard frame: [插入 S3.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Theo must match his character reference exactly: 33, light golden-brown short straight hair with a short wispy fringe, grey-green eyes, broad rounded jaw, clean-shaven, same face. Here Emma wears a light apricot cotton top and Theo a blue shirt with rolled sleeves.

Setting held throughout: an open-air farmers' market in New York on a Sunday morning, dappled sunlight. Eye-level two-shot from the chest up, Emma on the left, Theo on the right. He holds up a bunch of herbs in each hand, below eye level, with a mock-serious face: broad-leaf basil near Emma's nose, and needle-leaf rosemary tied with a thin red string near his own shoulder. Emma leans toward the basil while her index finger points at the rosemary, a smile hidden in her eyes. An open kraft paper bag stands on the stall at the bottom of the frame.

Transition in: the clip opens in the middle of the game: both bunches already up, her nose already at the basil, market noise at full level from the first frame.

[0:00–0:01.5] Static with a little handheld life. Theo, deadpan, raises both bunches a touch: "Basil or the other one?" Emma breathes in the basil with her eyes on him.
[0:01.5–0:03] She taps the red-tied rosemary with her fingertip, teasing and certain: "The other one. Obviously."
[0:03–0:04] Transition out: his straight face breaks into a laugh. He lowers the rosemary and drops it into the open paper bag; the camera tilts down a little to follow it in.
[0:04–0:05] Hold on the bag with the red-tied rosemary settling inside, his laugh still going above the frame.

Sound: market chatter, birds, paper bag rustle, their two lines (Theo: warm, easy baritone; Emma: warm, mid-low, amused), his laugh. No music, no narration.
```

### S3.2 · 灶台边试味道　｜0:18.5–0:23.5

同一个周日的傍晚。他从背后搂着她，就着木勺尝了一口，认输，说下周日酱他来做。她头也不回：“口气不小。”

剪辑：成片用前 5 秒，切在她搅一下锅、蒸汽升起来的时候。

```
S3.2 · Emma's Kitchen, Sunday Dusk · 0:18.5–0:23.5

Length: 6 s (final cut uses the first 5 s) · Format: vertical 9:16
Storyboard frame: [插入 S3.2 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Theo must match his character reference exactly: 33, light golden-brown short straight hair with a short wispy fringe, grey-green eyes, broad rounded jaw, clean-shaven, same face. Same clothes as at the market: her light apricot cotton top, his blue shirt with rolled sleeves.

Setting held throughout: Emma's open kitchen at dusk on the same Sunday, warm light from the living-room window on white tiles and pale wood. The camera looks down the aisle between the black stove against the wall on the left and one corner of the island at the bottom right. Emma stands front left, facing the stove, a wooden spoon in her right hand raised beside her shoulder. Theo stands close behind her, his arms loosely around her waist, the rim of the spoon just under his lips. A pan of red sauce sits at the bottom of the frame, thin steam rising without covering their faces. Both profiles are visible, slightly offset.

Transition in: the clip opens on him tasting: steam already rising, the spoon already at his lips.

[0:00–0:01] Medium two-shot, static. Theo sips from the spoon. His eyebrows go up.
[0:01–0:03.5] He gives in, warm and amused, close to her ear: "Okay, you win. Next Sunday I'm doing the sauce." Emma keeps her eyes on the pan and smiles without turning around.
[0:03.5–0:04.5] Emma, dry, still not turning: "Bold." He laughs quietly into her shoulder.
[0:04.5–0:05] Transition out: she gives the sauce one slow stir, and a fuller curl of steam drifts up and softens the upper part of the frame.
[0:05–0:06] Hold. They stay close and still, smiling, steam drifting, warm light steady.

Sound: sauce simmering, the spoon against the pan, their lines (Theo: warm, easy baritone; Emma: warm, mid-low, dry), his quiet laugh. No music, no narration.
```

## S4 · 周五

### S4.1 · Maya 的生日邀请　｜0:23.5–0:27.5

周五的酒吧。Maya 点着桌面一条一条提条件。Emma 笑着说“等我一下”，拿起手机。

剪辑：成片用前 4 秒，切在手机还在往上举的时候。

```
S4.1 · Wine Bar, Friday Night · 0:23.5–0:27.5

Length: 5 s (final cut uses the first 4 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here Emma wears a deep wine-red top, with her beige coat over the back of her chair; Maya wears an ink-blue blazer.

Setting held throughout: a small New York wine bar on a Friday night, a round table by the window, amber pendant light, city lights blurred outside. Side-on two-shot at eye level: their faces in the upper half, the table in the lower third. Emma on the left, smiling toward Maya. Maya on the right, leaning in, index fingertip on the table, eyes on Emma like someone setting terms with an old friend. A stemmed wine glass in front of each. Emma's phone lies flat beside her glass, screen up and nearly edge-on to the camera; her right fingertips have just reached it.

Transition in: the clip opens on a beat: Maya's fingertip taps the table on the very first frame.

[0:00–0:03] Static. Maya lists her terms, quick and dry, tapping the table once for each, eyes locked on Emma: "My birthday. Sunday at eleven. And don't say you'll let me know." Emma laughs without a sound, her fingers closing around the phone.
[0:03–0:04] Emma, light: "One sec." Transition out: she lifts the phone off the table and starts bringing it up toward her mouth. The phone is still rising at 0:04.
[0:04–0:05] Hold the move: the phone keeps coming up, and Maya leans back and lowers her eyes to her own glass.

Sound: low bar murmur, glasses, fingertip taps on wood, their lines (Maya: bright, dry, quick; Emma: warm, mid-low). No music, no narration. No readable phone screen.
```

### S4.2a · 她的台词被抢了 · Maya　｜0:27.5–0:29.5

Maya 的单人镜头。她看着酒杯头也不抬，用 Emma 的语气先把那句话说了。画面左缘是 Emma 举到一半、停住的手机。

剪辑：首帧用文末的补帧 S4.2A。成片用前 2 秒，切在她话音落下、嘴角一翘的那个静止上。语气是逗朋友，不是讽刺。

```
S4.2a · Wine Bar, Maya · 0:27.5–0:29.5

Length: 4 s (final cut uses the first 2 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.2A 补帧] (first frame)
References: Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here she wears an ink-blue blazer over a brick-red knit top.

Setting held throughout: the same wine bar table, same amber light and blurred window. Close single on Maya from the chest up, on the right side of the table. Her eyes are lowered to her own wine glass, lips just parted, a smile hidden at the corner of her mouth. At the left edge of the frame, out of focus: Emma's hand in a wine-red sleeve holding her phone upright, halfway to her mouth, screen turned away from the camera. Emma's face is not in the frame.

Transition in: the clip opens with the phone at the left edge of the frame arriving and stopping in mid-air.

[0:00–0:02] Static. Without looking up from her glass, Maya says it first, flat and easy, in a soft imitation of Emma's own cadence: "Hey. Are we doing Sunday?" She is teasing a friend she loves, never mocking. The phone at the edge of the frame stays frozen. Transition out: on her last word the corner of her mouth lifts and she goes still, eyes still on her glass.
[0:02–0:04] Hold. Maya still doesn't look up; she turns the stem of her glass a quarter turn. Nothing else moves.

Sound: low bar murmur, Maya's line (bright, dry voice, here deliberately soft and flat). No reaction sound from Emma. No music, no narration.
```

### S4.2b · 她的台词被抢了 · Emma　｜0:29.5–0:32.5

Emma 的反应镜头。手机停在嘴边，她僵住，笑收了一点。然后还是说了，声音比平时小，发送，放下手机。

剪辑：首帧用文末的补帧 S4.2B。成片用前 3 秒，切在手机向下出画的时候。

```
S4.2b · Wine Bar, Emma · 0:29.5–0:32.5

Length: 4 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.2B 补帧] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a deep wine-red top, her beige coat over the chair behind her.

Setting held throughout: the same wine bar table, same amber light. Close single on Emma from the chest up, three-quarter view, turned toward Maya on the right. She holds her phone upright in her right hand, half a palm from her mouth, thumb hovering off the screen; the screen faces her and is never visible. Her lips are closed, her eyes on Maya, the last of a smile still on her face. Maya's ink-blue shoulder sits soft at the right edge of the frame; Maya's face is not in the frame.

Transition in: the clip opens on stillness: Emma is already frozen, phone in mid-air.

[0:00–0:01] Static. She doesn't move. The smile slips a little. One blink.
[0:01–0:02.5] She brings the phone the last few centimetres to her mouth, presses her thumb down and says it anyway, smaller and quieter than usual: "Hey. Are we doing Sunday?" Her thumb lifts: sent.
[0:02.5–0:03] Transition out: she lowers the phone toward the table and it sinks out of the bottom of the frame, her eyes following it down.
[0:03–0:04] Hold on her face, eyes lowered.

Sound: low bar murmur, her quiet line close to the phone (Emma: warm, mid-low, smaller than usual), one soft sent tick. No music, no narration.
```

### S4.3 · 两个人听同一条语音　｜0:32.5–0:37.5

手机在两只酒杯中间震动亮起。Theo 的语音在桌上响：“应该吧！明天告诉你。”Maya 只抬了一下眉毛，慢慢喝了一口。

剪辑：整条用完，不留余量，然后导出最后一帧给 S4.4 做首帧。取不了尾帧时：把这条的 Very slow push-in 改成 Static，S4.4 的首帧改挂 S4.3 分镜图。

```
S4.3 · Wine Bar, the Voice Message · 0:32.5–0:37.5

Length: 5 s (use the whole clip; the next shot starts from its last frame) · Format: vertical 9:16
Storyboard frame: [插入 S4.3 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Emma wears the deep wine-red top, Maya the ink-blue blazer. Theo is never seen.

Setting held throughout: the same two-shot as before: round table by the window, amber light, Emma on the left, Maya on the right, faces in the upper half, table in the lower third. Emma's phone lies flat between the two of them, screen up and nearly edge-on to the camera, a thin line of light at its edge. Emma's right fingertips rest beside it; her smile has faded and she is waiting. Maya holds her glass just under her lips, eyes on the rim, one eyebrow a little raised.

Transition in: the clip opens on the phone buzzing against the wood, the line of light at its edge brightening. Emma's fingertip taps it once.

[0:00–0:03.5] Very slow push-in on the two faces. Theo's voice message plays out across the table from the phone, upbeat and rushed, street noise behind him: "Probably! Crazy week. I'll let you know tomorrow, okay?" Both women listen without moving. On "let you know", Maya's raised eyebrow goes up a touch more. Nothing else in her face changes: no eye-roll, no smirk.
[0:03.5–0:04.5] The message ends. Maya says nothing and takes one slow sip of wine. Emma's eyes stay on the phone.
[0:04.5–0:05] Transition out: the line of light at the phone's edge fades out. Both hold still: Emma looking at the phone, Maya's glass coming down.

Sound: the phone buzzing on wood, the voice message through a small phone speaker (Theo: warm, easy baritone, cheerful), bar murmur under it, one sip. No music, no narration. No readable phone screen.
```

### S4.4 · 答应朋友　｜0:37.5–0:41.5

她的手伸向手机，悬了一下，翻过去扣下。抬头：“十一点。我去。”Maya 整张脸亮了：“你终于来了。”碰杯。

剪辑：首帧挂 S4.3 成片的最后一帧，尾帧挂 S4.4 分镜图（这张分镜图画的是碰杯后的结束画面）。模型不支持尾帧时，只挂首帧，把 S4.4 分镜图放进 References。成片用前 4 秒，切在碰杯的“叮”上。

```
S4.4 · Wine Bar, the Answer · 0:37.5–0:41.5

Length: 5 s (final cut uses the first 4 s) · Format: vertical 9:16
First frame: [插入 S4.3 成片的最后一帧] · Last frame: [插入 S4.4 分镜图]
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The first frame continues the previous clip and the storyboard frame is the last frame: end exactly on its composition. Keep the painting style, palette and outfits of both frames. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Emma wears the deep wine-red top, Maya the ink-blue blazer.

Setting held throughout: the same two-shot at the same wine bar table: amber light, Emma on the left, Maya on the right, a stemmed glass in front of each. The phone lies between them, screen up and dark.

Transition in: the clip carries straight on from its first frame with no change of framing: Emma's eyes are on the dark phone.

[0:00–0:01.5] Emma's hand goes to the phone, hovers over it for one beat, then turns it face-down on the table, dark back cover up. A slow pull-back begins, returning to the full two-shot.
[0:01.5–0:02.5] She looks up at Maya. Her shoulders drop; she is sure. "Eleven. I'm in."
[0:02.5–0:03.5] Maya's whole face lights up: "Finally." Both lift their glasses.
[0:03.5–0:04] Transition out: the two glasses meet in the centre of the frame, below their chins, with one bright clink. The face-down phone sits alone at the bottom of the frame.
[0:04–0:05] Hold on that composition, both smiling at each other, the clink ringing out.

Sound: the phone set down on wood, their lines (Emma: warm, mid-low, settled; Maya: bright, delighted), one bright clink that rings out, bar murmur. No music, no narration.
```

### S4.5 · 还在原位　｜0:41.5–0:44

深夜的厨房，只有冰箱的光。那盒剩菜还在上层原位。她拿出来，丢进垃圾桶，关上冰箱门，画面黑掉。

剪辑：成片用前 2.5 秒，切在画面全黑的那一帧。这是全片唯一一次黑场。

```
S4.5 · Emma's Kitchen, Friday Late Night · 0:41.5–0:44

Length: 4 s (final cut uses the first 2.5 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.5 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears her beige coat over the deep wine-red top.

Setting held throughout: the far right end of Emma's open kitchen, late Friday night. The room is dark and the window is black; the open fridge is the only light. The same cream retro fridge as on Monday morning, lower door open toward the right front of the frame, freezer door closed. The clear box with the blue lid and red-sauce pasta sits exactly where it was, alone on the right of the top shelf. Emma stands on the left, eyes down on the box, her right hand just closing on its near end. A narrow grey bin stands to the right of the fridge, its open mouth clearly visible. No phone anywhere in the frame.

Transition in: the clip opens on stillness and near darkness: half a second of her just looking at the box in the fridge light.

[0:00–0:00.5] Static. She looks at the box. Her face is calm, already decided.
[0:00.5–0:02] She lifts the box off the shelf, turns to the bin on the right and drops it in. One dull thud.
[0:02–0:02.5] Transition out: her other hand pushes the fridge door shut. The wedge of cold light narrows across her face and goes out, and the frame falls to near black.
[0:02.5–0:04] Hold on black.

Sound: fridge hum, the box sliding off the glass shelf, the thud in the bin, the door sealing, then silence. No dialogue, no music, no narration.
```

## S5 · 周日·早午餐

### S5.1 · 蜡烛还亮着　｜0:44–0:47

阳光里的露台。Maya 吹灭蜡烛，大家鼓掌，Emma 喊“许个好的！”手机震了，她顺手拿起来低头看。

剪辑：成片用前 3 秒，切在她低头看手机的那一眼。

```
S5.1 · Café Terrace, Sunday Morning · 0:44–0:47

Length: 4 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here Emma wears a pale-blue knit top and Maya a cream dress.

Setting held throughout: a New York café terrace late on a Sunday morning, sunlight falling from the edge of an awning. Side-on medium shot of a small round table with four people. Emma in the left foreground, laughing toward Maya, hands about to clap. Maya, diagonally across on the right, leans in with pursed lips over one thin candle whose flame bends to one side. On a white plate, a strawberry cake already cut into slices but still in its round shape. A short-haired friend in a dark green top sits on Maya's left; a friend with her hair tied up, in a light brown top, on her right. By Emma's left hand, her dark phone and a glass; by her right hand, a silver fork.

Transition in: the clip opens bright and loud, with no easing in: Maya's breath is already on the candle and the flame goes out in the first half second.

[0:00–0:01] Gentle handheld. The flame goes out. Emma calls over the others, bright: "Make it a good one!"
[0:01–0:02] Everyone claps and laughs. A thread of smoke curls up from the candle.
[0:02–0:03] Transition out: the phone beside Emma's glass buzzes. Still laughing, she picks it up with her left hand without thinking, and her eyes drop to the screen, which faces her and away from the camera.
[0:03–0:04] Hold on her looking down at the phone, the laugh still on her face, the table still noisy around her.

Sound: Maya's puff of breath, clapping, laughter, cups and cutlery, Emma's line (warm, mid-low, bright here), one phone buzz on the table. No music, no narration. No readable phone screen.
```

### S5.2 · 他在门外　｜0:47–0:50

全屏就是她手机里的视频。Theo 站在她家门口自拍，拎着一袋菜，袋口露出红绳扎的迷迭香：“惊喜。今天酱我来做。”

剪辑：成片用前 3 秒，切在他笑着等回应的时候。剪辑时把露台的环境声压低垫在下面。

```
S5.2 · Outside Emma's Door, Theo's Selfie Video · 0:47–0:50

Length: 4 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.2 分镜图] (first frame)
References: Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Theo must match his character reference exactly: 33, light golden-brown short straight hair with a short wispy fringe, grey-green eyes, broad rounded jaw, clean-shaven, same face. Here he wears a light grey jacket.

Setting held throughout: the shared hallway outside Emma's apartment on the same Sunday morning. The whole frame is Theo's own front-camera selfie video. His face is in the upper left; right behind him is a closed dark grey-green door with a brass peephole, a cream door frame and a strip of warm white wall. Soft morning light from the side. On the right, held up beside his face, a kraft paper bag full of vegetables with a bunch of needle-leaf rosemary tied with a thin red string sticking out of the top. Only Theo is in the frame.

Transition in: the clip opens with him already grinning straight into the lens, about to speak, with a slight selfie-arm wobble from the first frame.

[0:00–0:02] Handheld selfie framing at arm's length. He says, pleased with himself, a little out of breath: "Surprise. I'm making the sauce." On "sauce" he lifts the bag so the red-tied rosemary bobs toward the middle of the frame.
[0:02–0:03] Transition out: he holds the grin with his eyebrows up, waiting for her answer, the bag still raised. The door behind him stays shut.
[0:03–0:04] Hold on his waiting face.

Sound: his voice through a phone microphone, slightly compressed, with a little hallway echo (Theo: warm, easy baritone), paper bag rustle. No music, no narration. No phone, no viewer's hand, no video-player interface, no play button, no frame around the image.
```

### S5.3A · 她有一瞬想走　｜0:50–0:52

她的脸。笑慢慢收住，变成一种更软的表情，身体往前探了一下像要起身。没起来。她举起手机。

剪辑：成片用前 2 秒，切在手机还在往上举的时候。她看到视频时的心动要是真的。

```
S5.3A · Café Terrace, Emma's Face · 0:50–0:52

Length: 4 s (final cut uses the first 2 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.3A 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a pale-blue knit top.

Setting held throughout: the same sunlit café terrace. Close on Emma's three-quarter profile from the table side. Her left hand holds her dark phone at the bottom edge of the frame, screen toward her; only a corner of it shows. Her eyes are down on it, a trace of a laugh on her mouth, lips slightly parted, shoulders tipped a little forward. Behind her on the right, Maya and the friends are warm out-of-focus shapes.

Transition in: the clip opens on her face with the laugh from a moment ago still on her mouth and her eyes already on the phone.

[0:00–0:01] Static. The laugh fades into something softer and more private. She still likes him, and it shows. Her weight tips forward as if she is about to get up.
[0:01–0:01.5] She doesn't get up. A burst of laughter from the table behind her pulls her eyes up toward her friends. One small breath in.
[0:01.5–0:02] Transition out: she raises the phone up through the frame, turning it toward the table. The phone is still rising at 0:02.
[0:02–0:04] Hold the move: the phone comes up to eye level at the edge of the frame, her eyes on her friends.

Sound: terrace chatter, laughter off screen, one small breath in. No dialogue, no music, no narration. No readable phone screen.
```

### S5.3B · 她回的是一张照片　｜0:52–0:54

她举着手机对准桌子，Maya 捧着蛋糕，朋友们挤进来冲镜头挥手。拍下，发送，把手机放下去。

剪辑：成片用前 2 秒，切在手机向下出画的时候。快门声和发送声要听得见，观众靠它们看懂她是在回复他。

```
S5.3B · Café Terrace, the Photo · 0:52–0:54

Length: 4 s (final cut uses the first 2 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.3B 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Emma wears the pale-blue knit top, Maya the cream dress.

Setting held throughout: the same round table and the same four people, camera at the table side. Emma in the left foreground holds her phone upright in her left hand with its rear camera pointed at the three friends across the table; from this side only the thin edge of the phone shows. Maya holds up the white cake plate with both hands; the single candle is out. The short-haired friend in dark green and the friend in light brown press in beside her, smiling and waving at Emma's phone.

Transition in: the clip opens with the phone already up and aimed, and the friends already squeezing into the picture, mid-wave.

[0:00–0:01] Static. The three friends wave and grin at the lens of Emma's phone, not at the camera filming the scene. Maya lifts the cake a little higher. Emma's thumb taps once: a soft shutter click.
[0:01–0:01.5] Her thumb taps again: a quiet send swoosh.
[0:01.5–0:02] Transition out: she lowers the phone toward the table, turning it over as it goes down and out of the bottom of the frame.
[0:02–0:04] Hold. The friends relax and laugh, and Maya sets the cake plate down on the table.

Sound: terrace chatter, laughter, one shutter click, one send swoosh. No dialogue, no music, no narration. No readable phone screen.
```

### S5.3C · 叉起一口蛋糕　｜0:54–0:56

整张桌子。扣着的手机又震了一下，酒杯轻轻一响，她的叉子停了一瞬，没有去翻。Maya：“吃蛋糕吗？”Emma：“当然。”

剪辑：成片用前 2 到 3 秒，切在她吃下那一口。最后一条消息观众听不到，手机始终扣着。

```
S5.3C · Café Terrace, the Whole Table · 0:54–0:56

Length: 5 s (final cut uses the first 2 to 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.3C 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Emma wears the pale-blue knit top, Maya the cream dress.

Setting held throughout: the same terrace seen from the same side but farther back, the whole round table in the sun. Maya on the right, smiling at Emma; the white cake plate sits on the table between them, candle out. Emma in the left foreground, eyes on Maya, a silver fork in her right hand with a small bite of strawberry cake just lifted off the plate. Her dark phone lies face-down beside her glass by her left hand, camera lens up. The other two friends lean on the table.

Transition in: the clip opens with Emma's left hand lifting away from the phone she has just laid face-down. A very slow pull-back runs through the whole shot.

[0:00–0:01] The face-down phone buzzes once against the table and the glass beside it rattles faintly. Emma's fork stops in mid-air and her eyes drop to the phone for an instant. She doesn't touch it.
[0:01–0:02] Maya, watching her, gently: "Cake?" Emma looks up at her with a small, real smile: "Obviously."
[0:02–0:03] She eats the bite. The table bursts out laughing about something else.
[0:03–0:05] Transition out: the pull-back settles on the whole table in the sun, the phone still face-down and untouched in the lower part of the frame. Hold.

Sound: one phone buzz on the table and a faint glass rattle, their two lines (Maya: bright voice, gentle here; Emma: warm, mid-low), terrace chatter and laughter carrying on. No music, no narration. The phone is never turned over.
```

---

## 补帧：S4.2 拆成两镜后要新出的两张图

剧本里 S4.2 已经拆成 s4.2a（Maya 单人）和 s4.2b（Emma 反应），分镜里只有一张双人的 S4.2。两张补帧都从已确认的 S4.2 出发。最快的做法是把 S4.2 定稿图分别裁成 Maya 半边和 Emma 半边的 9:16 再放大；想要更干净的近景，就用下面两条在 Seedream 里做局部重构。格式沿用 ChatGPT 那份。

**S4.2A · Maya 的单人镜头**

挂图：只挂已确认的 S4.2 定稿图。保留服装、灯光、酒杯和窗景。

```
竖屏 9:16，单幅静态画面，沿用参考图的手绘 2D 画风。
同一张酒吧窗边圆桌，同样的琥珀色吊灯和虚化的窗外灯光。镜头从桌侧推近到右侧的 Maya，胸部以上的单人近景。Maya 穿墨蓝色外套和砖红色细针织上衣，眼睛垂向自己面前的细脚酒杯，唇瓣微开，嘴角藏着一点笑。画面左缘的虚焦处，是 Emma 握着手机举到一半的右手和酒红色袖口，手机竖着，屏幕背向镜头。Emma 的脸不入画。
无画面文字、字幕、界面、边框或拼格。
```

检查：只有 Maya 一张脸，她没有看 Emma。左缘那只手和手机要认得出来。

**S4.2B · Emma 的反应**

挂图：只挂已确认的 S4.2 定稿图。保留服装、灯光和手机的样子。

```
竖屏 9:16，单幅静态画面，沿用参考图的手绘 2D 画风。
同一张酒吧窗边圆桌，同样的琥珀色吊灯。镜头从桌侧推近到左侧的 Emma，胸部以上的单人近景，四分之三侧脸朝向画面右边的 Maya。Emma 穿深酒红色上衣，米色外套搭在身后的椅背上。她右手把手机竖在下巴前，离嘴还有半掌距离，拇指悬在屏幕之外，屏幕朝向她自己。她嘴唇闭着，眼睛看着 Maya，先前的笑还留了一点。画面右缘只留 Maya 墨蓝色外套的虚焦肩膀，Maya 的脸不入画。
无画面文字、字幕、界面、边框或拼格。
```

检查：停在半空的手和她的眼神是重点。Maya 只露肩膀。

## 分镜图和剧本对不上的地方，我是这样处理的

- **S1.1。** 分镜图是搂肩对视，剧本写的是握着手、镜头从手上移到侧脸。视频 prompt 跟分镜图走：他摩挲的是她的肩膀，这是你给的两个选项之一。原来“同一个手部构图”的呼应，改成了“他的手在她肩上一握，切到她的指尖推饭盒”。`script-v6.md` 里 s1.1 的那两行我没有动。
- **S3.1。** 分镜图里她已经指着迷迭香了，所以视频里是他先问、她用指尖点一下那把香草再说台词。台词没改。
- **S4.4。** 分镜图画的是碰杯之后，手机已经扣下。所以它做尾帧，翻手机的动作放在这条视频的前 1.5 秒。
- **S5.3。** 剧本是一个 6 秒的镜头，分镜给了 A、B、C 三张，我按三条视频写，各 2 秒左右。
- **S5.3C 的顺序。** 手机先震，她的叉子停一下，Maya 才问“吃蛋糕吗”。这样“她没有翻开”是一个看得见的选择。

## 时长

按剧本每个镜头的时长写的，合计 56 秒。唯一放不下的是 S2.2：两句语音按正常语速大约 7 秒，比剧本多 1 秒。全片预计 57 秒，加片尾卡 58 秒，仍在 60 秒以内。
