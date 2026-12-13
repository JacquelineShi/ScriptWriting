# Laper.ai 拆解 + Bondary 剧本 Agent 蓝图

整理日期：2026-12-13。来源：laper.ai 首页、/docs 全部 AI 相关页面、/features 页面、前端 JS bundle。
没有拿到的部分：登录后的 app、服务端 agent 的 system prompt 和 tool schema（这些在 chat.laper.ai 后端，前端看不到）。下面标注了哪些是看到的、哪些是推断的。

---

## Part 1. Laper 是什么

一句话：一个"剧本是唯一真相源"的编剧工作台，AI 是在上面做有范围限制、可一键撤销的读写操作的协作者。它刻意不做"给我一段剧情我帮你写完"的聊天机器人。

四个 surface：Script（剧本）、Cinema Studio（分镜 / 视频生成）、Novel、Interactive。你只需要关心 Script。

定价（FAQ 原文）：Free；Plus $20/月；Pro $48/月；Max $100/$200/$400。AI 对话额度和生图/视频 credits 是两个独立的表。

### 1.1 技术栈（从 bundle 和文案看到的）

| 层 | 用的东西 | 证据 |
|---|---|---|
| 前端 | React + Vite，Plate 富文本编辑器 | asset 命名、文案里 "Plate-to-Loro path" |
| 协同 | Loro CRDT，IndexedDB 本地缓存 + WebSocket | 首页技术区块，`/api/v1/loro` |
| Agent 框架 | Mastra（TypeScript agent 框架） | footer "Loro CRDT · Mastra · Claude Code" |
| 后端 | api.laper.ai、chat.laper.ai（SSE 流式）、Cloudflare R2 存资源 | bundle 字符串、`text/event-stream` |
| 登录 / 支付 | Supabase Auth、Stripe | bundle 中 Supabase auth client、Stripe |
| 文本模型 | DeepSeek、OpenAI / OpenRouter（具体型号未暴露） | bundle 字符串 |
| 图 / 视频模型 | Seedream、Seedance 2.0/2.5、Kling、Flux、Veo、gpt-image、Gemini "nano banana" | bundle 模型 ID 列表 |

Footer 里写 "Claude Code"，推断他们是用 Claude Code 开发的，不是说 agent 底层用 Claude。

### 1.2 核心数据模型（这是最值得学的部分）

剧本存成 **typed nodes**，不是纯文本：scene_heading / action / character / dialogue / parenthetical / transition。所有结构视图都是从这些 node **推导**出来的：

```
screenplay nodes
├─ scene_heading 顺序  → 场次顺序（唯一权威）
├─ scene_heading 地点  → Location 实体
├─ character cue      → Character 实体
└─ scene 范围         → 分镜 / 场次级规划上下文
```

然后他们把"推导出来的事实"和"作者手写的规划"严格分开：

| 数据 | 性质 |
|---|---|
| Scenes、Locations、Characters | 从剧本自动推导，不许手动维护第二份 |
| Outline（Markdown） | 每集一份，作者或 AI 显式编辑，是"结构契约" |
| Beats | 每集的"变化单元"（决定、反转、发现、升级），不是场次的复制 |
| Worldview | 项目级 key/value 规则，AI 默认只读 |
| Knowledge | 研究资料库，AI 按需检索，不全量塞进 context |
| Advisors | 只读的"方法论镜头"（如 "Hollywood Film"、"40-EP Director"），付费 |

原话："Software can reliably identify a scene heading. It cannot reliably decide that a quiet glance is the thematic midpoint without interpretation." 确定性的交给代码，戏剧判断留给人和 AI 显式操作。

### 1.3 AI 的读写范围（scope）

AI 读剧本不是"整篇贴进去"，而是显式 scope：
- cursor（光标处）
- selection / range（选中范围）
- scene（当前场）
- outline
- stable node（某个具体 node id）
- full draft，**上限 800 个 node**，超了会报告截断，长剧本走 "先读 outline 再定点读场次" 的流程

写入规则：
- 每次 AI 编辑是一个可一键撤销的 "AI turn"
- 编辑指定 node 类型（这段是 action 还是 dialogue），不是回一段 prose 让用户粘贴
- 不做后台自动"清理"，格式自动、文本改动必须显式
- Worldview 必须在**最新一条消息**里明确要求写入才能改（"keep this in mind" 不算授权）
- Advisor 不能自己雇自己，权限跟项目角色走（Viewer 只读）

### 1.4 用户流程（docs 里的 Quick start）

1. 新建项目，写一段 brief：主角要什么、谁阻碍、格式规模（短片 / 剧集）、一个调性或主题约束。可附 DOCX/PDF/TXT/MD。
2. 项目打开后 agent 跑第一轮 cold start：可能生成标题、outline、beats、角色、地点、开场戏。顺序不固定。
3. 用户在五个 **review gate** 上审：
   - Premise gate：主角、目标、对立面、代价、格式
   - Structure gate：outline 的因果链和结局承诺
   - Beat gate：本集的反转和升级
   - Entity gate：去重角色名、理清关系和地点
   - Page gate：每次只写一小组场次，审完再继续
