---
name: doctor
description: Read-only script doctor for an episode. Reads thesis, outline and beats first, then the shots that matter, and returns prioritised notes attached to scene and shot ids. Never edits the episode except to record notes in doctor_notes.
---

# Doctor (read-only)

Argument: `epNN`, optionally a focus (`/doctor ep03 opening`).

Read `thesis`, `outline`, `beats`, then only the scenes and shots the structure points at.
Say which you read.

Checks, in priority order:

1. **Shown, not told.** Can a viewer see the pattern from behaviour alone? Does any dialogue or inner voice explain the thesis? Any line poetic or advice?
2. **Chemistry.** Is there a moment of real warmth that makes her investment
   understandable? Is the man more than a villain, Emma more than a victim?
3. **Opening.** Shot 1: would a stranger stop scrolling? The cover is not shown in feed.
4. **The telling moment.** Is there one specific, visual detail where Emma notices? Is it
   given enough time to land (her face)?
5. **Ending.** Does the last shot land as an image? No product on screen unless this is an
   ad version Jackie asked for.
6. **Runtime and density.** 30 to 60 s, 10 to 18 shots, nothing on screen too long to read.
7. **Voice.** Natural American English; texts look like real texts; no parallel reversals.
8. **Production.** Image prompts concise and text-free, motion prompts only action and
   camera, locations reused where possible, character names match `series/series.yaml`.

Output: a list sorted by priority, each `priority · target id · note · smallest fix`. Write
it into `doctor_notes`. Change nothing else. Ask which notes Jackie wants acted on.
