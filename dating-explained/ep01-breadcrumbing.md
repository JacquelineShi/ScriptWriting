# Dating, Explained. EP1 · Breadcrumbing

无对白，靠夸张的视觉隐喻解释一个 pattern。约 22 秒正片加 2.5 秒字卡，一个场景，一个长镜头。首选 Kling 4.5 单次生成 22 s（方案 A）；四段首尾帧版本保留作备用（方案 B）。
No dialogue; one pattern explained through an exaggerated visual metaphor. About 22 s plus a 2.5 s card, one location, one long take. First choice is a single 22 s Kling 4.5 generation (Plan A); the four-clip start-and-end-frame version stays as the fallback (Plan B).

状态：草稿，2026-12-18。结尾按 Jackie 选的版本：他在对面崖上又丢一颗，掉进深渊。
Status: draft, 2026-12-18. Ending as Jackie chose: he drops one more crumb from the far side, into the chasm.

---

## 中文速览

**感觉**：你一直在走，因为每隔几个星期他真的会给你一点什么。走到头才发现路是断的，而他还在丢。

**故事**：夜里一条很长的路，远处是纽约的天际线。他走在前面，腰上挂一个小口袋，时不时从里面拿出一颗发光的"面包屑"丢在地上，回头看一眼她跟上没有。第一颗是一个带爱心的对话气泡，她捡起来抱在胸口，笑得很开心。天空开始快速昼夜交替，她走了很久，第二颗是一条语音波形，她小跑过去捡，笑小了。又走了更久，围巾也戴上了，第三颗是一张迷你的烛光双人桌，她坐下，累但还在笑，蜡烛灭了，他已经在很远的地方。路到头了，是悬崖。她吓了一跳。对面崖上他回头，还是那个笑，手伸进口袋，又丢出一颗。她下意识伸手去接，伸到一半，收了回来。面包屑掉进中间的黑暗里，她看着它往下落。切字卡：BREADCRUMBING.

**四段**

| 段 | 秒 | 面包屑 | 她 | 他 | 时间感 |
|---|---|---|---|---|---|
| 1 | 5 | 带爱心的对话气泡 | 跳过去接住，整个人被粉光照亮 | 回头，温暖的笑 | 真实时间 |
| 2 | 5 | 语音波形条 | 已经很累，看到光突然冲刺过去 | 回头 | 日月快速划过天空，几个星期 |
| 3 | 5 | 迷你烛光双人桌 | 几乎没力气，看到烛光瞬间挺直，坐下，蜡烛灭 | 远处小小的，回头 | 更多日月轮转，围巾围紧 |
| 4 | 7 | 又一颗，掉进深渊 | 崖边一惊，伸手去接，伸到一半收回来，看着它落下 | 对面崖上，同一个笑 | 静止 |

**节奏规则**：走路段全部压成一秒的延时（太阳月亮快速划过天空，天色平滑渐变，不要明暗频闪），每颗面包屑落地给一秒慢的。快的是时间，慢的是希望。
**Pace rule**: every walking stretch is compressed into about one second of time-lapse (strobing sky); every crumb gets a full slow second. Fast is time passing, slow is hope.

---

## 方案 A · 单次生成 · Plan A · One generation（推荐 · recommended）

Kling 4.5 一次能出 3 到 45 秒，支持起始帧加结束帧，prompt 里按时间段分镜，声音原生生成。这一集是一条路上的长镜头，世界在变，人不变，正好是单次生成的用法。在 TapNow 里跑：Frames 模式，9:16（默认是 16:9，要改），22 s，480p。TapNow 没有把 480p 原样转成 1080p 的功能，所以挑中一条 480p 以后放大到 1080×1920；不满意再用同一套帧和 prompt 直接跑 1080p，那会是新的一条。
Kling 4.5 renders 3 to 45 s in one generation, takes a start frame and an end frame, reads a prompt split into timed shots, and generates audio natively. This episode is one long take down one path, the world changing around two unchanged people, which is exactly what a single generation is for. Run in TapNow: Frames mode, 9:16 (the default is 16:9, change it), 22 s, 480p. TapNow has no step that turns a 480p draft into the same clip at 1080p, so upscale the chosen 480p take to 1080×1920; if that falls short, run 1080p directly with the same frames and prompt, which gives a new take.

