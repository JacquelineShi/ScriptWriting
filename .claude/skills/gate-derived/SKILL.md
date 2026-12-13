---
name: gate-derived
description: Gate 5 of the episode workflow. From the approved shots produce the cover title, YouTube title, description and five hashtags, plus export files (subtitle list, Seedream prompt list). Writes only derived.* in episodes/epNN.yaml and files under episodes/epNN/, then stops.
---

# Gate 5: Derived assets

Argument: `epNN`.

1. Read `CLAUDE.md`, `series/publishing.md`, `series/style.md` and the episode file.
   Refuse if any scene has no shots.
2. Fill `derived`:
   - `cover_title.line1` / `line2`: the approved `title` split into two lines (line 2 is
     the pink italic). Propose the split; Jackie decides.
   - `youtube_title`: `{title} | Love & Other Uncertainties Ep. N`.
   - `description`: 2 to 4 short lines. Names the feeling in the approved register, says
     the series is stories about modern love and dating, no plot recap, no detail from
     inside the video, no CTA beyond the end-card line, no product mention.
   - `hashtags`: exactly 5 (1 to 2 broad, 2 to 3 niche, optionally 1 series tag). Verify
     niche fit and volume with a web search when available and list the verified ones in
     `hashtags_verified`; label the rest as unverified.
3. Run `python3 tools/render.py epNN` to regenerate the files under `episodes/epNN/`
   (do not hand-write them):
   - `subtitles.md`: shot id, duration, subtitle, inner voice (italic marked), month label
     changes, in order.
   - `seedream-prompts.md`: one prompt per shot, id first, with the shared style prefix
     from `series/style.md` so the heroine stays consistent.
4. Self-audit per CLAUDE.md. Set `status: derived`. Show the title, description and
   hashtags as copy-paste code blocks (title, description, hashtags each in its own block),
   stop.
