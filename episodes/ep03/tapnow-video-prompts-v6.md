# EP. 03 · 周日男友 / The Sunday Boyfriend · 图生视频 Prompt（TapNow）

依据：`episodes/ep03/script-v6.md`（2026-12-15 修订版）和你发来的 12 张实际分镜图，每一张都对照过。
一共 16 条视频，14 张图：现有的 12 张，加酒吧两张单人补帧 S4.2A、S4.2B（从 S4.1 图生图，prompt 在 `bar-singles-image-prompts.md`）。

| 分镜图 | 用在哪 |
|---|---|
| S1.1、S1.2、S2.1、S2.2、S3.1、S3.2、S4.5、S5.1、S5.2、S5.3B | 各一条视频 |
| S4.1 | 酒吧第 1 段用它做首帧；第 2 段的首帧是第 1 段视频的最后一帧 |
| S4.2A、S4.2B（新） | 各一条：Maya 单人、Emma 单人 |
| S5.3A | 两条：S5.3A，和结尾的 S5.3C |

## 怎么用

- 格式照 EP. 02 那条 Scene 1 写：标题、Length、Format、Storyboard frame、References，然后是 Prompt。方括号里的「插入…」换成 TapNow 里对应的图片节点。
- 分镜图都当**首帧**用。酒吧第 2 段的首帧不是分镜图，是第 1 段视频的最后一帧，导出或截图就行。TapNow 里如果有续写、延长视频的功能，用它也一样。
- 每条标题后面的时间是成片里的位置，按“成片用前 N 秒”累加得到。方括号里的时间码是单条视频内部的时间。每条的最后一段都是 hold，生成时长比成片多 1 到 2 秒，剪的时候有余量。模型没有这个时长档位就选更长的一档，多出来的时间会落在 hold 上。
- 每条里的 `Transition in` 写的是这条视频第一帧起画面上已经在发生什么，`Transition out` 写的是切走之前画面上最后发生什么。接点怎么剪、声音怎么接，看下面的转场总表。
- 台词按模型原生配音加口型写。你如果单独配音，在 Sound 那行加一句 `No spoken audio; lips move as written.`，口型时间不变。括号里的音色描述（warm, mid-low 之类）是我按角色写的，你有前两集定下的音色描述就替换掉。
- 全片零后期的原则不变：画面里没有任何文字，手机屏幕要么不朝镜头，要么是一片空白的光。

## 转场总表

全片 18 个接点（含开场和片尾卡），都是硬切，没有叠化和特效。靠动作接动作、光接光、视线接画面，以及声音提前或拖后来接。

| 接点 | 画面怎么接 | 声音怎么接 |
|---|---|---|
| 开场 → S1.1 | 冷开场，不淡入。第一帧就是对视，台词第一秒出来。 | 无前奏，直接是他的声音。 |
| S1.1 → S1.2 | 手势接手势：他的手在她肩上轻轻一握，切到她的指尖把饭盒推到位，然后她拿起手机按住录音。金色暖光切冷蓝晨光。 | 不做声音提前。录音的那一声“嘀”在第 3.5 秒，“Happy Monday.” 紧跟着，反差仍在前 4 秒内。 |
| S1.2 → S2.1 | 冰箱门从右边关上，奶白门板扫满画面，等于一次画面内的划像。切到浴室暖白灯下的镜子。 | 关门的闷响落在切点上，然后只剩刷牙声。 |
| S2.1 → S2.2 | 手机的光灭掉是出点。镜子里的她切到车窗上的她，这一场两个镜头里她都对着自己的倒影。 | 浴室的安静直接切进雨声和引擎声。这里不做声音提前，那一秒安静要留着。 |
| S2.2 → S3.1 | 光接光：她看向玻璃上的倒影，窗里那团橙色的路灯光晕涨开、扫过，画面提亮，切进阳光下的市集。 | 雨声骤停，市集的人声第一帧就是满音量。 |
| S3.1 → S3.2 | 方向相反的动作：迷迭香向下落进纸袋，切到她把木勺向上、向后递到他嘴边，锅里的蒸汽在升。她选的那把香草进了锅。 | 他的笑声拖过切点半秒，叠在酱汁的咕嘟声上。 |
| S3.2 → S4 第 1 段 | 停在他下巴搁在她肩上、两人不动的笑上，午后的白光切进酒吧的琥珀色吊灯。酒吧开在 Maya 指尖点桌面的那一下。 | 可选：Maya 的 “My birthday.” 提前半秒压在厨房上，紧跟 “Next Sunday”。同一个周日被两个人约了。 |
| S4 第 1 段 → S4.2a | 动作接动作：Emma 的手机举到下巴前停住，切到 Maya 单人，画面左缘就是那只停住的手机。 | 酒吧底噪连续。 |
| S4.2a → S4.2b | 切在静止上：Maya 话音落下、嘴角一翘，切到 Emma 僵住的近景。 | Maya 说完留两三帧空白再切，僵住才有分量。 |
| S4.2b → S4 第 2 段 | 位置接位置：单人里手机在她下巴前、眼睛落向手机，切回双人，手机在同一个位置，她把它放到桌上。 | 发送的轻响接手机放到木桌上的声音。 |
| S4 第 2 段 → S4.5 | 切在碰杯上。琥珀色的暖光切进深夜的厨房，只有冰箱透出冷白的光。双人镜头切到她一个人的全身远景。 | 碰杯的“叮”拖进厨房半秒，下面是冰箱的嗡嗡声。 |
| S4.5 → S5.1 | 冰箱门关上，冷光消失，厨房暗成一片蓝。饭盒落进垃圾桶，切点就在那一下。深夜的暗蓝直接切到早晨的太阳，蜡烛正被吹灭。 | 垃圾桶里的那声闷响落在切点上，紧接着是吹蜡烛和掌声。 |
| S5.1 → S5.2 | 视线接画面：她举着拍蜡烛的手机在手里震了，她把屏幕转向自己低头看，镜头慢慢推向她和手机。下一个画面全屏就是她看到的视频。 | 露台的环境声压低，继续垫在他的视频下面，观众才知道这是她在桌边看的。 |
| S5.2 → S5.3A | 脸接脸：他笑着等回应，切到她的近景，她正低头看着这段视频，笑是软的。他看镜头，她看手机，视线是对上的。 | 他的声音一停，露台的笑声回到正常音量。 |
| S5.3A → S5.3B | 动作接视点：她把手机举起来对准朋友，切到手机镜头里看到的画面，三个人正冲镜头挥手。 | 连续，快门声在这一条里。 |
| S5.3B → S5.3C | 视点接回她的脸：手机放下，画面往下掉，切回和 S5.3A 同一个近景，她正低头看着手里的手机，点了发送。 | 快门声之后是发送声。 |
| S5.3C → 片尾卡 | 停在她抬头看向朋友的笑上，硬切。手机已经不在画面里。 | 露台的笑声多拖半秒到片尾卡上。 |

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
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Theo must match his character reference exactly: early 30s, short sandy-blond hair swept up off his forehead, grey-green eyes, broad jaw, same face. Here Emma wears an oatmeal knit sweater and Theo a forest-green knit sweater.