**需要的图：两张。** 起始帧和结束帧。中间的面包屑、烛光桌、悬崖全部靠文字，4.5 不支持中途插关键帧。
**Frames needed: two.** Start and end. Everything between (crumbs, table, cliff) comes from the prompt; 4.5 takes no mid-point keyframes.

**起始帧 · Start frame (Seedream)**
```
2D anime, bold clean linework, flat cel shading, deep slate-blue night, no text, no logos.
Side view of a straight dirt path at night across an empty slate-blue field, a small glowing New York skyline on the far horizon. A tall man in a dark jacket walks left to right, a small leather drawstring pouch at his hip, his right hand just releasing a palm-sized glowing pink speech-bubble with a tiny heart, caught in mid-air above the path. Three steps behind him, a woman in her early thirties with dark shoulder-length hair, cream knit sweater, a long burgundy scarf hanging loose and open, dark trousers, white sneakers, walking with a light bounce, eyes on the falling bubble, open hopeful face. The bubble is the only warm light.
```
（围巾从一开始就挂着，中途只是围紧，这样单镜头里不用凭空变出一条围巾。）
(The scarf is there from the start and only gets wrapped tight later, so the single take never has to invent one.)

**结束帧 · End frame (image-to-image from the start frame)**
```
Same style, same two characters and clothes. Wide shot from above and to the side at night: two cliffs with a black chasm between. The woman stands at the very edge of the near cliff, feet together, scarf wrapped tight, one hand half raised at her hip as if it had just reached out and come back, looking down. Below her a small pink glowing crumb falls into the chasm, trailing a thin pink streak. On the far cliff the man stands turned toward her, warm smile, one hand just leaving his pouch. Behind her, three dim grey crumbs lie far apart along the path. The small New York skyline glows beyond him.
```

**Kling 4.5 prompt（22 s）**
```
2D anime, bold clean linework, flat cel shading, exaggerated squash and stretch, soft speed lines on fast motion. Deep slate-blue night, one warm pink glow for every crumb. No text, no logos. Style, faces and clothes follow the start frame throughout: the woman in a cream knit sweater, long burgundy scarf, dark trousers, white sneakers; the man in a dark jacket with a small leather pouch at his hip. One continuous take, no cuts. Audio: footsteps on dirt, wind, small chimes, no dialogue, no music unless stated.

0-5s. Camera tracks sideways at walking pace along a straight dirt path across an empty night field, a small New York skyline on the horizon. The man walks ahead, left to right, drops a palm-sized glowing pink speech-bubble with a tiny heart from his pouch. It bounces once with a soft chime. The woman leaps forward and catches it on the bounce with both hands, pink light washing over her whole body, eyes closed, wide smile. He glances back over his shoulder with a warm smile and keeps walking.

5-10s. Time-lapse: a sun and then a moon arc fast across the sky, the sky colour sweeping dawn, dusk, night, several smooth cycles in two seconds, no flicker, while she walks on alone, slower, the bubble in her hand fading to grey. The time-lapse settles at night. Far ahead he drops a glowing pink voice-message waveform bar from his pouch; it bounces with a chime. The moment she sees the glow she breaks from a trudge into a sprint, drops to a crouch and picks it up; its bars pulse with a warm muffled male murmur, no words. A smaller smile. He glances back, then walks on.

10-15s. A longer, faster time-lapse, more sun and moon arcs. She pulls the scarf tight around her neck, shoulders sagging, feet dragging, the path behind her endless. It settles at night. Ahead on the path sits a tiny candlelit table for two: tabletop at her knee height, two chairs at her ankle height, one candle, a warm pool of light. The instant the candlelight touches her face her spine straightens and her step quickens. She sits on the tiny chair, knees up by her chest, tired smile in candlelight, a short warm string phrase. The candle gutters out, a thread of smoke, the music cuts dead, cold blue light. Far down the path his small figure glances back.

15-22s. She walks on and stops dead at a cliff edge, heels skidding, arms out, a sharp gasp. Camera pulls back and up into a wide high shot: two cliffs, a black chasm between, three dim grey crumbs far apart on the path behind her. On the far cliff he turns, gives the same warm smile, and lets one more glowing pink crumb fall from his pouch. Her hand reaches out for it on reflex, a small reach from the waist, stops halfway, and comes back to her side. The crumb sinks into the chasm, a pink streak into black, one small receding chime. Her eyes follow it down; her face settles, still. Hold on the wide shot in silence.
```

