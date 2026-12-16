# Layout reference

All measurements come from the EP01 cover and end card the user approved, and were checked against them pixel by pixel. Change them only when the user asks; the values live in `scripts/render.js`.

## Fonts and colours

- Playfair Display (regular and italic, variable weight) for titles and on-screen text; Satoshi 400/500 for labels, subtitles and the end-card line. Both are the bondary.ai site fonts and are in `assets/fonts/`.
- Series label: Satoshi 500, letter-spacing 0.29em, `#ce6c8e`.
- Title line 1: Playfair 500, `#1e293b` (dark slate).
- Title line 2: Playfair italic 400, pink gradient `#f08fb1 → #f7adc6 → #ee8db0` left to right.
- On video, the title is white with a lighter pink gradient (`#ff9dbd → #ffc6d9 → #ff99ba`) and a soft dark shadow, since it sits on the picture.
- Logo: `assets/bondary-logo.png` (lavender). The PNG has transparent margins; `render.js` offsets it so the visible logo is 196 px wide and centred.

## Cover, 1080x1920

| Element | Position |
|---|---|
| "BONDARY ORIGINALS" | Satoshi 500, 27 px, letter-spacing 0.352em, white, top 64 |
| Picture | full bleed; fades into the pearl-pink block between y 1180 and 1390 |
| Series label | 29 px, top 1368 |
| Title line 1 / 2 | 90 px, tops 1409 / 1504 |
| Logo | 196 px wide, top 1699 |

The pearl-pink block runs from `#fef5f8` to `#fbeff5`. `top_scrim` adds a brown-black gradient over the top 260 px so the white top line reads on bright pictures.

## End card, 1080x1920

`assets/end_card_template.png` is the EP01 end card with its episode label and title removed (background, hearts, logo, divider kept). Its bottom line reads "follow for more stories of love and its uncertainties" (Satoshi 400, 34.6 px, `#6a7182`, ink from y 1452), replacing EP01's "follow for more thoughts on love and dating" (Jackie, 2026-12-15). `assets/end_card_blank.png` is the same card with that line painted out (rows 1426 to 1506 interpolated); `render.js` uses it whenever `episode.json` sets a different `cta` and draws the line as text at top 1446. The new text goes on at: series label 29 px at top 1073, title 76 px at tops 1124 and 1206. In the video it shows for 1 s after the last shot, fading in over 0.2 s.

## Text on the video (designed on a 720x1280 canvas, scaled to the video's size)

| Element | Specification |
|---|---|
| Opening title | label 19 px at top 672, title 56 px at tops 692 / 754; visible from frame 1, fades out from 2.1 to 2.6 s. Placed above the subtitle line so the first spoken line can appear under it. |
| On-screen text | Playfair 500, 40 px, white, top 214, soft dark shadow; fades in 0.25 s, out 0.45 s, about 2.4 s in all. Text that starts at 0 s leaves with the title. |
| Subtitles | Satoshi 500, 35 px, white, max width 540 px, balanced line breaks, bottom edge at y 945; 3 px dark stroke plus a layered dark shadow. Inner voice in italics. |
| Subtitle tag | Satoshi 500, 16 px, upper case, letter-spacing 0.22em, white at 92%, 2 px dark stroke, same shadow, 7 px above the subtitle; the subtitle's bottom edge stays at 945. Used for `Name · voice message` and `Name · video message` (EP03). |
| Dissolve | the previous clip's last frame over the next clip's first frames, fading out over 0.25 s |
