---
name: write
description: Default way to write an episode. Jackie gives an idea in one or two sentences; this produces the whole 30 to 60 s episode in one pass (thesis, feeling, outline, beats, scenes, shots with image prompt, motion prompt, dialogue, phone texts, rare inner voice, cover title, YouTube title, description, hashtags) into episodes/epNN.yaml and renders a readable script. Use whenever Jackie says "write ep03", gives an idea, or asks for a script.
---

# Write a whole episode from an idea

Arguments: `epNN` and the idea. If no episode number is given, use the next free one. If the
idea is missing, ask for it in one line and stop.

## Pass 1: build the episode file (no stopping)

Read `CLAUDE.md`, then what it lists (brief overrides, the brief if present, series files).
Pacing model: short scenes, chemistry first, one telling moment Emma notices, and an ending
that lands as an image. No product reveal unless Jackie asks for an ad version.

Create `episodes/epNN.yaml` from `episodes/_template.yaml` (or keep what Jackie already
filled) and fill it top to bottom:

1. premise: `thesis` (internal), `feeling`, `logline`, `man` (reuse a man from
   `series/series.yaml` when the idea fits), 4 to 6 `title_candidates`, working `title`
   (Jackie's own title if she gave one)
2. structure: short `outline`, 3 to 5 `beats`
3. scenes: 4 to 6; time labels only where a jump matters
4. shots: 10 to 18 in total, 2 to 4 s each, runtime 30 to 60 s with the 1 s end card.
   For each: `image`, `motion`, and whichever of `dialogue`/`texts`/`inner_voice` the
   moment needs (often only one, sometimes none)
5. Chinese layer: `title_zh`, `zh.feeling`, `zh.logline`, `zh.outline`, `change_zh`,
   `summary_zh`, shot `zh`, `dialogue_zh`, text `zh` (see CLAUDE.md)
6. derived: cover title split, YouTube title, description, 5 hashtags (mark unverified)

Set `status: draft`.

## Pass 2: doctor yourself

Run the `doctor` checks on your draft and fix anything high priority. Record what you changed
in `doctor_notes`.

## Pass 3: self-audit and render

Run the CLAUDE.md self-audit. Then `python3 tools/render.py epNN`, which writes
`episodes/epNN/script.md`, `subtitles.md` and `prompts.md`. Show `script.md` to Jackie in full; it opens with the 中文速览.
Commit the episode in one commit ("epNN: first full draft from idea").

Close with two or three lines at most: the one choice she is most likely to overturn (the
telling moment, the ending image, which man), and that she can change any part by naming
it. Do not list what you did.

## Revisions

Change only the named target, keep everything else, re-render, say what changed, commit.
For a layer-wide redo use the matching gate skill; for notes without edits use `/doctor`.