Setting held throughout: Emma's living room at Sunday dusk. Low golden sun from the window on the left, a cream-shaded floor lamp behind the couch, a walnut bookshelf soft in the background on the right, pale sage walls. On the cream couch, Emma on the left rests her head against Theo's chest and shoulder and looks up at him; Theo on the right has his arm around her, his hand resting on her shoulder at the left of the frame, and looks down at her with a small smile. One cream knitted blanket covers them both and fills the lower part of the frame. No phone anywhere.

Transition in: cold open, no fade-in. The first frame is already inside the moment: eye contact, his hand resting on her shoulder.

[0:00–0:01] Two-shot at eye level, static. Looking down at her, Theo murmurs right away, low and warm: "I love Sundays." His thumb starts moving slowly back and forth on her shoulder.
[0:01–0:02] Emma's smile widens. She closes her eyes and settles her head deeper against him. His thumb keeps stroking her shoulder. Very slow push-in toward their faces and his hand.
[0:02–0:02.5] Transition out: his hand gives her shoulder one small, gentle squeeze and rests there.
[0:02.5–0:04] Hold on that pose. Her eyes stay closed, the golden light stays steady, nothing new happens.

Sound: Theo's murmured line (warm, easy baritone, natural American English, close), soft knit rustle, quiet room tone. No music, no narration.
```

### S1.2 · 上层的蓝盖饭盒　｜0:02.5–0:06.5

周一清晨的冷光。她的手把蓝盖饭盒推到位，然后从台面上拿起手机，举到镜头前，拇指按住录音，对着手机说话。说完拇指一松，发送，手放下，冰箱门扫满画面。

剪辑：成片用前 4 秒，切在关门的闷响上。比剧本多 1 秒，是给拿起手机、按住录音这个动作的，观众要靠它看懂她在给他留语音。

```
S1.2 · Emma's Kitchen, Monday Morning · 0:02.5–0:06.5

