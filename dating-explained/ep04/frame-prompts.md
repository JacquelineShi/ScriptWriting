# Dating, Explained. EP4 · Mama's Boy · 首尾帧提示词 · Start and end frames

按 `dating-story-production` skill 1.4 的 Output 2 格式写，剧本是 `ep04-mamas-boy-v4.md`。

一镜到底，片子里没有切点，唯一的接点是最后一帧接词典卡：画面停稳一秒，然后淡入。

2026-12-22：Seedream 出的第一张 A 没有用。人脸接近参考图，但背景画细了（光束、渐变、地砖、云），构图也不对（窗在桌子后面，他身后没有空地，右下角多一把椅子）。下面是改过的 A：加回一段平涂的文字，构图写死。B 也加了同一段。

2026-12-22：改过的提示词在 Seedream 里守住了平涂。提示词里原来写了"底部一条钴蓝色地板"，模型把它画成了地板下面单独一块蓝，已从提示词里删掉；图里那块蓝直接补成了米色地板，没有重新生成，存为 `ep04/frame-A.png`，Jackie 指出沙拉和胡椒罐不见了（改平涂时从提示词里删掉的），用下面的 A2 加回来，顺便补上刀叉。

出图顺序：先出 A。A 满意了，再挂着 A 出 B。两张用同一个模型。

---

### A — 餐厅 · The date | start frame

餐厅侧面双人。她托腮看着他，一只手放在桌上；他坐着，迷人地笑，还没有伸手。公文包立在他椅子边。

挂图：Image 1 = `dating-explained/ep03/style-ref.webp`

```
[Image 1: style-ref] Controls: the art style, the colour palette, and both people's faces, hair and build. Keep exactly: her long black hair with blunt bangs, black turtleneck, red scarf, gold hoop earring and narrow half-closed eyes; his dark tousled hair, thick straight eyebrows, long angular face, half-closed eyes and closed-mouth smile. Do not take from image 1: the buildings, the window ledges, the plant, the bird, the letter, the red button, his sweater.

Vertical 9:16, one single still image.

Draw it as flat as image 1, like a cut-paper poster for adults. Every surface is one solid flat colour with at most one hard-edged shadow shape. The background is as simple as the wall and sky in image 1: large empty areas of flat colour. No light beams, no glow, no soft gradients, no shiny highlights, no floor tiles, no wall mouldings, no clouds. Not Disney, not Pixar, not a storybook. Both are adults in their early thirties with small, narrow, half-closed eyes and tiny dark irises: no big round eyes, no long eyelashes, no blush, no round cheeks.

A restaurant, seen straight from the side like a flat stage set. Three flat areas only: a plain cream wall, a plain cream floor that fills the picture down to its bottom edge, and on the right a tall floor-to-ceiling window that takes up the right quarter of the picture. The window is one large clean pane of glass running from the floor to the top of the picture, at the same slight angle as the windows in image 1. Through it: flat sky blue and a few pale blue building silhouettes, low down.

The table and the two people stand in the left three quarters of the picture. From left to right: the woman, a small round table, the man, a stretch of empty floor, the window.

The woman sits on the left, facing right. Her chin rests on one hand, elbow on the table. Her other hand lies on the tablecloth near the middle of the table. She looks at him with a small, knowing smile. Her scarf hangs down, still.

The man sits facing left, towards her, his back to the window. Dark navy suit, white shirt, dark red tie. Both hands rest on the edge of the table on his own side. He looks at her with the smile from image 1.

On the table, simple shapes only: one white plate with a steak in front of him, one empty white plate in front of her, two glasses of red wine. A brown leather briefcase, closed, stands on the floor beside his chair.

Only these two people, only two chairs, nothing in the foreground. No lamp, no bird, no phone. No text, captions, borders or signs.
```

出来先看四处：

1. 落地窗要看得见玻璃面。后面的人形洞就开在这块玻璃上，窗如果画成一条侧边线，洞就看不见了。
2. 公文包完整露出来，而且是关着的。
3. 她有一只手空着放在桌上，他的手还在自己那边。
4. 他椅子和窗户之间有一段空地，后面他要连人带椅滑过去。

---

### A2 — 把桌上的东西加回来 · Table props back | start frame

2026-12-22：Jackie 觉得左边三分之二全是米黄色，太单调。在原图上试了两种配色：`A-blue-wall-clean.png`（钴蓝墙，橘色地，黄灯）和 `A-two-tone-clean.png`（上米下橘的墙，浅蓝地，蓝灯），等她选。两张用同一段提示词。第一版小样头发和桌布边缘有旧底色，Jackie 指出后重新精修；左上角的树叶按她的意思去掉了。