4. 之后所有修改都要求"最小诚实范围 + 不变量"，docs 给的范例句式：
   > "Tighten the selected dialogue by about one third. Keep the phrase 'nine years late,' preserve Nia's lie, and do not alter the scene heading or following action."
5. 结构问题先改 outline/beats 再生成页面；日常文字改动保持局部。

### 1.5 Script Doctor（诊断模式）

流程是 "map → inspect → diagnose"：先读 outline 画出结构图，再只读关键场次，然后按 scene / character / conflict / theme 给出带优先级的 notes。输出形态是挂在场次上的 notes，不覆盖任何一行。每个 advisor pass 产出一个 scoped revision，用户 apply 或 undo。

---

## Part 2. 你的剧本 Agent 应该抄什么、不抄什么

你的产品形态和 Laper 差很多：Laper 服务 90 分钟电影和 40 集短剧的 writers room；你是一个人做 1 到 2 分钟的 9:16 动画短剧，每集独立成篇，固定女主、循环出现的男人，Seedream 出图，白字 Satoshi 字幕 + 斜体内心独白 + Playfair 月份标签。

### 值得抄的四个原则

1. **剧本是唯一真相源，其他东西是推导出来的。** 你的"剧本"最终要变成分镜 prompt、字幕文件、封面标题、YouTube 标题和描述。这些都应该从一份结构化剧本生成，而不是各改各的。
2. **结构化节点，不是一坨文本。** 哪怕只是一个 JSON 文件，也要让 agent 操作 `scene[3].dialogue[2]` 而不是"把中间那段改一下"。
3. **分阶段 gate，每一步小而可审。** 你在 EP. 01 / 02 的工作方式本来就是这样（先故事、再分镜、再字幕）。把它写进 agent 流程。
4. **诊断和修改分开。** 让 agent 先说"哪里不对、为什么"，你点头了再改。这是 Laper 口碑最好的功能，也是最省你时间的。

### 不要抄的

- CRDT 协同、多人权限、Advisor 付费体系、Final Draft 导出。你一个人用，这些全是成本。
- 好莱坞剧本格式（INT./EXT.、Courier 12pt）。你的输出是竖屏动画分镜 + 字幕，格式应该围绕"一个画面 + 一句字幕 + 一个情绪"来设计。
- 800 node 的 full draft 机制。你一集可能只有 15 到 25 个镜头，整集放进 context 完全没问题。

---

## Part 3. Bondary 剧本 Agent 蓝图

### 3.1 数据模型（建议一集一个 JSON / YAML 文件）

```yaml
series:
  title: Love & Other Uncertainties
  heroine: # 固定女主，项目级
  recurring_men: []        # Ben 等，项目级，带"他的模式"一句话
  worldview:               # 项目级规则，agent 默认只读
    tone: literary, Sex and the City mould, standalone episodes
    pov: heroine first person, inner voice allowed
    visual: Seedream soft painted no-outline (EP02+ style ref)

episode:
  number: 2
  title: The Man Who Always Comes Back   # 文学感，不是 pattern label
  feeling: # 一句话：任何在 situationship 里的人都认得的感受。这是封面/描述/YouTube 标题的共同源头
  logline:
  outline: |             # Markdown，因果链，结尾承诺
  beats:                 # 变化单元，不等于镜头
    - id: b1
      change: # 决定 / 反转 / 发现 / 升级，写成"动作 + 意图 + 结果"
  scenes:                # 推导层：每个 scene 有 month 标签、地点、出场角色
    - id: s1
      month: March
      location:
      shots:
        - id: s1.1
          visual: # 给 Seedream 的画面描述，含情绪和构图
          subtitle: # 白字 Satoshi 字幕，口语
          inner_voice: # 可空；斜体
          duration_s:
derived:                  # agent 从上面生成，不手改
  cover_title_two_lines:  # 第一行 slate Playfair，第二行 pink italic
  youtube_title:          # "{episode hook} | Love & Other Uncertainties Ep. N"
  description:            # 命名感受，不剧透视频内细节，不复述剧情
  hashtags: []            # 5 个
```

### 3.2 工作流（五个 gate，对应你现有的做法）

| Gate | Agent 做什么 | 你审什么 |
|---|---|---|
| 1 Premise | 从你一句话的 idea 生成 feeling + logline + 这集的男人是谁、他的模式是什么 | 这个感受是不是"任何人都认得"的 |
| 2 Structure | 写 outline（因果链）和 3 到 6 个 beats | 反转在哪、结尾落在什么情绪 |
| 3 Scenes | 把 beats 拆成带月份标签的 scenes，每场一句话 | 月份跨度、节奏 |
| 4 Shots | 每场拆成 shots：visual + subtitle + inner_voice | 字幕是不是口语、画面能不能画 |
| 5 Derived | 生成封面两行标题、YouTube 标题、描述、5 个 hashtag | 按你 EP. 01 的反馈审 |

