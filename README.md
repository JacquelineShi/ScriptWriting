# ScriptWriting

Writing room for "Love & Other Uncertainties", a Bondary Originals animated short-drama
series. The repository is designed to be opened in Claude Code: `CLAUDE.md` is the agent's
brief, `.claude/skills/` holds one slash command per writing gate, and each episode is one
YAML file that every downstream asset is derived from.

```
CLAUDE.md               agent rules: source of truth, five gates, editing and writing rules
series/series.yaml      heroine, recurring men, worldview (project-level, read-only to the agent)
series/style.md         visual style, subtitles, month labels, cover and end card specs
series/publishing.md    title, description, hashtag and cross-posting rules
episodes/_template.yaml the episode data model
episodes/ep01.yaml      EP. 01 "When You're Not His Only Option" (published)
episodes/ep02.yaml      EP. 02 draft
docs/laper-notes.md     where this workflow comes from: a reverse engineering of laper.ai
.claude/skills/         /write (default) plus /gate-* for one layer and /doctor
```

Typical session:

```
/write ep03 "idea in one or two sentences"
```

That produces the whole episode (structure, scenes, shots with visuals, subtitles and inner
voice, cover and YouTube copy) plus a readable `episodes/ep03/script.md`. Then revise by
naming a target ("rewrite s4", "shorter subtitles in s2"), or redo one layer with
`/gate-structure`, `/gate-scenes`, `/gate-shots`, `/gate-derived`. `/doctor` gives notes
without editing.