Length: 5 s (final cut uses the first 4 s) · Format: vertical 9:16
Storyboard frame: [插入 S1.2 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Only Emma's hands and the sleeves of her light-blue shirt are seen; her face stays out of frame for the whole clip. The phone's screen is never visible: it always faces her, its back to the camera.

Setting held throughout: the fridge in Emma's kitchen on a Monday morning, cool pale daylight. Close on a cream retro fridge: the freezer door on top is closed, the lower door stands open along the right edge of the frame, and the inside is lit cold white. A clear glass food box with a blue lid, spaghetti in red sauce inside, sits alone on the upper shelf. Emma's hand reaches in from the lower left in a light-blue shirt sleeve, index finger touching the near corner of the box. Back left, out of focus: a wooden counter, white tiles and her phone propped upright on the counter.

Transition in: no fade. The clip opens on action: her fingertip is already nudging the box into place.

[0:00–0:01] Close-up, static. Her fingertip nudges the box square on the shelf and lets go. Her hand goes to the counter at the back left, picks up the phone and brings it into the lower foreground, close to the lens, back of the phone to the camera, held upright the way you hold a phone to your mouth. Her thumb presses down on the hidden screen: a short record tick.
[0:01–0:01.5] Holding the phone there, she speaks toward it, bright and brisk, half her mind elsewhere: "Happy Monday."
[0:01.5–0:03.5] Still talking into the phone without a pause, the blue-lidded box on the shelf behind it: "You forgot your leftovers, so I'm saving you a box." On "box" her other hand enters from the left and gives the lid one light pat.
[0:03.5–0:04] Transition out: her thumb lifts off the screen with a soft sent whoosh and the phone hand drops out of the bottom of the frame. In the same easy motion the cream fridge door swings shut from the right, sweeping across the frame until its flat cream surface fills it. It seals with a soft thud.
[0:04–0:05] Hold on the closed cream door. Off screen, a bag is picked up and quick footsteps walk away.

Sound: a short record tick, Emma's voice close to the phone (warm, mid-low, natural American English, one unbroken sentence), fridge hum, the pat on the lid, a soft sent whoosh, the door thud, footsteps leaving. No music, no narration.
```

## S2 · 其余六天

### S2.1 · 镜子里的停顿　｜0:06.5–0:09.5

深夜刷牙。台面上的手机已经亮着，他两秒的语音放完，她含着牙刷等下一句，没有。手机的光灭了。

剪辑：成片用前 3 秒，切在手机光灭掉的那一刻。中间那半秒到一秒的安静不要盖任何声音。

```
S2.1 · Emma's Bathroom, Late Night · 0:06.5–0:09.5

Length: 5 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S2.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears mist-blue pajamas. Theo is never seen.

Setting held throughout: Emma's small bathroom, late at night. Over her shoulder into a large round-cornered mirror with a brass frame; a bar light above it gives soft warm-white light. Pale sage-green tiles, a white sink with a curved tap, a wooden cabinet below, a white mug on the left of the counter. The only clear face in the frame is Emma's reflection, centred in the mirror: toothbrush in her mouth, eyes lowered. On the right of the counter lies her phone, screen up, already glowing a blank pale blue with nothing readable on it. In the right foreground, out of focus, the back of her head and her shoulder.

Transition in: the clip opens mid-brush, in the second after the phone has lit up: one last slow stroke of the toothbrush and her hand stops.

[0:00–0:02] Static. Toothbrush still in her mouth, her lowered eyes slide across to the glowing phone. Theo's voice plays from the phone speaker, small and tinny, warm, a little breathless, as if he is walking down a street: "Ha, nice. Thank you."
[0:02–0:02.5] Silence. She doesn't move. Her eyes stay on the phone, waiting for a second message. Nothing comes.
[0:02.5–0:03] Transition out: the phone's glow goes dark. Her eyes come back up to her own face in the mirror.
[0:03–0:05] Hold. Slowly, she starts brushing again, looking at herself.

Sound: quiet bathroom room tone, toothbrush bristles, the short voice message from a small phone speaker with street noise behind it (Theo: warm, easy baritone), then near silence, then slow brushing. No music, no narration. The phone screen stays a blank glow: no text, no interface.
```

### S2.2 · 没发出的邀请　｜0:09.5–0:16.5

雨天的公交车，全片唯一以手机为主体的镜头。录到一半取消，重录成一句，望向窗外，焦点落到玻璃上的倒影，一道车灯扫过。

剪辑：成片用到最后的光晕，大约 7 秒，比剧本的 6 秒长 1 秒（两句语音按正常语速放不进 6 秒）。模型单次不到 8 秒时，在 0:05 处拆开，后半段用前半段的尾帧做首帧，prompt 只留 0:05 之后的几行。

```
S2.2 · City Bus, Rainy Dusk · 0:09.5–0:16.5

Length: 8 s (final cut uses about 7 s) · Format: vertical 9:16
Storyboard frame: [插入 S2.2 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a charcoal-grey coat over a cream ribbed turtleneck.

Setting held throughout: a city bus at rainy dusk, window seat. Extreme close profile of Emma facing the rain-streaked window on the right. She holds a dark phone upright at a slight angle, its lower edge just in front of her parted lips; the camera sees only the dark back and edge of the phone, never its screen. Her face is reflected large and clear in the wet glass on the right, with a soft orange streetlight blur low in the window. Cold blue-grey light.

Transition in: the clip opens with her already recording: phone at her mouth, lips already moving, the bus already rolling. No settling in.

[0:00–0:03] Static, with the slow sway of the bus. She speaks quietly into the phone, hopeful, a little careful: "I walked past that Italian place you told me about."
[0:03–0:04.5] "Maybe this week we could..." She trails off, lips still parted. She tilts the phone a little away from her mouth, her thumb makes one small sideways slide on the hidden screen and lifts off: cancelled.
[0:04.5–0:05] She breathes out through her nose, eyes down.
[0:05–0:06.5] She brings the phone back to her lips, presses her thumb down and says it lightly, as if it cost her nothing: "Hey. How's your week?" Her thumb lifts: sent.
[0:06.5–0:07.5] She lowers the phone out of the bottom of the frame and turns her eyes to the window, meeting her own reflection in the wet glass. Focus shifts from her face to the reflection.
[0:07.5–0:08] Transition out: the orange streetlight blur in the glass swells and sweeps across the window as the bus moves, and the whole frame blooms warm and bright. Hold the brightness to the last frame.

Sound: bus engine hum, rain on the window, her two quiet lines (Emma: warm, mid-low, close to the phone), one soft sent tick. No music, no narration. No readable screen, no interface.
```

## S3 · 又一个周日

### S3.1 · 闻的是罗勒，指的是另一把　｜0:16.5–0:20.5

阳光下的市集。她自己举着罗勒在闻，他放下中间那把，只举着红绳扎的迷迭香问她。她用指尖点了点迷迭香。他笑场，把它放进纸袋。

剪辑：成片用前 4 秒，切在迷迭香落进纸袋。他的笑声留着，拖过切点。

```
S3.1 · Farmers' Market, Sunday Morning · 0:16.5–0:20.5

Length: 5 s (final cut uses the first 4 s) · Format: vertical 9:16
Storyboard frame: [插入 S3.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Theo must match his character reference exactly: early 30s, short sandy-blond hair swept up off his forehead, grey-green eyes, broad jaw, same face. Here Emma wears a light oatmeal top and Theo a blue shirt with rolled sleeves.

Setting held throughout: an open-air farmers' market in New York on a sunny Sunday morning, under a canvas canopy, stalls and crates soft in the background. Close two-shot from the chest up. Emma on the left holds a bunch of broad-leaf basil up to her nose with one hand; her other hand points an index finger across toward Theo's herbs, a smile hidden in her eyes. Theo on the right holds up a bunch of herbs in each hand: a soft leafy bunch in the middle of the frame, and on the right a bunch of needle-leaf rosemary tied with a thin red string. He is trying to keep a straight face. An open kraft paper bag stands on the stall at the bottom of the frame.

Transition in: the clip opens in the middle of the game: herbs already up, the basil already at her nose, market noise at full level from the first frame.

[0:00–0:01.5] Static with a little handheld life. Theo lowers the leafy middle bunch out of the bottom of the frame and holds the red-tied rosemary up next to her basil, mock serious: "Basil or the other one?" Emma breathes in the basil with her eyes on him.
[0:01.5–0:03] She lowers the basil and taps the red-tied rosemary with her pointing finger, teasing and certain: "The other one. Obviously."
[0:03–0:04] Transition out: his straight face breaks into a laugh. He drops the red-tied rosemary into the open paper bag at the bottom of the frame; the camera tilts down a little to follow it in.
[0:04–0:05] Hold on the bag with the red-tied rosemary settling inside, his laugh still going above the frame.

Sound: market chatter, birds, paper bag rustle, their two lines (Theo: warm, easy baritone; Emma: warm, mid-low, amused), his laugh. No music, no narration.
```

### S3.2 · 灶台边试味道　｜0:20.5–0:25.5

同一个周日。她刚吹了吹那勺酱，头也不回地把木勺往后递到他嘴边。他尝了一口认输，说下周日酱他来做。她：“口气不小。”

剪辑：成片用前 5 秒，切在他把下巴搁到她肩上、两人不动的时候。

```
S3.2 · Emma's Kitchen, Sunday Dusk · 0:20.5–0:25.5

Length: 6 s (final cut uses the first 5 s) · Format: vertical 9:16
Storyboard frame: [插入 S3.2 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Theo must match his character reference exactly: early 30s, short sandy-blond hair swept up off his forehead, grey-green eyes, broad jaw, same face. Same clothes as at the market: her light oatmeal top, his blue shirt with rolled sleeves.

Setting held throughout: Emma's kitchen on the same Sunday, warm late-afternoon sun from the window on the left, white tiles, a butcher-block counter. Side-on medium shot. Emma stands at the black stove in profile, facing left, holding a wooden spoon of red sauce up in front of her lips, smiling, her eyes sliding back toward Theo. Theo stands close behind her on the right, his arms around her waist and his hands clasped in front of her, looking over her shoulder at the spoon. A dark pot of red sauce steams on the stove at the bottom left; one corner of the green island shows at the bottom right.

Transition in: the clip opens with the spoon already up and steam already rising: Emma has just blown on the spoonful.

[0:00–0:01] Static. Without turning around, Emma swings the spoon back over her shoulder to Theo. He leans in and tastes it. His eyebrows go up.
[0:01–0:03.5] He gives in, warm and amused, close to her ear: "Okay, you win. Next Sunday I'm doing the sauce." Emma lowers the spoon toward the pot, eyes on the sauce, smiling without turning around.
[0:03.5–0:04.5] Emma, dry, still not turning: "Bold." He laughs quietly into her shoulder.
[0:04.5–0:05] Transition out: he rests his chin on her shoulder, she gives the sauce one slow stir, and steam keeps curling up from the pot.
[0:05–0:06] Hold. They stay close and still, smiling, warm light steady.

Sound: sauce simmering, the spoon against the pan, their lines (Theo: warm, easy baritone; Emma: warm, mid-low, dry), his quiet laugh. No music, no narration.
```

## S4 · 周五

### S4 第 1 段 · 生日邀请（剧本 s4.1）　｜0:25.5–0:29.5

双人镜头。Maya 一只手指着 Emma、另一只手点着桌面提条件。Emma 说“等我一下”，把手机举到下巴前。Maya 坐回去，垂眼看自己的酒杯。

剪辑：首帧挂 S4.1 分镜图。成片用前 4 秒，切在手机到下巴前停住的那一刻。整条生成完后导出最后一帧，给第 2 段做首帧。

```
S4 part 1 · Wine Bar, Friday Night · 0:25.5–0:29.5

Length: 5 s (final cut uses the first 4 s; part 2 starts from the last frame) · Format: vertical 9:16
Storyboard frame: [插入 S4.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here Emma wears a deep wine-red top, with her cream coat over the back of her chair; Maya wears a navy blazer over a rust-red top.

Setting held throughout: a small New York wine bar on a Friday night, a round wooden table by a big window, one amber pendant lamp above it, the blue evening street and warm shop windows blurred outside. Side-on two-shot at eye level: faces in the upper half, table in the lower third. Emma on the left, smiling toward Maya. Maya on the right, leaning in, one index finger raised and pointing at Emma, the other fingertip on the table. A glass of red wine in front of each. Emma's phone lies flat on the table by her right hand, screen up, dark and blank.

Transition in: the clip opens on a beat: Maya's fingertip taps the table on the very first frame.

[0:00–0:03] Static two-shot. Maya lists her terms, quick and dry, her raised finger marking each one in the air while her other fingertip taps the table, eyes locked on Emma: "My birthday. Sunday at eleven. And don't say you'll let me know." Emma laughs without a sound, her fingers closing around the phone.
[0:03–0:04] Emma, light: "One sec." Transition out: she lifts the phone off the table and brings it upright in front of her chin, screen toward herself, and it stops there. Maya sits back, drops her hand to the stem of her glass and lowers her eyes to her wine.
[0:04–0:05] Hold. Both are still: Emma with the phone at her chin, drawing a breath to speak; Maya looking down at her glass.

Sound: low bar murmur, glasses, fingertip taps on wood, their lines (Maya: bright, dry, quick; Emma: warm, mid-low). No music, no narration. The phone screen is never visible.
```

### S4.2a · 她的台词被抢了 · Maya 单人　｜0:29.5–0:31.5

Maya 的单人近景。她看着酒杯头也不抬，用 Emma 的语气先把那句话说了，嘴角微微一翘。画面左缘是 Emma 举到下巴前、停住的手机。

剪辑：首帧挂 S4.2A 单人图（从 S4.1 图生图得到，prompt 在 bar-singles-image-prompts.md）。成片用前 2 秒，切在她话音落下、嘴角一翘的静止上。她是逗朋友，不是讽刺。

```
S4.2a · Wine Bar, Maya · 0:29.5–0:31.5

Length: 4 s (final cut uses the first 2 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.2A Maya 单人图] (first frame)
References: Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here she wears a navy blazer over a rust-red top.

Setting held throughout: the same wine bar table, same amber pendant light, blue evening street blurred in the window. Close single on Maya from the chest up, on the right side of the table, sitting back in her chair. Her eyes are lowered to her own glass of red wine, one hand on the stem, lips just parted, a smile hidden at the corner of her mouth. At the left edge of the frame, out of focus: Emma's hand in a wine-red sleeve holding her phone upright at chin height, its back to the camera. Emma's face is not in the frame.

Transition in: the clip opens on stillness: the phone at the left edge is already up and frozen, Maya already looking down at her glass.

[0:00–0:02] Static. Without looking up from her glass, Maya says it first, flat and easy, in a soft imitation of Emma's own cadence: "Hey. Are we doing Sunday?" She is teasing a friend she loves, never mocking. The phone at the edge of the frame does not move. Transition out: on her last word the corner of her mouth lifts and she goes still, eyes still on her glass.
[0:02–0:04] Hold. Maya still doesn't look up; she turns the stem of her glass a quarter turn. Nothing else moves.

Sound: low bar murmur, Maya's line (bright, dry voice, here deliberately soft and flat). No reaction sound from Emma. No music, no narration.
```

### S4.2b · 她的台词被抢了 · Emma 单人　｜0:31.5–0:34.5

Emma 的反应近景。手机停在下巴前，她僵住，笑收了一点。然后她还是说了，声音比平时小，拇指一松发送。手机留在下巴前不放下，眼睛落向手机。

剪辑：首帧挂 S4.2B 单人图（从 S4.1 图生图得到）。成片用前 3 秒，切在她的眼睛从 Maya 落向手机的那一下。注意手机不放下，第 2 段从同一个位置接。

```
S4.2b · Wine Bar, Emma · 0:31.5–0:34.5

Length: 4 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.2B Emma 单人图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a deep wine-red top, her cream coat over the chair behind her.

Setting held throughout: the same wine bar table, same amber light. Close single on Emma from the chest up, three-quarter view, turned toward Maya on the right. She holds her phone upright in her right hand just in front of her chin, thumb hovering off the screen; the screen faces her and is never visible. Her lips are closed, her eyes on Maya, the last of a smile still on her face. Maya's navy shoulder sits soft at the right edge of the frame; Maya's face is not in the frame.

Transition in: the clip opens on stillness: Emma is already frozen, phone at her chin.

[0:00–0:01] Static. She doesn't move. The smile slips a little. One blink.
[0:01–0:02.5] She brings the phone the last few centimetres to her mouth, presses her thumb down and says it anyway, smaller and quieter than usual: "Hey. Are we doing Sunday?" Her thumb lifts: sent. The phone stays up at her chin.
[0:02.5–0:03] Transition out: her eyes drop from Maya to the phone in her hand. The phone does not move.
[0:03–0:04] Hold on her face, eyes on the phone, the phone still at her chin.

Sound: low bar murmur, her quiet line close to the phone (Emma: warm, mid-low, smaller than usual), one soft sent tick. No music, no narration.
```

### S4 第 2 段 · 他的语音，她的回答（剧本 s4.3、s4.4）　｜0:34.5–0:43.5

回到双人镜头，接第 1 段的最后一帧：手机还在她下巴前。她把它平放到两只酒杯中间，手机震动亮起，Theo 的语音在桌上响，镜头慢推。Maya 抬眉、喝一口。手机暗下去，她把它翻过去扣下，镜头拉回：“十一点。我去。”“你终于来了。”碰杯。

剪辑：首帧挂第 1 段视频的最后一帧，不是分镜图。成片用前 9 秒，切在碰杯的“叮”上。模型到不了 10 秒就在 0:05.5 处拆成两条：后一条用前一条的最后一帧做首帧，prompt 只留 0:05.5 之后的几行。

```
S4 part 2 · Wine Bar, the Voice Message and the Answer · 0:34.5–0:43.5

Length: 10 s (final cut uses the first 9 s) · Format: vertical 9:16
First frame: [插入 S4 第 1 段视频的最后一帧]
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The first frame is the last frame of the previous clip: continue from it with the same framing, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Emma wears a deep wine-red top, with her cream coat over the back of her chair; Maya wears a navy blazer over a rust-red top. Theo is never seen.

Setting held throughout: the same wine bar table and the same side-on two-shot, continuing from the first frame. Emma on the left holds her phone upright at her chin, eyes down on it. Maya on the right sits back with her eyes on her glass of red wine. Amber pendant lamp above, the blue evening street blurred in the window.

Transition in: the clip carries straight on from its first frame with no change of framing: the phone is at Emma's chin and she is looking at it.

[0:00–0:01] Emma lowers the phone and lays it flat on the table between the two glasses, screen up and dark. Maya glances up at her, fond and amused, and lifts her glass to just under her lips.
[0:01–0:01.5] The phone buzzes against the wood and its screen lights up with a soft blank glow. Emma taps it once.
[0:01.5–0:04.5] Very slow push-in, keeping the table and the phone in the frame. Theo's voice message plays out across the table from the phone, upbeat and rushed, street noise behind him: "Probably! Crazy week. I'll let you know tomorrow, okay?" Both women listen without moving. On "let you know", one of Maya's eyebrows goes up a touch. Nothing else in her face changes: no eye-roll, no smirk.
[0:04.5–0:05.5] The message ends and the phone's glow fades to dark. Maya says nothing and takes one slow sip. Emma's eyes stay on the dark phone.
[0:05.5–0:07] Emma's hand goes to the phone, hovers over it for one beat, then turns it face-down on the table, dark back cover up. A slow pull-back begins, easing out to the full two-shot.
[0:07–0:08] She looks up at Maya. Her shoulders drop; she is sure. "Eleven. I'm in."
[0:08–0:09] Maya's whole face lights up: "Finally." Both lift their glasses. Transition out: the two glasses meet in the centre of the frame, below their chins, with one bright clink, the face-down phone alone on the table at the bottom of the frame.
[0:09–0:10] Hold on that composition, both smiling at each other, the clink ringing out.

Sound: low bar murmur, the phone set down on wood, a buzz on the table, the voice message through a small phone speaker (Theo: warm, easy baritone, cheerful), one sip, the phone turned over, their lines (Emma: warm, mid-low, settled; Maya: bright, delighted), one bright clink that rings out. No music, no narration. The lit screen is a blank glow: no text, no interface.
```

### S4.5 · 还在原位　｜0:43.5–0:46

深夜的厨房，冰箱的冷光。那盒剩菜还在上层原位。她拿出来，顺手关上冰箱门，走两步丢进窗下的垃圾桶。

剪辑：成片用前 2.5 秒，切在饭盒落进垃圾桶的那一声上。

```
S4.5 · Emma's Kitchen, Friday Late Night · 0:43.5–0:46

Length: 4 s (final cut uses the first 2.5 s) · Format: vertical 9:16
Storyboard frame: [插入 S4.5 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears her cream coat over the deep wine-red top, black trousers and flats.

Setting held throughout: Emma's kitchen late on Friday night, the window on the right black with a few city lights, the room in dim grey-blue light. Wide full-figure shot. The cream retro fridge stands in the middle: the freezer door on top is closed, the lower door stands open to the right, and the cold white light from inside is the brightest thing in the room. Emma stands in front of it on the left, in profile, her right hand on a clear food box with a blue lid and red-sauce pasta, which sits exactly where she left it on the top shelf. She looks down at it with the trace of a smile. A grey bin stands on the floor at the far right, beyond the open fridge door, under the window. White cabinets and a tiled counter on the left; a blurred corner of the island in the foreground. No phone anywhere in the frame.

Transition in: the clip opens on stillness: half a second of her just looking at the box in the fridge light.

[0:00–0:00.5] Static wide shot. She looks at the box. The trace of a smile leaves her face; she is calm, already decided.
[0:00.5–0:01.5] She lifts the box off the shelf and pushes the fridge door shut with her free hand. The cold light disappears and the kitchen drops into dim blue night.
[0:01.5–0:02.5] Transition out: she takes two steps to the grey bin under the window and drops the box in. One dull thud. Her empty hand falls to her side.
[0:02.5–0:04] Hold. She stands still by the bin in the dim light and does not look back at the fridge.

Sound: fridge hum, the box sliding off the glass shelf, the fridge door sealing, two footsteps, the thud in the bin, then silence. No dialogue, no music, no narration.
```

## S5 · 周日·早午餐

### S5.1 · 蜡烛还亮着　｜0:46–0:49

阳光里的露台。Emma 举着手机在拍，Maya 吹灭蜡烛，大家鼓掌，Emma 喊“许个好的！”手机在她手里震了，她低头看屏幕。

剪辑：成片用前 3 秒，切在她低头看手机的那一眼。

```
S5.1 · Café Terrace, Sunday Morning · 0:46–0:49

Length: 4 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.1 分镜图] (first frame)
References: Emma [插入 Emma 角色图] · Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here Emma wears a light blue-grey knit sweater and Maya a cream short-sleeved dress.

Setting held throughout: a New York café terrace late on a Sunday morning, warm sun, a striped awning and the café window behind, the street running away at the top left. High-angle wide shot of a small round table with four women. Emma sits in the left foreground with her back three-quarters to the camera, smiling toward Maya, holding her dark phone upright in one hand as if filming; the camera sees the back of the phone, never its screen. Maya sits in the right foreground, leaning in toward a strawberry cake on a plate that she holds at the edge of the table, lips parted over its single thin candle. Across the table, a friend with a ponytail in a mustard-yellow sweater and a friend with long dark hair in a sage-green T-shirt have their hands raised mid-clap. Plates, glasses of water and cutlery on the table.

Transition in: the clip opens bright and loud, with no easing in: Maya is already blowing and the candle goes out in the first half second.

[0:00–0:01] Gentle handheld. Maya blows out the candle and a thread of smoke curls up. Emma, filming, calls over the others, bright: "Make it a good one!"
[0:01–0:02] The two friends clap and everyone laughs. Maya sits back, grinning.
[0:02–0:03] Transition out: the phone buzzes in Emma's hand. Still laughing, she turns it toward herself and her eyes drop from Maya to the screen. Slow push-in toward Emma and the phone.
[0:03–0:04] Hold on her looking down at the phone, the laugh still on her face, the table still noisy around her.

Sound: Maya's puff of breath, clapping, laughter, cups and cutlery, Emma's line (warm, mid-low, bright here), one short phone buzz in her hand. No music, no narration. No readable phone screen.
```

### S5.2 · 他在门外　｜0:49–0:52

全屏就是她手机里的视频。Theo 站在她家门口自拍，拎着一袋菜，袋口露出红绳扎的迷迭香：“惊喜。今天酱我来做。”

剪辑：成片用前 3 秒，切在他笑着等回应的时候。剪辑时把露台的环境声压低垫在下面。

```
S5.2 · Outside Emma's Door, Theo's Selfie Video · 0:49–0:52

Length: 4 s (final cut uses the first 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.2 分镜图] (first frame)
References: Theo [插入新版 Theo 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Theo must match his character reference exactly: early 30s, short sandy-blond hair swept up off his forehead, grey-green eyes, broad jaw, same face. Here he wears a light grey jacket.

Setting held throughout: the shared hallway outside Emma's apartment on the same Sunday morning. The whole frame is Theo's own front-camera selfie video, slightly tilted. His face fills the upper left, grinning into the lens; behind him on the right is a closed dark grey-green door with a brass peephole and a cream door frame, and on the left a pale wall with a small brass wall lamp. Soft morning light. In the lower right he hugs a kraft paper bag of groceries against his chest: lettuce, a carrot, and a bunch of needle-leaf rosemary tied with a red string sticking out on the left side of the bag, just under his chin. Only Theo is in the frame.

Transition in: the clip opens with him already grinning straight into the lens, about to speak, with a slight selfie-arm wobble from the first frame.

[0:00–0:02] Handheld selfie framing at arm's length. He says, pleased with himself, a little out of breath: "Surprise. I'm making the sauce." On "sauce" he hoists the bag a little so the red-tied rosemary bobs up beside his jaw.
[0:02–0:03] Transition out: he holds the grin with his eyebrows up, waiting for her answer, the bag still raised. The door behind him stays shut.
[0:03–0:04] Hold on his waiting face.

Sound: his voice through a phone microphone, slightly compressed, with a little hallway echo (Theo: warm, easy baritone), paper bag rustle. No music, no narration. No phone, no viewer's hand, no video-player interface, no play button, no frame around the image.
```

### S5.3A · 她有一瞬想走　｜0:52–0:54

她的近景，正低头看手机里他的视频，笑是软的。笑意晃了一下，身体往前探像要起身。没起来。朋友的笑声让她抬头，她举起手机对准她们。

剪辑：成片用前 2 秒，切在手机还在往上举的时候。她看视频时的心动要是真的。这张图结尾还要再用一次。

```
S5.3A · Café Terrace, Emma's Face · 0:52–0:54

Length: 4 s (final cut uses the first 2 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.3A 分镜图] (first frame)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a light blue-grey knit sweater.

Setting held throughout: the same sunlit café terrace. Close on Emma from the chest up, turned three-quarters to the left, sitting in a rattan chair, the sunny New York street soft behind her on the left and the café window on the right. She holds her dark phone low in one hand at the bottom left of the frame, its back to the camera, and looks down at its screen with a soft, private smile.

Transition in: the clip opens on her face with her eyes already on the phone and the soft smile already there.

[0:00–0:01] Static. Watching the screen, her smile deepens for a moment, then wavers. She still likes him, and it shows. Her weight tips forward as if she is about to get up.
[0:01–0:01.5] She doesn't get up. A burst of laughter off screen pulls her eyes up from the phone toward her friends. One small breath in.
[0:01.5–0:02] Transition out: she raises the phone up through the frame, turning it to aim at her friends off screen. The phone is still rising at 0:02.
[0:02–0:04] Hold the move: the phone comes up to eye level, her eyes on her friends, a small smile coming back.

Sound: terrace chatter, laughter off screen, one small breath in. No dialogue, no music, no narration. The phone screen is never visible.
```

### S5.3B · 她回的是一张照片　｜0:54–0:56

这张图是她手机镜头里看到的画面：Maya 捧着蛋糕站在中间，两个朋友冲镜头挥手。快门一响，她们笑开，画面随着手机放下往下掉到桌面。

剪辑：成片用前 2 秒，切在画面往下掉的时候。Emma 不在画里，这一条就是她发给他的那张照片。快门声要听得见。

```
S5.3B · Café Terrace, the Photo · 0:54–0:56

Length: 4 s (final cut uses the first 2 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.3B 分镜图] (first frame)
References: Maya [插入 Maya 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Maya must match her character reference exactly: about 31, round face, short dark brown curls to the jawline, small gold hoop earrings, same face. Here Maya wears a cream short-sleeved dress. Emma is not in the frame: this is the view from her phone as she takes the picture.

Setting held throughout: the same sunlit café terrace, seen from Emma's place at the table through her phone: a clean full-frame view with no phone, no hands and no interface. Three women face the lens across the round table. Maya stands in the middle behind the table, holding the strawberry cake on a plate in both hands at chest height, its single candle blown out, smiling straight into the lens. On the left sits the friend with the ponytail and the mustard-yellow sweater, on the right the friend with long dark hair and the sage-green T-shirt, each waving one hand and grinning at the lens. In the foreground, the round table with plates, cutlery and a glass of water; behind them, the café window and the awning.

Transition in: the clip opens with all three already posed and mid-wave, looking straight into the lens, with the slight sway of a hand-held phone from the first frame.

[0:00–0:01] The two friends wave and lean in closer to Maya; Maya lifts the cake a little higher. All three hold their smiles into the lens. One soft shutter click.
[0:01–0:01.5] The pose breaks: they burst out laughing and Maya lowers the cake toward the table.
[0:01.5–0:02] Transition out: the view dips downward as the phone is lowered, sliding off their faces toward the tabletop.
[0:02–0:04] Hold on the tabletop, plates and glass slightly out of focus, laughter above the frame.

Sound: terrace chatter, laughter, one shutter click. No dialogue, no music, no narration. No camera interface, no frame, no text.
```

### S5.3C · 手机扣下，她没有翻开　｜0:56–0:59

回到 S5.3A 的同一个近景。她点了发送，把手机翻过去放下，手机出画。桌上传来一声震动，她的眼睛往下落了一瞬，手没有动。画外 Maya：“吃蛋糕吗？”她抬头笑了：“当然。”

剪辑：首帧再挂一次 S5.3A 分镜图，不用出新图。成片用前 2.5 到 3 秒，停在她看向朋友的笑上，接片尾卡。最后那条消息观众听不到，手机不再入画。

```
S5.3C · Café Terrace, the Phone Stays Down · 0:56–0:59

Length: 5 s (final cut uses the first 2.5 to 3 s) · Format: vertical 9:16
Storyboard frame: [插入 S5.3A 分镜图] (first frame, the same image as S5.3A)
References: Emma [插入 Emma 角色图]

Prompt
Vertical 9:16 cinematic 2D animated short, hand-painted gouache and soft watercolor wash on cold-press paper grain, flat-lit matte brushwork, crisp clean edges, no glossy 3D shading. The storyboard frame is the first frame: keep its exact composition, painting style, palette and outfits. One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text, no subtitles, no captions. Emma must match her character reference exactly: early 30s, dark shoulder-length wavy hair, same face. Here she wears a light blue-grey knit sweater. Maya is heard but never seen.

Setting held throughout: the same sunlit café terrace. Close on Emma from the chest up, turned three-quarters to the left, sitting in a rattan chair, the sunny New York street soft behind her on the left and the café window on the right. She holds her dark phone low in one hand at the bottom left of the frame, its back to the camera, and looks down at its screen with a soft, private smile.

Transition in: the clip opens with her eyes on the phone in her hand and her thumb already moving: she is sending the photo she has just taken.

[0:00–0:01] Static. Her thumb taps once: a quiet send swoosh. She turns the phone face-down and lowers it out of the bottom of the frame; it clicks softly onto the table.
[0:01–0:02] Off screen, the phone buzzes once on the table and a glass rattles faintly. Her eyes drop toward it for an instant. Her hands stay where they are. Off screen, Maya, gently: "Cake?"
[0:02–0:03] Transition out: Emma looks up toward Maya off screen and a small, real smile opens on her face: "Obviously." She leans a little toward the table and her friends.
[0:03–0:05] Hold on her face, smiling toward her friends, sunlight steady, laughter around her. The phone never comes back into the frame.

Sound: one send swoosh, the phone set down on the table, one phone buzz on wood and a faint glass rattle, Maya's off-screen line (bright voice, gentle here), Emma's line (warm, mid-low), terrace chatter and laughter carrying on. No music, no narration. The phone screen is never visible.
```

---

## 两个取舍

- **酒吧补两张单人图。** 一度打算整场用 S4.1 一张图不切镜头，Jackie 觉得 18 秒的双人镜头在短剧里撑不住注意力（2026-12-15），所以回到双人、Maya 单人、Emma 单人、再双人的切法。两张单人图都从 S4.1 图生图得到，机位、光、衣服不变，是最便宜的一种图。反转落在两刀上：Maya 单人说出那句话，切到 Emma 僵住。语音和碰杯仍在双人镜头里，接第 1 段的最后一帧。
- **结尾不出 S5.3C 的图。** 文字分镜里的 S5.3C 是整张桌子的全景：手机扣在杯子旁，Emma 叉着一口蛋糕。现在结尾回到 S5.3A 那张近景，手机被她翻过去放下、出画，震动只留在声音里，片子停在她抬头看向朋友的脸上。少了“扣着的手机留在画面里”这个画面，换来的是收在女主的脸上，而且画里没有别人，不会有座位和蛋糕对不上的问题。吃蛋糕的动作去掉了，“Cake?” “Obviously.” 两句台词保留。

## 实际分镜图和剧本对不上的地方，我是这样处理的

- **S1.1 沙发。** 图是搂肩对视，他摩挲的是她的肩膀。剧本的 s1.1 已同步成这个动作（2026-12-15）。和 S1.2 的呼应是“他的手在她肩上一握，切到她的指尖推饭盒”。
- **S1.2 冰箱。** 图里她是伸着食指碰饭盒的一角，背景台面上立着手机。Jackie 看了成片觉得画外音莫名其妙（2026-12-15），所以现在她把台面上的手机拿起来举到镜头前，拇指按住录音再说话，说完一松发送。这是 S2.2 里同一个动作的预演，观众在这里学会它。整条动作用 4 秒，比剧本多 1 秒。
- **S2.1 浴室。** 图里手机一开始就亮着，开头是“手机刚亮，她的手停住”。
- **S2.2 公交车。** 图里车窗上的倒影很大很清楚，还有一团橙色路灯光，出点的光晕就用它。
- **S3.1 市集。** 图里有三把香草：罗勒在她自己手里，他一手一把，中间那把带叶子，右边才是红绳迷迭香。视频里他第一秒就把中间那把放下出画，只举着红绳那把问她，她再用指尖点它。
- **S3.2 厨房。** 图里木勺在 Emma 自己嘴边。视频里她头也不回地把勺子往后递给他尝。光按图写成左窗的午后阳光。
- **S4.5 冰箱。** 图是全身远景，厨房是亮的，垃圾桶在打开的冰箱门后面。动作顺序是：拿出饭盒，关门，走两步丢进垃圾桶，切点落在那一声闷响上。这张图不重出，prompt 里写了她脸上那点笑意在第一秒收掉。
- **S5.1 露台。** 图里 Emma 已经举着手机。视频写成她在拍 Maya 吹蜡烛，手机在她手里震，结尾慢推向她和手机，下一刀切到 Theo 的视频才看得懂。
- **S5.3A 近景。** 图里她一开始就是低头看手机、带着软软的笑，背景是街道，朋友不在画里。朋友只以画外的笑声出现。
- **S5.3B 照片。** 图里没有 Emma，是从她手机看出去的画面。这一条就是她发给他的那张照片。
- **人物。** Theo 在图里是往上梳的沙金色短发。两位朋友是“马尾、芥末黄毛衣”和“深色长发、灰绿色 T 恤”。

## 和剧本的关系

台词一句没改。`script-v6.md` 已同步成这里的拍法（2026-12-15）：酒吧是 s4.1 双人、s4.2a Maya 单人、s4.2b Emma 单人、s4.3 和 s4.4 回双人；结尾是 s5.3a、s5.3b、s5.3c。

## S1.2 备选：出一张有脸的图

暂不使用（Jackie，2026-12-15）：先用现在这版，不补图。留在这里备查。

如果拿起手机的手还是不够清楚，最稳的办法是补一张她的脸入画的图，从 S1.2 定稿图图生图，冰箱和饭盒不变。图片 prompt：

```
[挂图1：S1.2 冰箱定稿图] 整幅画采用这张参考图的画风、冰箱款式、冷蓝色晨光、开着的冷藏室门和上层那只蓝盖饭盒。

[挂图2：Emma 角色参考图] 严格沿用 Emma 的长相、发型和身材比例。

竖屏 9:16，单幅静态画面。

同一台奶白色复古冰箱，同一个周一清晨。镜头从挂图1的手部特写退开，取 Emma 胸部以上的中近景，她站在打开的冷藏室门前，身体朝向冰箱，侧脸四分之三朝向镜头。

Emma 穿浅蓝色通勤衬衫，深棕色中长微卷发披在肩上。她右手把一部深色手机竖着举在嘴边，拇指按在屏幕上，屏幕朝向她自己，镜头只看到手机背面。她正对着手机说话，嘴唇微张，表情轻快，眼睛看着冷藏室上层那只透明的蓝盖饭盒，饭盒里是红酱意面，单独放在搁板右侧。她的左手搭在打开的冰箱门边缘。

背景是挂图1里的厨房：浅木台面、白色小方砖，冷蓝色晨光从画外右侧照进来，冰箱内灯是暖白色。台面上不再有第二部手机。

无文字、字幕、边框、拼格或可读界面。
```

有了这张图，S1.2 的视频 prompt 改成：首帧挂这张图，0 到 0.5 秒她拇指按下、短促的录音提示音；0.5 到 3 秒她对着手机说完整句话，眼睛在饭盒上，说到“box”时左手轻拍一下盖子；3 到 4 秒拇指一松发送，右手放下手机，左手把冰箱门推上，门板扫满画面，闷响。4 到 5 秒 hold。Sound 一行和现在的 S1.2 相同。

## 时长

每条按成片用的秒数累加，片尾卡之前共 59 秒，加 1 秒片尾卡为 60 秒，在 60 秒以内。比剧本多出来的两处：S1.2 多 1 秒给拿起手机的动作，S2.2 多 1 秒是两句语音按正常语速放不进 6 秒。