**成本（TapNow）**：22 s 480p 一次 242 credits。Higgsfield 博客的 45 s 示例抽了四次才过，按两到四次预算。
**Cost (TapNow)**: 242 credits per 22 s 480p run. Higgsfield's own 45 s example took four attempts, so budget two to four.

**风险**：Higgsfield 自己写的："complex single takes can morph"，而且批次之间质量不稳。如果 480p 里人物中途变形或面包屑丢了，先按博客的建议在同一段里把道具每一镜都重提一次（上面已经这样写了），再抽一次；两次还不行就退到方案 B，把 22 s 拆成四段首尾帧分别生成。
**Risk**: Higgsfield's own words: "complex single takes can morph", and quality varies between batches. If a 480p take morphs a character or drops a crumb, keep the prop named in every shot (done above) and re-roll once; if it fails twice, fall back to Plan B, the same 22 s as four start-and-end-frame clips.

---

## 方案 B · 四段备用 · Plan B · Four clips, fallback

## 风格与角色 · Style and characters

**风格行（每个 prompt 开头原样复制）**
**Style line (paste at the top of every prompt)**

```
2D anime, bold clean linework, flat cel shading, exaggerated squash and stretch, soft speed lines on fast motion. Palette: deep slate blue night, one warm pink glow for every crumb. No text, no logos.
```

**场景**：夜里一条笔直的土路，穿过一片空旷的深蓝色原野，远处地平线上是很小的纽约天际线，发着微光。路面复用在全部四段里。
**Location**: a straight dirt path at night across an empty slate-blue field, a small glowing New York skyline far on the horizon. The same path is reused in all four clips.

**Emma（简化线稿版）**：三十出头，深色及肩头发，奶白色针织毛衣，深色直筒裤，白色球鞋。第三段起加一条很长的酒红色围巾。表情靠眼睛和嘴角，剪影要一眼认出是她。
**Emma (simplified line version)**: early thirties, dark shoulder-length hair, cream knit sweater, dark straight trousers, white sneakers. From clip 3 she wears a very long burgundy scarf. Expression lives in the eyes and the corners of the mouth; the silhouette must read as her at once.

**他**：高，深色夹克，腰侧挂一个小小的皮质抽绳口袋。回头的时候是真心的暖笑，不是坏笑。
**Him**: tall, dark jacket, a small leather drawstring pouch at his hip. When he looks back it is a real, warm smile, never a smirk.

**面包屑**：三颗都是同一种材质，粉色发光的小物件，巴掌大，落地会轻轻弹一下，带一声风铃似的叮。
**Crumbs**: all three are the same material, palm-sized pink glowing objects that bounce once on landing with a small chime.

**参考图规则**：每段只挂起始帧（和结束帧）做参考，风格、脸、衣服都跟起始帧。不挂角色表。
**Reference rule**: attach only the clip's start frame (and end frame). Style, faces and clothes all follow the start frame. No character sheets.

---

## 段 1 · 第一颗 · Clip 1 · The first crumb（5 s）

**中文**：他走在前面，从口袋里拿出一个带爱心的对话气泡丢在地上，叮一声弹了一下。她几步之后跑上来捡起，抱在胸口，笑得很开心。他回头看她一眼，暖笑，继续走。

**起始帧 · Start frame (Seedream)**
```
[style line]
Side view of a straight dirt path at night across an empty slate-blue field, a small glowing New York skyline on the far horizon. A tall man in a dark jacket walks left to right, a small leather drawstring pouch at his hip, his right hand just releasing a palm-sized glowing pink speech-bubble with a tiny heart, caught in mid-air above the path. Three steps behind him, a woman in her early thirties with dark shoulder-length hair, cream knit sweater, dark trousers, white sneakers, walking with a light bounce, eyes on the falling bubble, open hopeful face. Cool night light, the bubble is the only warm source.
```

**结束帧 · End frame (image-to-image from the start frame)**
```
Same path, same framing, same two characters and clothes. The woman now kneels on the path holding the glowing pink speech-bubble pressed to her chest with both hands, eyes closed, wide delighted smile, pink light on her face. The man is six steps further along, half turned, looking back over his shoulder at her with a warm smile, pouch still at his hip.
```

**Kling 4.5 prompt**
```
[style line]
Camera tracks sideways with them at walking pace. The man walks ahead without hurry. The glowing pink speech-bubble drops from his hand, bounces once on the path with a soft chime and settles glowing. The woman skips forward, scoops it up and presses it to her chest with both hands, closing her eyes, smile spreading wide. The man glances back over his shoulder, warm smile, then faces forward and keeps walking. Style, faces and clothes follow the start frame.
```

