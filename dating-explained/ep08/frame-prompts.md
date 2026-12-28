# Dating, Explained. EP08 · I Can Fix Him · 首尾帧提示词 · Start and end frames

剧本是 `../ep08-i-can-fix-him-v2.md`。一镜到底，只要两张图，同一个构图。先出 A（首帧），A 定稿后挂着 A 改出 B（尾帧）。两张用同一个模型。

---

### A — 送你一颗心 · Take my heart | start frame

挂图：Image 1 = `dating-explained/ep04/frame-A-final.webp`；Image 2 = `dating-explained/characters/her-sheet.webp`；Image 3 = `dating-explained/characters/him-sheet.webp`

```
[Image 1: approved EP04 frame] Controls: the art style: brushy paper texture, flat colour shapes, warm daylight with clear-edged patches of sun, level of detail. Also take from it how the sky and the distant towers are drawn in its window: pale, flat silhouettes with almost no windows, nothing blurred. Do not take from image 1: the room, the food, the lamp, the briefcase, the poses, the clothes.
[Image 2: her character sheet] Controls: the woman's face, long black hair with blunt bangs, gold hoop earrings and body shape only. Do not take her clothes: no black turtleneck, no red scarf, no trousers.
[Image 3: his character sheet] Controls: the man's face, tousled dark brown hair, thick eyebrows and body shape only. His outfit is written below: no tie.

Vertical 9:16, one single still image.

A side-on, full-length view of a couple at a small rectangular restaurant table on a sunny outdoor terrace in New York. She sits on the left, facing right. He stands on the right, facing left, leaning towards her over the table. The table is in the centre. Both are visible from head to shoes, with some open space above his head.

Between them, above the table, is the brightest thing in the picture: a glossy red metal heart, as big as his two hands. He holds it out to her in both hands. A short steel spring runs from the back of the heart into his open jacket, at the left side of his chest. One small steel screw sticks out loosely from the heart's lower tip.

Him: navy suit, jacket open, white shirt with an open collar, no tie, black leather shoes. He looks into her eyes with a warm, sincere closed-mouth smile.

Her: a plain ivory evening dress with thin straps, matte, ankle-length, no lace, no train, no veil; white high heels. She looks at the heart, happily surprised, her lips just parted. Her two hands have just lifted off the table, palms turning up to receive it. Her face is adult: long oval face, defined cheekbones, narrow eyes, straight thin brows.

On the table: a white tablecloth, one full champagne glass standing directly below the heart, and a tiny silver evening bag, closed, near her. Nothing else.

Background, on the far left behind her, half her size: a second small table where a woman sits alone. She holds up a very large, blank cream menu that completely hides her face. Only the top of her short blonde hair, her hands and her pale blue dress show.

Setting, simple and flat: a plain cream wall on the left, a pale cream awning across the top, a low cream parapet on the right, and beyond it a few hazy pale blue towers under a clear blue sky. Pale stone floor with patches of sun.

Only these three people. The heart is the only large red shape. No text, captions, borders or signs.
```

第一张 · 2026-12-28：`frame-A-take1.webp`。构图、两个人、画风、裙子、隔壁桌都对。只有弹簧那头钉在了西装外面，没有通进衣服里。没有重出，用 `fix-spring.py` 在图上补回西装，存为 `frame-A-fixed.png`，1125×2000。Jackie 2026-12-28 定稿，视频的首帧用这一张。她手上的原图约 4.5 MB，更大，但弹簧还在西装外面；出 B 时挂原图也可以，因为 B 里他和弹簧都不在。

写视频提示词时要对上的几处：

- 桌子是小圆桌（提示词写的是方桌），剧本已经照图改了。他倒下时上半身躺在桌面上，两条腿垂在桌子右边。
- 她的手指在螺丝和香槟杯中间。螺丝要写成从她指缝间漏下去，掉进杯子。
- 小包开口处有两颗圆珠搭扣。

---

### B — 又一颗螺丝 · Another loose screw | end frame