每一步 agent 只输出这一步的产物，等你确认再往下走。修改时要求"范围 + 不变量"，比如："只改 s3 的两条字幕，保留内心独白，不动月份和画面。"

### 3.3 诊断模式（Script Doctor 的短剧版）

在 Gate 4 之后，加一个只读的 "doctor" 步骤，输出带优先级的 notes，不改文本：
- 情绪曲线：哪一个 shot 是感受的最高点？前面有没有铺够？
- 开场 3 秒：第一个画面 + 第一句字幕能不能让人停下？（Reel 从第一帧自动播放，封面不显示）
- 字幕密度：有没有一个 shot 字太多，2 秒读不完？
- 月份标签：时间跳跃是否服务于"他又回来了"这种模式？
- 结尾：是不是一个不需要 inner voice 解释的画面？

### 3.4 System prompt 草稿（可以直接拿去用）

```
You are the script writer for "Love & Other Uncertainties", a Bondary Originals animated short-drama series for TikTok, Instagram Reels and YouTube (9:16, 1 to 2 minutes, standalone episodes).

The series has a fixed heroine and recurring men. Every episode names one feeling anyone in a situationship recognises, and shows it through concrete scenes, not explanation. Tone is literary, close to Sex and the City. Titles are literary, never pattern labels.

You work on one structured episode file. The episode file is the source of truth. You never write prose outside it.

You work in five gates, one at a time, and stop after each for approval:
1 Premise: feeling, logline, which man and his pattern.
2 Structure: Markdown outline with a causal chain and an ending promise, plus 3 to 6 beats. A beat is a change (decision, reversal, discovery, escalation) written as action + intent + result.
3 Scenes: beats become scenes with a month label and a location. Several beats may share a scene.
4 Shots: each scene becomes shots. Each shot has: visual (a paintable image description for a soft, painted, no-outline style; emotion and composition, no text in image), subtitle (spoken, short, readable in about 2 seconds, white Satoshi), optional inner_voice (italic, first person), duration in seconds.
5 Derived: two-line cover title, YouTube title in the form "{episode hook} | Love & Other Uncertainties Ep. N", a description that names the feeling and describes the series broadly as stories about modern love and dating, and 5 hashtags.

Editing rules:
- Edit only the scope the user names (a shot id, a scene id, a field). Keep everything the user lists as invariant. Say what you changed.
- Never rewrite a field the user did not ask about. Never change project-level worldview unless the latest message asks for a specific value.
- When asked to diagnose, return prioritised notes attached to shot or scene ids. Do not edit.
- Before a structural rewrite, update outline and beats first, then shots.

Writing rules (hard):
- No em dashes.
- No parallel reversal lines ("it isn't X. it's Y.", "stop X. start Y.", "silence isn't X. silence is Y."). Rewrite so the two halves do not mirror.
- No fabricated numbers or absolute claims about men or women in general.
- No moralising or inspirational tails. No begging CTAs. The only CTA is "follow for more thoughts on love and dating" on the end card.
- The description must not recap the plot or open with a detail from inside the video that viewers have not seen yet.
- No product mention of Bondary in script or description.
- Subtitles are speech, not captions. Inner voice is one honest thought, not a thesis.
```

### 3.5 实现路径（按省事程度排）

1. **最省事：一个 Claude Project 或 Claude Code skill。** 把 3.4 当 system prompt，把 series 级信息（女主、男人、worldview、EP. 02 的分镜当 style 参考）放成 Knowledge 文件，剧本用一个 YAML 文件来回改。你现有的工作方式已经是这样，只是把规则写死。
2. **中等：Claude Code 里加几个 tool。** `read_episode(ep, scope)`、`propose_edit(ep, path, new_value, reason)`、`diagnose(ep)`、`derive(ep)`（生成封面标题 / YouTube 标题 / 描述 / 字幕 SRT / Seedream prompt 列表）。每次 propose_edit 写一个 git commit，就有了 Laper 的"一键撤销 AI turn"。
3. **最重：自己做 web app。** 用 Mastra 或 Claude Agent SDK，Supabase 存 episode JSON。只有你想给别人用时才值得。

我的建议是从 1 开始，EP. 03 就用这套流程跑一遍，跑完再决定要不要上 2。

---

## 附：Laper 页面上值得收藏的几句话

- "Laper does not write the story for you. It maps the outline, reads the scenes that matter, then diagnoses structure, motivation, pacing, and scene-level problems."
- "Broad instructions such as 'make it better' force the assistant to invent both diagnosis and scope."
- "A beautiful block of prose is still wrong if it was inserted as action instead of dialogue or created a duplicate character."
- "Beats are plans, not proof."
