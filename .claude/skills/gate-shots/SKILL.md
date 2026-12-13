---
name: gate-shots
description: Gate 4 of the episode workflow. Write shots for each approved scene: paintable Seedream visual, spoken subtitle, optional italic inner voice, duration. Writes only scenes[].shots in episodes/epNN.yaml, then stops for approval. Can target one scene.
---

# Gate 4: Shots

Arguments: `epNN`, optionally a scene id (`/gate-shots ep03 s2`) to write or rewrite one
scene only.

1. Read `CLAUDE.md`, `series/style.md`, `series/series.yaml` and the episode file. Refuse
   if `scenes` is empty.
2. For each target scene write `shots[]`, typically 2 to 5 per scene, 15 to 25 per episode:
   - `visual`: for Seedream, soft painted no-outline style. Emotion and composition first:
     where she is in frame, what her face is doing, light, one telling detail. No text in
     image. Keep the heroine's design consistent across shots; reuse phrasing for her look.
   - `speaker`: who says the subtitle (Emma, Theo ...), null for a silent shot.
   - `subtitle`: what is said, short enough to read in about two seconds. Speech,
     not caption. May be null for a silent shot.
   - `inner_voice`: one honest first-person thought, or null. Not every shot needs one; at
     most about a third of shots should.
   - `duration_s`: realistic, 2 to 6 s. Total should land between 60 and 120 s including
     the 3 s opening title and 1 s end card.
3. Shot 1 has to work alone: the Reel autoplays from frame one and the cover is not shown.
   Say in one line why shot 1 stops a thumb.
4. The last shot lands as an image. If it needs an inner-voice explanation to work, the
   structure is the problem; say so instead of writing the explanation.
5. Self-audit per CLAUDE.md (parallel reversals in subtitles and inner voice are the
   usual failure). Set `status: shots`. Show the shots as a table (id, duration, subtitle,
   inner_voice) plus the visuals beneath, stop. Offer `/doctor` once.
