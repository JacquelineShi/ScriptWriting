---
name: gate-premise
description: Gate 1 of the episode workflow. Turn a one-line idea into the episode's feeling, logline, the man and his pattern, and title candidates. Writes only the gate-1 fields of episodes/epNN.yaml, then stops for approval. Use when Jackie starts a new episode or gives an idea.
---

# Gate 1: Premise

Arguments: `epNN` and the idea, e.g. `/gate-premise ep03 "he only calls when he's sad"`.

1. Read `CLAUDE.md`, `series/series.yaml`, `series/publishing.md`. If `episodes/epNN.yaml`
   does not exist, create it from `episodes/_template.yaml` with `status: premise`.
2. Work out dramatic pressure first: who she wants, what he does, what it costs her, the
   constraint of the world. If the idea has no conflict, say so and ask one question.
3. Fill, and only fill:
   - `feeling`: one sentence anyone in a situationship recognises. Spoken, not clever.
   - `logline`: two sentences at most. Concrete, filmable.
   - `man.name`, `man.pattern`, `man.recurring`. Check `recurring_men` first; reuse before
     inventing. Do not invent a name if Jackie already has one in the idea.
   - `title_candidates`: 4 to 6 literary titles. No pattern labels ("Breadcrumbing",
     "The Situationship"). Mark one as your pick and say why in one line.
4. Run the CLAUDE.md self-audit on every line (parallel reversal, numbers, absolutes).
5. Show Jackie the filled fields as a short block and stop. Do not write the outline.
