---
name: write
description: Default way to write an episode. Jackie gives an idea in one or two sentences; this produces the whole episode in one pass (feeling, logline, outline, beats, scenes with month labels, shots with visual + subtitle + inner voice, cover title, YouTube title, description, hashtags) into episodes/epNN.yaml and a readable episodes/epNN/script.md. Use whenever Jackie says "write ep03", gives an idea, or asks for a script.
---

# Write a whole episode from an idea

Arguments: `epNN` and the idea, e.g. `/write ep03 "he only texts when he's drunk"`.
If no episode number is given, use the next free one. If the idea is missing, ask for it in
one line and stop.

## Pass 1: build the episode file (internally, no stopping)

Read `CLAUDE.md`, `series/series.yaml`, `series/style.md`, `series/publishing.md`. Create
`episodes/epNN.yaml` from `episodes/_template.yaml` (or load the existing one and keep
anything Jackie has already filled). Then fill every section in order, applying the rules of
the matching gate skill but without pausing between them:

1. premise (`gate-premise`): feeling, logline, man, 4 to 6 title candidates, pick one as
   the working `title`
2. structure (`gate-structure`): outline with a causal chain and an ending promise, 3 to 6
   beats
3. scenes (`gate-scenes`): 4 to 7 scenes with month labels where a time jump serves the
   pattern
4. shots (`gate-shots`): 15 to 25 shots total; visual for Seedream, spoken subtitle, inner
   voice on at most a third of shots, durations summing to 60 to 120 s with the 3 s title
   and 1 s end card
5. derived (`gate-derived`): cover title split, YouTube title, description, 5 hashtags
   (mark unverified ones)

Set `status: draft`.

## Pass 2: doctor yourself

Run the `doctor` checks on your own draft. Fix anything high priority before delivering.
Record what you changed in `doctor_notes` so Jackie can see the reasoning.

## Pass 3: self-audit

Run the CLAUDE.md self-audit: parallel reversal lines, fabricated numbers, absolutes,
restated ideas, shot 1 strength, last shot lands as an image, YAML parses, ids unique.

## Deliver: the readable script

Run `python3 tools/render.py epNN`. It writes `episodes/epNN/script.md`, `subtitles.md` and
`seedream-prompts.md` from the YAML (never hand-edit those three). Show `script.md` to Jackie
in full. Its shape:

```
# EP. NN · {title}
{feeling}

## {month label or scene number} · {location}
{one-line scene summary}

**s1.1** ({duration}s)
Visual: {visual}
Subtitle: {subtitle}
*Inner voice: {inner_voice}*     (only if present)

...

## Cover / YouTube / Description / Hashtags
(title, youtube title, description and hashtags each in their own code block)
```

Then commit the episode files in one commit ("epNN: first full draft from idea").

Close with two or three lines at most: the one structural choice you made that Jackie
might want to overturn (where the reversal sits, which month span, which man), and that she
can change any part by naming it ("rewrite s4", "shorter subtitles in s2", "different title").
Do not list what you did.

## Revisions after the draft

Jackie edits by naming a target. Change only that target, keep everything else, say what
changed, commit. For a layer-wide redo use the matching gate skill (`/gate-shots ep03 s4`,
`/gate-structure ep03`). For a second opinion without edits use `/doctor ep03`.