挂图：Image 1 = 定稿的 A（Jackie 手上的原图）；Image 2 = `dating-explained/ep04/frame-A-final.webp`（只管画风）

```
[Image 1: approved start frame] This is an edit of image 1, not a new picture. Keep exactly: the camera and framing, the art style, the colours, the light, the cream wall, the awning, the parapet, the towers and the sky, the stone floor, both tables and their positions, the white tablecloth, the woman's face, bangs, gold hoop earrings, ivory dress, white shoes, chair, position and size.
[Image 2: approved EP04 frame] Controls: the art style only: the same visible paper grain, flat matte colour shapes and crisp edges. No soft blur, no glossy shading. Do not take anything else from image 2: no people, clothes, furniture or room.

Vertical 9:16, one single still image.

Change only these things in image 1:

1. The man in the navy suit, the red heart and the spring are gone. In exactly the same place, at the same height, stands a handsome waiter, facing left: dark brown skin, short black curls, white shirt, black waistcoat, black trousers, black shoes. He stands upright. One hand holds a champagne bottle just above the glass, no longer pouring. His other hand is behind his back. He looks down at the bottle with a friendly, unsuspecting smile.

2. The woman still sits in the same chair, but her hands have moved. One hand holds a huge polished steel wrench upright, like a mirror. Its lower end rests on the table next to the silver bag, and its head is level with her eyes. It stands between her and the waiter and does not cover any part of her face. With her other hand she tucks her hair behind her ear. She has exactly two arms and two hands. Her chin is slightly lowered. She looks up past the wrench at the waiter's face with a small, shy, closed-mouth smile, her eyes bright.

3. She has been working: one dark smear of grease on the cheek we can see, a few grease marks on the front of her dress and on her fingers. Her hair is smooth. A dark grey welding mask is pushed up on top of her head like a tilted hat, above her bangs.

4. The champagne glass is in the same place, full, with one small steel screw lying at the bottom, clearly visible. The silver bag is in the same place, open. On the empty right side of the table lie a small power drill, a small blowtorch and one folded green banknote.

5. At the second table the woman in blue is gone. Her chair is empty and the closed cream menu lies on the table.

Only these two people: the woman and the waiter. Nothing else is changed. No text.
```

第一张 · 2026-12-28：`frame-B-take1.webp`。构图、她、道具都对。Jackie 把服务生换成英俊的亚洲男人，其他不动，用 B2 在这张上改。

写视频提示词时要对上的两处：扳手是她举着的，没有撑在桌上；服务生最后看着她微笑，前面倒酒时低着头。

---

### B2 — 换服务生 · The waiter only | end frame

挂图：只挂 B 第一张的原图

```
[Image 1: approved end frame] This is an edit of image 1, not a new picture. Keep everything exactly as it is: the camera and framing, the art style, the visible paper grain, the flat matte colours, the light, the background, both tables, the champagne glass with the screw, the wrench, the drill, the blowtorch, the banknote, the silver bag, and the woman: her face, expression, eyes, hair, welding mask, hands, dress and grease marks.

Vertical 9:16, one single still image.

Change only who the waiter is. He is now a handsome East Asian man in his early thirties:
- Light warm skin on his face, neck, ear and both hands, including the hand holding the bottle and the hand behind his back.
- Neat, short, straight black hair, side-parted and swept back, clearly different from messy or curly hair.
- A grown-up, elegant face in profile: a straight nose, a defined jaw, straight dark brows, warm dark eyes, clean-shaven.

Everything else about him stays the same: his height, position, pose, the angle of his head, his gaze towards the woman, his warm open smile, his white shirt, black bow tie, black waistcoat, black trousers and black shoes, the bottle and the way he holds it.

Nothing else is changed. No text.
```

结果 · 2026-12-28：只有服务生变了，其他和上一张对得上。Jackie 定稿。`frame-B-final.webp` 是聊天里收到的压缩版（1125×2000），原图在 Jackie 手上，做视频时尾帧挂原图。
