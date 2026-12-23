# Idea 01 · My Coworker

个人视频，真人出镜加 AI 画面。2026-12-23 和 Jackie 讨论定下。这是 Jackie 个人 IP 的内容，不属于 Bondary 的三个动画系列，不套用它们的规则。

**状态**：脚本和结尾已定。静帧还没出。视频 prompt 等静帧选定后再写。

## 1. 想法

**Jackie 的原话**：我觉得我自己非常的孤独，我自己一个人困在办公室里面，然后 I'm talking to AI as if AI is my colleague and friend. If sitting in the office talking to AI is all we do now, this is not exactly the future that I'm hoping for.

**一句话**：两个孤独的人终于隔着窗户看见对方，差一点就要挥手，然后同时转回去，把这件事讲给 AI 听。

**风格**：冷静、认真的人，荒诞的画面。画面自己把道理讲完，台词不解释。

**时长和画幅**：约 36 秒，竖版 9:16。

## 2. 脚本

| 时间 | 怎么做 | 画面 | 台词 |
|---|---|---|---|
| 0–4s | 真人拍摄 | 真实的 Jackie 坐在办公室，对着镜头 | 我整天都在跟我同事说话。<br>I talk to my coworker all day. |
| 4–10s | 静帧 A | 她和桌子对面的"人"聊得很开心，先不拍对面是谁 | 我们一起想点子，我们吵架，我还会说请和谢谢。<br>We brainstorm. We argue. I say please and thank you. |
| 10–15s | 静帧 B | 镜头转过去：椅子上端端正正放着一台笔记本电脑，面前也摆了一杯咖啡 | 它的咖啡从来没动过。<br>It has never touched its coffee. |
| 15–19s | 静帧 C | 天黑了，整层楼的灯一排排灭掉，只剩她们这一桌 | 有些日子，我只跟它说过话。<br>Some days, it's the only one I talk to. |
| 19–25s | 静帧 D | 窗外看整栋楼，每扇窗里都有一个人在对着一把椅子说话 | （安静） |
| 25–31s | 静帧 E | 她和对面窗里的人忽然看见彼此。愣住，手抬到一半，停住，同时转回去，把这件事讲给电脑听 | （安静） |
| 31–36s | 真人拍摄 | 真实的 Jackie，看着镜头，停一秒再说 | 这不太是我期待的那个未来。<br>This is not exactly the future I was hoping for. |

"Some days, it's the only one I talk to" 是代写的，不符合实际就换成 Jackie 自己的话。结尾那句怎么顺口怎么说。

**Caption 提问**

```
who did you talk to the most today? be honest.
```

## 3. 静帧 prompt

- 在 Higgsfield 用 Soul Cinema 出图。A、B、C、E 选 Jackie 的 Soul ID，D 不用。
- 先只出 A 和 E：A 看像不像本人，E 是全片关键，也最难。
- 上衣暂定酒红色细针织 V 领（浅灰圆领毛衣已被否掉）。换衣服时，把四张里的 `fitted deep burgundy fine-knit V-neck top with the sleeves pushed up to her elbows` 一起替换：
  - 奶油色真丝衬衫：`cream silk button-up shirt, collar open, sleeves loosely rolled`
  - 黑色修身高领：`fitted black fine-knit turtleneck`（夜景里容易和背景糊在一起）

### A · 4–10s · 聊得很开心，先不露对面是谁

她在笑、在听，不开口说话，因为旁白是后配的。

```
Photorealistic live-action film still, vertical 9:16, 35mm film look, natural skin texture, muted grey and off-white palette, soft grain. Late afternoon window light in a small, plain office. Medium close-up, eye level. The woman sits at a wooden table in a fitted deep burgundy fine-knit V-neck top with the sleeves pushed up to her elbows, leaning forward on her elbows, a pen in one hand, mid-laugh, eyes bright, looking at someone across the table just past the right edge of the frame. A white coffee mug in front of her. The person she is looking at is not visible. Plain white wall behind her, softly out of focus. No text.
```

### B · 10–15s · 原来对面坐着一台电脑

检查：电脑要像"坐着"的人，不能像随手放在椅子上。

