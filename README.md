# ScriptWriting

Writing room for "Love & Other Uncertainties", Bondary Originals' animated micro-drama series
(9:16, 30 to 60 s per episode). Open it in Claude Code: `CLAUDE.md` is the agent's brief,
`.claude/skills/` holds the commands, and each episode is one YAML file that everything else
is rendered from.

```
CLAUDE.md               agent rules: what an episode is, source of truth, writing rules
series/series.yaml      Emma, the men, the product-reveal setting, Jackie's overrides of the brief
series/style.md         art direction, text added in post, opening, cover and end card
series/publishing.md    title, description, hashtag and cross-posting rules
episodes/_template.yaml the episode data model (English for the screen, Chinese for reading)
episodes/epNN.yaml      one file per episode
episodes/epNN/          rendered: script.md (中文速览 + 中英对照分镜), subtitles.md (post sheet), prompts.md (image + motion)
tools/render.py         python3 tools/render.py epNN
docs/laper-notes.md     where this workflow comes from: a reverse engineering of laper.ai
```

Typical session:

```
/write ep04 "idea in one or two sentences"
```

That writes the whole episode in one pass and renders `episodes/ep04/script.md`, which opens
with a Chinese overview. Revise by naming a target ("rewrite s4", "shorter dialogue in s2"),
redo one layer with `/gate-premise`, `/gate-structure`, `/gate-scenes`, `/gate-shots`,
`/gate-derived`, or get notes without edits with `/doctor`.
