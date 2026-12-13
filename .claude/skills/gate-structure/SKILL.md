---
name: gate-structure
description: Gate 2 of the episode workflow. Write the episode's Markdown outline (causal chain, ending promise) and 3 to 6 beats from the approved premise. Writes only outline and beats in episodes/epNN.yaml, then stops for approval.
---

# Gate 2: Structure

Argument: `epNN`.

1. Read `CLAUDE.md`, `series/series.yaml` and the episode file. Refuse to run if `feeling`
   or `logline` is null: tell Jackie gate 1 is not done.
2. `outline`: Markdown, 8 to 15 lines. Each unit says what changes, why the next unit
   follows, and what pressure increases. End with the ending promise: the image or line the
   episode lands on, and the feeling it leaves. For a 1 to 2 minute episode the shape is
   usually: a warm start, the first sign, the pattern repeating, the moment she sees it,
   the landing.
3. `beats`: 3 to 6. Each is one change (decision, reversal, discovery, escalation) written
   as action + intent + result. "She waits" is not a beat. "She drafts a reply three
   times and sends the shortest one; his answer comes two months later" is.
   Test: if two beats can swap places without changing the story, the chain is weak.
4. Do not create scenes or shots. Do not touch gate-1 fields; if the outline shows the
   premise needs changing, say so and propose the smallest change.
5. Self-audit per CLAUDE.md, set `status: structure`, show the outline and beats, stop.

If Jackie asks for a change, edit the named section only ("revise beats b3 and b4, keep
the ending") and say what changed.