**声音 · Sound**：脚步声，一声风铃似的叮，她短短的一声吸气。无对白。
Footsteps on dirt, one small chime, her short happy intake of breath. No dialogue.

---

## 段 2 · 几个星期后 · Clip 2 · Weeks later（5 s）

**中文**：天空快速昼夜交替五六次，她还在走，手里的气泡慢慢变灰，脚步慢下来。远处他丢下一条发光的语音波形条。她小跑过去捡起来，波形条跳动着发出闷闷的、听不清字的温暖男声。她笑了，比上次小。他回头看一眼。

**起始帧 · Start frame (image-to-image from clip 1 end frame)**
```
Same path, wider framing. The woman walks alone in the middle distance, slower, shoulders a little lower, holding the speech-bubble in one hand at her side, its pink glow faded to dull grey. The man is a small figure far ahead on the path. The sky is caught mid-change, half night, half pale dawn. Same clothes as clip 1.
```

**结束帧 · End frame**
```
Same path, night again. The woman crouches on the path holding a palm-sized glowing pink voice-message waveform bar in both hands, its bars lit, pink light on her face, a small tired smile. The grey speech-bubble lies on the path beside her. The man, far ahead, is half turned, looking back at her.
```

**Kling 4.5 prompt**
```
[style line]
Time-lapse: a sun and then a moon arc fast across the sky, the sky colour sweeping dawn, dusk, night, several smooth cycles in the first two seconds, no flicker, while the woman keeps walking, her bounce gone, the speech-bubble in her hand dimming from pink to grey. The time-lapse settles at night. Far ahead the man reaches into his pouch and drops a small glowing pink waveform bar; it bounces once with a chime. The moment she sees the glow she breaks from a trudge into a sprint, drops to a crouch and picks it up. The bars pulse in her hands. Her smile returns, smaller than before. The man glances back over his shoulder, warm, then walks on. Camera holds wide, then eases in on her hands. Style, faces and clothes follow the start frame.
```

**声音 · Sound**：延时段用风声和快速的昼夜环境音切换；波形条跳动时是一段闷闷的温暖男声，听不出字。
Wind and rapidly switching day and night ambience under the time-lapse; when the bar pulses, a warm muffled male murmur with no words.

---

## 段 3 · 最大的一颗 · Clip 3 · The big one（5 s）

**中文**：频闪更长，她围上了很长的围巾，拖着脚走，身后的路看不到头。前方一团很大的暖光：路中间摆着一张迷你的烛光双人桌。她走过去坐下，烛光照在脸上，累，但还在笑。蜡烛灭了。黑暗深处他小小的一个影子，回头看一眼。

**起始帧 · Start frame (image-to-image from clip 2 end frame, so the waveform bar carries over)**
```
Same path, wide framing, same direction of travel as clips 1 and 2 (left to right). The woman walks slowly, dragging her feet, now wearing a very long burgundy scarf over the cream sweater, the grey waveform bar hanging from one hand. Behind her the path stretches back to the horizon. Ahead on the path, a tiny candlelit table for two, tabletop at her knee height, two chairs at her ankle height, one lit candle, a warm pink-gold pool of light much bigger than any crumb so far. The man is a tiny figure beyond it.
```

**结束帧 · End frame**
```
Same path. The woman sits on one of the tiny chairs at the small table, knees up, scarf pooled around her, hands folded on the table, tired eyes, soft smile. The candle has just gone out, a thin thread of smoke rising, the warm light gone, only cold blue night on her. Far in the dark the man is a small half-turned silhouette looking back.
```

**Kling 4.5 prompt**
```
[style line]
Time-lapse: more sun and moon arcs, faster and longer than before, smooth sky gradients, no flicker, while the woman trudges forward in her long scarf, shoulders sagging, the path behind her endless. It settles at night. The instant the candlelight touches her face her spine straightens and her step quickens; she walks to the tiny table and sits on the tiny chair, knees up by her chest. Warm candlelight on her face, a tired smile. She holds it for a moment. The candle gutters and goes out, a thread of smoke, the warm pool of light collapses to cold blue. Far down the path the small figure of the man glances back, then walks on. Camera slowly pushes in from wide to her face at the table. Style, faces and clothes follow the start frame.
```

