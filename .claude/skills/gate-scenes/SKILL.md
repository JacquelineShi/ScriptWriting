---
name: gate-scenes
description: Gate 3 of the episode workflow. Break approved beats into scenes with month labels, locations and one-line summaries. Writes only scenes[] (without shots) in episodes/epNN.yaml, then stops for approval.
---

# Gate 3: Scenes

Argument: `epNN`.

1. Read `CLAUDE.md`, `series/series.yaml`, `series/style.md` and the episode file. Refuse
   if `beats` is empty.
2. Create `scenes[]`, usually 4 to 7 for a 1 to 2 minute episode. For each:
   - `id` (s1, s2 ...), `month` (an on-screen label or null), `location`, `summary` (one
     line, what we see and what turns), `beats` (which beat ids this scene carries).
   - Every beat must be covered by at least one scene. A scene may carry several beats.
   - Month labels are for real time jumps that serve the pattern ("he comes back"), not
     decoration. Say the total span in your summary to Jackie.
3. Do not write shots, subtitles or inner voice yet.
4. Self-audit, set `status: scenes`, show the scene list as a table (id, month, location,
   summary), stop.
