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