挂图：只挂 Image 1 = 选中的那一张。

```
[Image 1: frame A] This is an edit of image 1, not a new picture. Controls: everything. Keep exactly: the camera and framing, the flat art style and paper grain, every colour, the wall, the floor, the hanging lamp, the window, the sky and the buildings, both people with their position, size, faces, hair, clothes, hands and expressions, both chairs, the table and its cloth, the two wine glasses, the steak and its plate, the briefcase, the shadows.

Vertical 9:16, one single still image.

Add only these three things on the table. Draw them as flat and simple as the steak and the wine glasses: solid colours, no shine, no fine detail.
1. On the woman's empty white plate: a small green salad, a few simple leaf shapes in two greens and two small red tomato pieces. The plate stays where it is.
2. At the front of the table, in the gap between the two plates: one small grey pepper pot with a round knob on top, shorter than the wine glasses.
3. One simple grey fork and one simple grey knife lying side by side on the tablecloth in front of each plate, on the side nearest to us: two forks and two knives in all.

Nothing else is added or moved. No plants. No text.
```

---

### A3 — 回到第一张，只改地板和椅子 · First take, two edits | start frame

2026-12-22：Jackie 觉得平涂那几张还不如 Seedream 的第一张，除了地砖的颜色，其他都可以。改回第一张（`A-first-take.webp`），只改地板，再去掉右下角挡路的椅子。窗在他身后偏右，正对镜头，人形洞反而看得更清楚：他往右后方飞出窗外，镜头从洞里追出去，视频提示词按这个方向写。A2 和两张配色小样先放着。这张定稿后，B 要照它的画法重写，去掉"平涂"那一段。

出图结果：地板和椅子都改对了，人物没有变，存为 `frame-A-final.webp`，建议定稿。

挂图：只挂 Image 1 = `dating-explained/ep04/A-first-take.webp`

```
[Image 1: first take] This is an edit of image 1, not a new picture. Controls: everything. Keep exactly: the camera and framing, the art style, the colours, the light and the shadows, the wall, the hanging lamp, the window, the sky, the clouds and the city, both people with their position, size, faces, hair, clothes, hands and expressions, the two chairs they sit on, the table and its cloth, everything on the table, the briefcase.

Vertical 9:16, one single still image.

Change only these two things:
1. The floor: replace the tiles with one plain, smooth floor in a single warm light brown. No tiles, no bricks, no lines, no pattern. Keep the same shadows on it.
2. Remove the empty brown chair in the bottom right corner. Where it was, there is only the same plain floor.

Nothing else is added, moved or redrawn. No text.
```

---

### B — 妈妈怀里 · Mommy's little boy | end frame

客厅。他像个大号婴儿横躺在妈妈怀里，双手刚捋平小熊围兜，露出和约会时一样的笑。望远镜在左，收线器在右，粉色脐带连着他的肚子。

挂图：Image 1 = `dating-explained/ep04/frame-A-final.webp`（定稿的 A）；Image 2 = `dating-explained/ep03/style-ref.webp`。按定稿 A 的画法重写，去掉了平涂那一段；妈妈家的墙改成浅灰绿，和米色的餐厅分开。

