---
name: gate-derived
description: Redo the publishing copy of an episode (cover title, YouTube title, description, five hashtags) in episodes/epNN.yaml and re-render.
---

# Reveal and publishing layer

Argument: `epNN`.

- Ad version only (when Jackie asks): `reads_from` (which chat, what span) and `the_read`
  (one calm, specific, hedged sentence, never a verdict or advice).
- `derived.cover_title`: the title split across two lines (line 2 pink italic).
- `derived.youtube_title`: `{title} | Love & Other Uncertainties Ep. N`.
- `derived.description`: per `series/publishing.md`. No app mention unless Jackie asks.
- `derived.hashtags`: exactly 5. Verify niche fit and volume when web search is available;
  list verified ones in `hashtags_verified`.

Run `python3 tools/render.py epNN`. Show title, description and hashtags each in its own
code block, stop.