```
Photorealistic live-action film still, vertical 9:16, 35mm film look, muted grey and off-white palette, soft grain. Late afternoon window light in a small, plain office. Over-the-shoulder shot: in the near left foreground, out of focus, the back of the woman's head and shoulder in a fitted deep burgundy fine-knit V-neck top with the sleeves pushed up to her elbows. In sharp focus across the wooden table, an open silver laptop sits upright on the seat of a wooden office chair, raised on a neat stack of books to the height of a seated person, placed exactly where a colleague would be. Its screen faces the camera, a blank soft white glow. On the table in front of it, a full white mug of coffee, untouched. Symmetrical, serious, deadpan composition. No other people. No text, no logos.
```

### C · 15–19s · 整层楼只剩这一桌

先画灯全亮的样子，灯在视频里一排排灭掉。

```
Photorealistic live-action film still, vertical 9:16, 35mm film look, muted grey and dark green palette, soft grain. Night. High, wide angle looking down the length of a large open-plan office floor, long rows of empty desks, all ceiling lights on, black windows on the far side. Everyone has gone home. Far down the room, small in the frame, the woman in a fitted deep burgundy fine-knit V-neck top with the sleeves pushed up to her elbows sits at a wooden table facing a chair with an open laptop on its seat, the screen a soft white glow. A small warm desk lamp on their table. She is the only person on the floor. No text.
```

### D · 19–25s · 每扇窗里都有一个人

```
Photorealistic live-action film still, vertical 9:16, 35mm film look, dark blue night and warm window light, soft grain. Straight-on, flat, symmetrical view of an office building facade at night, filling the whole frame: a regular grid of large lit windows, four across and seven down. In every window, exactly one person sits in profile at a table, facing a chair with an open glowing laptop on its seat. Different people, different ages and clothes, each alone, each mid-conversation with the laptop. No window holds two people. Quiet and deadpan, like a dollhouse. No text, no signs.
```

### E · 25–31s · 差一点就挥手

画的是两个人看见彼此之前。检查：对面的人要够大，手机上看得见他想挥手。

```
Photorealistic live-action film still, vertical 9:16, 35mm film look, dark blue night and warm lamp light, soft grain. Inside a dark, small office at night, eye level. In the foreground on the left, the woman in a fitted deep burgundy fine-knit V-neck top with the sleeves pushed up to her elbows sits at a wooden table, waist up, her face in three-quarter profile, tired and calm, looking at an open laptop on the seat of a chair at the right edge of the frame, the soft white glow of its screen on her face. Behind them, one large clear window fills the upper centre of the frame. Through it, very close across a narrow alley and on the same floor, a second lit window: a man in his thirties in a dark blue shirt sits alone at his own table, clearly visible from the waist up, about a quarter of the frame height, facing his own chair with a glowing laptop on it. The two rooms mirror each other. Neither person has noticed the other. No reflections covering the man. No text.
```

**E 的视频动作顺序**（写视频 prompt 时用）：看见、愣住、手抬到一半、停住、一起转回去、开始讲给电脑听。每一拍约一秒。

## 4. 真人镜头和声音

- 只拍开头和结尾两条，一次拍完：同一个位置、同样的发型，手机竖着架稳，和眼睛一样高，拍到胸口以上，脸朝窗户的光。
- 开头说得平常，可以带一点笑，别让人提前看出来同事是 AI。结尾先看镜头停一秒，说完再停两秒。
- 每句多拍一条大特写（只到下巴和一点脖子）备用。
- 中间三句只录声音。五句在同一个安静的房间一次录完，每句三遍，语气平。不克隆声音，不用对口型。

**给真人镜头换衣服**：Higgsfield 的 Genjutsu Object Swap，用 A 里的上衣截图做参考。先拿结尾那条试，和原视频并排检查嘴型和脸；不行就用大特写那条。最后铺回原来录的声音。

```
Replace only her top with the fitted deep burgundy fine-knit V-neck from the reference image. Keep her face, expression, eyes, mouth movements, hair, hands, background, lighting and camera exactly as in the original video. Lip movement follows the source video exactly. Natural fabric folds that move with her breathing and shoulders.
```

## 5. 下一步

1. 选 20 张以上自己的照片，用 Soul Cinema 训练 Soul ID。
2. 出 A 和 E，挑图。
3. 出 B、C、D。
4. 照选定的静帧写五条视频 prompt。
5. 拍两条真人镜头，录旁白，剪辑。
