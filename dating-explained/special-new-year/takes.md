# 新年特别篇 Left in 2026 · 成片记录

- **第一条（12 秒，480p Draft）：画面定稿**（Jackie，2026-12-26）。她去放大原片，放大后再接字卡。
- **原片的声音不用。** 提示词写了"没有音乐，只有音效"，仍然有一层从头到尾的低频轰鸣，和脚步、衣服的声音在同一段频率。降噪试了两版，音效都变得很怪，作废。
- 用 Sonilo 单独重做的音效也没用：背景音小了，但几处动作对不上。
- **音乐：定稿**（Jackie，2026-12-26）。一条原创旋律，真钢琴加一把大提琴的录音，从头到尾都轻。成品是 `post/music-approved.m4a`，写法在 `post/score.py`。
- 前面几版配乐没用的原因：第一版弦乐太澎湃；第二版只有零散的音，没有旋律；电脑音色的弦乐很假，而且断断续续。

发布时文案末尾要加的署名：

```
Piano: Salamander Grand Piano (Alexander Holm). Cello: tonejs-instruments. CC BY 3.0, edited.
```

标题 · 2026-12-26：Jackie 把标题从 Left in 2026 改成 **goodbye**（告别是关系里永恒的主题，不绑在某一年上）。小字 "not everyone makes the trip."，标签行 "DATING, EXPLAINED. · HAPPY NEW YEAR"。成片叫 `What Goodbye Looks Like.mp4`。她不要长标题：封面标题保持前几集的字号，排一行。

封面：`post/cover.png`，画面是她走进 2027、围巾扬起（放大版第 211 帧），带词典行（Jackie："肯定要有词典卡，跟原来一样"）。文字整体上移 80 像素，因为 Instagram 主页格子只显示第 240 到 1680 行，前几集的紫色小字被切掉一半；现在最后一行停在 1612，和 Dating, Unfortunately. 的封面一样（Jackie，2026-12-26）。规则写在 post-production skill 里。`post/cover_options/` 里是改标题之前的草稿。

字卡：`post/endcard.png`，系列的词典卡（goodbye / good · bye noun / Not everyone makes the trip.），用 `post/endcard.py` 做。

成片（等 Jackie 带声音看一遍）：Topaz 放大版和原片逐帧对齐，去掉原声，配上定稿音乐。围巾走出画面后他站 1 秒，再用 0.3 秒淡入字卡，全长 12 秒，用 `post/assemble.py` 拼。