**声音 · Sound**：风，脚步拖地。坐下时一小段温暖的弦乐，蜡烛灭的时候戛然而止，只剩风。
Wind, dragging footsteps. A short warm string phrase as she sits, cut off dead when the candle goes out; only wind remains.

---

## 段 4 · 路到头了 · Clip 4 · The end of the path（7 s）

**中文**：她走到路的尽头，前面是悬崖，下面是黑的。她猛地停住，一惊，一秒。拉成大全景：他站在对面崖上，回头，还是那个笑，手伸进口袋，又丢出一颗。她下意识伸手去接，伸到一半，收了回来。面包屑发着粉光掉进中间的深渊，她看着它往下落，脸慢慢平静下来。定格。切字卡。

**起始帧 · Start frame (image-to-image from the path)**
```
Same path, from behind the woman at a low angle. The path ends three steps ahead of her at a cliff edge; beyond it a wide black chasm, and on the far side a matching cliff where the man stands small, facing away, pouch at his hip. The New York skyline glows faintly beyond him. She is mid-step, long scarf trailing, the grey waveform bar in her hand.
```

**结束帧 · End frame**
```
Wide shot from above and to the side, both cliffs in frame with the black chasm between. The woman stands at the very edge, feet together, scarf still, one hand half raised at her hip as if it had just reached out and come back, looking down into the dark. Below her, a small pink glowing crumb falls into the chasm, trailing a thin pink streak. On the far cliff the man stands turned toward her, warm smile, one hand just leaving the pouch. Her face is quiet. Behind her, three dim grey crumbs lie far apart along the path.
```

**Kling 4.5 prompt**
```
[style line]
The woman takes two steps and stops dead at the cliff edge, heels skidding, arms out, a sharp gasp, eyes wide for one second. Camera pulls back and up into a wide high shot: both cliffs, the black chasm between. On the far side the man turns, gives the same warm smile, reaches into his pouch and lets one more glowing pink crumb fall. Her hand reaches out for it on reflex, a small reach from the waist, stops halfway, and comes back to her side. The crumb drops into the chasm, a pink streak sinking into black. Her eyes follow it down. Her face settles, still and quiet. Hold on the wide shot. Style, faces and clothes follow the start frame.
```

**声音 · Sound**：鞋底滑地，她一声吸气，然后全静。面包屑落下时一声很小的叮，越来越远，没有落地声。
Shoes skidding, her gasp, then full silence. One small chime as the crumb falls, receding, with no landing.

---

## 字卡 · End card（2.5 s，模板，后期一次性）

```
BREADCRUMBING.
隔几个星期给你一点点，让你一直走，却哪儿也到不了。
A little, every few weeks, enough to keep you walking, and it never leads anywhere.

DATING, EXPLAINED.
```

字卡停 2.5 秒：有定义要读，1 秒不够。如果定义改放到 caption 里，字卡可以回到 1 秒。口号待定，候选："follow for more of modern dating, explained"。
The card holds 2.5 s: there is a definition to read and 1 s is not enough. If the definition moves to the caption, the card can go back to 1 s. The follow line is open; candidate: "follow for more of modern dating, explained".

---

## 生成清单 · Generation list

| 图 | 来源 |
|---|---|
| 1 起始帧 | 文生图，定风格和两个人 |
| 1 结束帧 | 图生图，自 1 起始帧 |
| 2 起始帧 | 图生图，自 1 结束帧 |
| 2 结束帧 | 图生图，自 2 起始帧 |
| 3 起始帧 | 图生图，自 2 起始帧（加围巾、加桌子） |
| 3 结束帧 | 图生图，自 3 起始帧 |
| 4 起始帧 | 图生图，自路面，换机位 |
| 4 结束帧 | 图生图，自 4 起始帧 |

八张图，一个场景。第一张定下来之后，其余全部图生图，衣服和脸跟着第一张走。
Eight frames, one location. Once frame 1 is approved, everything else is image-to-image from it, so clothes and faces stay put.

## 自检 · Self-audit

- 22 s 正片加 2.5 s 字卡，一个长镜头（或四段备用）。
- 第一段前两秒就有不对劲的东西：发光的对话气泡从他手里掉下来。
- 全程无对白，无画面内文字，唯一的字在字卡。
- pattern 靠口袋、回头、间距、最后一颗说明白，没人解释。
- 他每次回头都是真心的，不是反派；她的身体每次都不一样：跳着接、冲刺、挺直、伸手又收回。