```
[Image 1: approved frame A] Controls: the art style, the brushy paper texture, the warm daylight with clear-edged patches of sun, the level of detail, and the man's outfit. Keep exactly: his navy suit, white shirt, dark red tie, his tousled dark brown hair, his build. Do not take from image 1: the restaurant, the table, the food, the woman.
[Image 2: style-ref] Controls: the man's face seen from the front and his expression only: long angular face, thick eyebrows, half-closed eyes, one eyebrow slightly raised, charming closed-mouth smile. Do not take anything else from image 2.

Vertical 9:16, one single still image.

A new place on the same sunny day: a cosy living room high above the city, seen from the front at eye level. The wall is plain soft sage green with one patch of sunlight on it. The floor is plain warm light brown. A wide mustard-yellow sofa fills the lower half of the picture.

The mother sits in the middle of the sofa: a kind woman in her sixties, silver-grey hair in a neat bun, a pale blue cardigan, a pearl necklace. She looks down at her son with a tender, completely contented smile.

The man, a full-grown adult and bigger than his mother, lies on his back across her lap like an oversized baby. His head is on the left, resting in the crook of her arm; his long legs hang over the right arm of the sofa, in black dress shoes. His face is turned to us. A tiny white baby bib with a simple brown bear face is tied around his neck, on top of his shirt and tie, much too small for his broad chest. Both his hands lie flat on the two sides of the bib, as if he were smoothing the lapels of his jacket. He looks straight at us with the smile from image 2, proud and at ease, a few golden breadcrumbs at the corner of his mouth. The mother's free hand rests on his hair.

His jacket is open. From the middle of his belly, over his navel, comes one long, clean, pink coiled cord, like an old telephone cord. It runs in one unbroken line up and to the right, into a giant cord reel that stands behind the right end of the sofa and is taller than the sofa: a simple round drum with the same pink cord wound around it.

On the left, behind the sofa, a wide open window with blue sky and the same hazy blue New York skyline as in image 1. A huge brass telescope on a tripod stands at this window and points out of it, to the left.

In the lower left corner, in front of the sofa, a small round side table with a plate of golden dinosaur-shaped chicken nuggets and one round red push button.

Only these two people. Exactly one cord. No bird, no other woman. No text, captions, borders or readable signs.
```

出来先看四处：

1. 脐带只有一根，一头在他肚子上，一头进收线器，中间没有断。
2. 西装、领带、发型和 A 帧一样。
3. 围兜小，人大。他是成年男人的身材，没有被画成小孩。
4. 望远镜朝左指向窗外，正好是镜头飞进来的方向。

---

### B2 — 妈妈的腿 · Her legs | end frame

2026-12-22：B 第一张（`B-first-take.webp`）只改一处：Jackie 指出妈妈没有腿。其他细节她看过，都可以，不改（包括收线器左边的细线、他肩后的手、肚脐）。视频提示词里写明脐带只有一根。

挂图：只挂 Image 1 = `dating-explained/ep04/B-first-take.webp`

```
[Image 1: frame B] This is an edit of image 1, not a new picture. Controls: everything. Keep exactly: the camera and framing, the art style, the colours, the light, the room, the window and the city, the telescope, the sofa, the cord reel and the pink cord, the side table with the nuggets and the red button, the mother's face, hair, cardigan and pearls, her hand on his hair, the man's face, expression, hair, suit, pose and both his hands, his belly, the bear bib.

Vertical 9:16, one single still image.

Change only one thing: give the mother a lap and legs. She sits on the front of the sofa seat with her knees towards us, and the man lies across her thighs. Below his body, directly under her upper body, we see her knees in a long plain grey-blue skirt, then her two lower legs coming down in front of the sofa, with both feet flat on the floor in soft beige slippers. Her legs are in front of the sofa seat and partly cover it.

Nothing else is added, moved or redrawn. No text.
```

出来先看：她的两条腿和上半身对得上，一共两只脚；他的脸没有变。

---

### B3 — 妈妈的左手 · Her left hand | end frame

2026-12-22：B 第二张（`B-second-take.webp`）腿、脐带、多余的手都改好了，男主的脸没变。Jackie 指出妈妈的左手不见了：左臂垂到他身后就断了。让她左手举着咬了一口的恐龙鸡块，正好是结尾刚喂完的动作。肚脐顺手改干净。

挂图：只挂 Image 1 = `dating-explained/ep04/B-second-take.webp`

```
[Image 1: frame B] This is an edit of image 1, not a new picture. Controls: everything. Keep exactly: the camera and framing, the art style, the colours, the light, the whole room and everything in it, the mother's face, hair, clothes, legs and slippers, her right hand on his hair, the man's face, hair, suit, pose and both his hands on the bib, the pink cord.

Vertical 9:16, one single still image.

Change only these two things:
1. The mother's left arm, the one on the right side of the picture, near the cord. Now it is bent at the elbow, in the same blue cardigan sleeve, and her left hand is raised in front of her chest, just below the pearl necklace and above the man's body. Between her thumb and finger she holds one small golden dinosaur-shaped chicken nugget with a bite taken out of it. The arm stays behind the pink cord and does not touch it.
2. The man's belly button: a small, plain, skin-coloured navel with the pink cord coming out of it. No red.

The mother has exactly two hands: one on his hair, one holding the nugget. The man has exactly two hands, both on the bib. Nothing else is added, moved or redrawn. No text.
```

---

2026-12-22：B 第三张存为 `frame-B-final.webp`，妈妈的左手举着咬过的鸡块，两张图都定稿。视频提示词在 `video-prompt.md`。
