---
name: doctor
description: Read-only script doctor for an episode. Maps outline and beats, reads the scenes and shots that matter, and returns prioritised notes attached to scene and shot ids. Never edits the episode. Use after gate 4, or whenever Jackie asks what is wrong before deciding what to change.
---

# Doctor (read-only)

Argument: `epNN`, optionally a focus (`/doctor ep03 opening`, `/doctor ep03 s4`).

Order of reading, like a script doctor and not a rewriter: `feeling` and `outline` first,
then `beats`, then only the scenes and shots the structure points at. Say which you read.

Checks, in priority order:

1. **Promise vs delivery.** Does the last shot deliver the ending promise in the outline
   as an image? Does the episode actually show the `feeling`, or explain it?
2. **Causal chain.** Any beat with no cause in the previous one, or no consequence in the
   next? Any scene that carries no beat?
3. **Opening three seconds.** Shot 1 image + subtitle: would a stranger stop? The cover is
   not shown in feed.
4. **Emotional curve.** Which shot is the peak? Is there a dip right before it? Is anything
   after the peak longer than it needs to be?
5. **Subtitle density and voice.** Any subtitle too long for about two seconds? Any line
   that reads as caption, advice or thesis rather than speech? Any parallel reversal line?
6. **Inner voice ration.** More than about a third of shots with inner voice, or an inner
   voice that explains what the image already shows?
7. **Time labels.** Do the month jumps serve the man's pattern, or just mark time?
8. **Consistency.** Heroine design phrasing consistent across visuals; names and locations
   match `series/series.yaml`.

Output: a list sorted by priority, each item `priority (high/med/low) · target id · note ·
smallest fix`. Write the same list into `doctor_notes` in the episode file. Change nothing
else. End by asking which notes Jackie wants acted on; do not act on your own.
