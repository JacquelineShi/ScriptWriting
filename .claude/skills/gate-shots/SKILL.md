---
name: gate-shots
description: Redo shots for one scene or a whole episode in episodes/epNN.yaml: image prompt, motion prompt, dialogue, phone texts, rare inner voice, duration. Can target one scene (/gate-shots ep03 s2).
---

# Shots layer

Arguments: `epNN`, optionally a scene id.

For each shot:
- `duration_s`: 2 to 4. Whole episode 10 to 18 shots, 30 to 60 s with the 1 s end card.
- `image`: concise still prompt for this shot only: who, where, expression, pose,
  composition, light. Characters per the approved designs. No text in the image; phones show
  a blank glowing screen.
- `motion`: image-to-video from that still: the action, the expression change, the camera
  move. Nothing else.
- `speaker` + `dialogue`: what is said aloud, natural American English, short enough to read
  in about two seconds. Only when someone actually speaks.
- `texts`: phone messages on screen, `{from, text}`, written the way people text.
- `zh`, `dialogue_zh`, text `zh`: the Chinese layer (CLAUDE.md), natural spoken Chinese.
- `inner_voice`: 0 to 2 in the whole episode. Never names the pattern or the lesson.

Shot 1 must stop the scroll on its own: a face, an action, a message landing.

Re-render with `python3 tools/render.py epNN`, show the shots, stop.
