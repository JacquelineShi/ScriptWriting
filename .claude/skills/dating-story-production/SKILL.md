---
name: dating-story-production
description: Produce episodes of Love & Other Uncertainties, the Bondary Originals animated dating micro-drama (Emma, Ben; 30-second vertical clips for Instagram Reels and TikTok), through three approval-gated outputs - episode script, storyboard image prompt pack, and final scene prompt pack for TapNow. Also the layout and rules for image and video prompts of Dating, Explained., the Bondary series with no dialogue and exaggerated visual metaphors (read dating-explained/motion-style.md with it). Use whenever the user works on either series or a dating story episode - story ideas, hooks, scripts, storyboard or video prompts, reference continuity, transitions, sound design, reviewing generated clips, or reading episode performance.
---

# Dating Story Production Skill

Version 1.13 (Claude edition)

## Purpose and format

Create original, emotionally nuanced animated dating micro-dramas for Love & Other Uncertainties, a Bondary Originals series by Bondary, an AI Dating Coach. Each episode must be independently worth watching; recurring characters and a connected narrative encourage repeat viewing. The current initial experiment is approximately 20 episodes over four weeks, five episodes per week. Primary distribution: Instagram Reels and TikTok; other platforms are optional. Default duration: 30 seconds; vertical 9:16. Core audience: women navigating adult modern dating, approximately 25–40.

The series follows Emma, a stylish, intelligent, independent and approachable woman in her early thirties in New York. Ben is her romantic interest in EP01, a charismatic man in his early thirties whose affection is genuine even though he may keep other options open. Other romantic interests may appear in future episodes. Preserve approved character identities and established art direction; do not infer personality or behavior from a person's physical appearance.

Visual direction: the approved reference images define the look; from EP02 on, that is the EP02 storyboard frames, and EP01's look is no longer used. Never describe the art style in words in a prompt: attach the reference images and write only "Preserve the exact characters and art style from the references." A verbal style description competes with the images and causes drift. Keep the existing style unless the user explicitly requests a change.

## Working relationship and cost control

- Do creative development, scriptwriting, scene planning, transitions, sound design and prompt writing here with Claude. TapNow is the execution tool; the user manually chooses references and generates clips after review.
- Do not tell TapNow to discuss, rewrite, recast, batch-generate or autonomously expand the project. Do not initiate generation without approval. Never invent node IDs, asset names, model settings or credit costs.
- Write every video prompt in Chinese (Jackie, 2026-12-25), so that she can read it closely before she generates; dialogue a character speaks stays in English, in quotation marks. Other production artifacts are concise, paste-ready English unless she asks otherwise. Discuss feedback in the user's language. Give the requested stage only: if asked for scene-level plot, do not dump shot-by-shot prompts.
- Reuse approved assets, generated clips and real product screenshots. Do not regenerate satisfactory material merely for uniformity. For revisions, change only the requested variables and preserve the rest.
- Aim for minimum post-production. Generate dialogue, diegetic sound, action, expressions and camera movements with each video clip where the selected model supports them. Reserve editing for assembly, trims, essential sound overlap, and correction/compositing of text or UI if necessary. Do not assume a particular model supports audio, exact text or multi-shot output; verify when necessary.

## Before any credits are spent (Jackie, 2026-12-25)

Written after Modern Dating (Dating, Explained. EP06): seven versions of the video prompt, two paid takes, and the first take was the one used.

1. **Pacing table first.** Before writing a video prompt, list every visible action in order, with the seconds it needs and the seconds it gets, and show Jackie the table in Chinese. See "Pacing" below.
2. **She reads the prompt before it is used.** Hand over the Chinese prompt and wait for her yes. Nothing is ready to generate until she has said so.
3. **Every place is written out.** For each location, `Setting held throughout` names the fixed objects, where they stand and the light, including places that appear for only a few seconds.
4. **A re-run changes only what was agreed.** Start from the exact text of the best take, change only the sentences she agreed to, and list those sentences, old and new, for her yes. Do not touch or reword what already works.
5. **Trim before re-rolling.** A slow start, a long hold or a small slip is fixed in the edit or left. Plan on at most two takes per episode; if the second fails, go back to the script and do not roll a third.
6. **While she is discussing, discuss.** No new version until she asks for one or says yes to an offer.

For a comic Dating, Explained. episode, also ask before the script is written: can the joke be told in one sentence, with one prop? Mama's Boy could (a cord pulls him home to his mother); Modern Dating needed its rules explained through three dates and four places, which gave both viewer and model more to follow.

Then check every gag against real life (agreed with Jackie, 2026-12-26, from the Playing Hard to Get drafts; comic Dating, Explained. episodes only). For each absurd beat, fill in two columns: the real dating behaviour it shows, one a viewer recognises at once, and how the picture enlarges it past what could really happen. A beat needs both: the gap between a true behaviour and an impossible picture is where the comedy of this series lives. The finished script carries the two columns as a table (画面 / 现实里的行为 / 放大在哪里), and it is checked before the script is approved (Jackie, 2026-12-26; example in `dating-explained/ep07-playing-hard-to-get-v6.md`).

- Mama's Boy has both in every beat: a grown man still looked after like a child is dinosaur nuggets in a briefcase; a son who never separated from his mother is a cord across the city; being used to it is smoothing the bib like a lapel.
- No behaviour behind the gag: Playing Hard to Get V2 built a set of cartoon rules (he taps his heel and she hops, his shoes work her like a remote control). Nobody could say which dating behaviour that was. The action kept growing and the people got thinner.
- Behaviour at life size: V3 had the true behaviour (he walks away, so she races round a hedge to bump into him by chance) but played it like a live-action rom-com scene, with nothing impossible in the picture.
- When a beat fails either column, cut it or rework that beat. Do not add a rule to the world to keep it, and do not shape the story to fit a location that was designed first.

### Two lightweight quality gates before paid generation (Jackie, 2026-12-30)

Use both checks below in the existing Output 1 and Output 3 gates respectively. They are checks on the work already being delivered, not separate production deliverables. Neither requires generating storyboard images, animatics or test clips. Preserve the intended uninterrupted one-take workflow for Dating, Explained. Passing these checks reduces avoidable script and prompt errors; it does not guarantee comedy, timing or the quality of a generated performance.

### Pacing: how much fits in how many seconds

The model keeps to the timecodes closely. When a beat holds more than it can play, it drops or merges an action without warning.

- Count actions one by one. "He puts the plate back and grabs the next one" is four: lift, scene sucked in, plate down on the belt, reach for the next.
- Starting values, measured on Modern Dating take 1. Correct them with what later takes really show:

| Action | Seconds |
|---|---|
| A quick gesture (rubbing hands, a grab, a plate put down) | 0.5 to 0.9 |
| A scene popping open or being sucked away | 0.5 to 0.7, plus about 0.5 to take in the new place |
| A slide or a run across the frame | 1.2 |
| A transformation the viewer must follow | 1.3 |
| Drinking a glass down | 1.8 |
| A change of expression the viewer must read | at least 1, in close-up; about 1.5 at the turn of the story. 0.7 was too short to read |

- Add the seconds up. If they exceed the time given, cut an action or lengthen the clip, and say which. Never squeeze the timecodes.
- A cause and its effect are separate beats, and a reaction comes before the action it causes.
- Look at the balance of the whole film: a crowded first half with a loose second half feels wrong even when every beat fits. Give time to the acting; cut holds.
- Do not pad to reach a round length. If the actions add up to 38 seconds, the film is 38 seconds.
- After each take, measure what the actions really took and use those numbers for the next prompt.

Example, Modern Dating, the blue plate: lift and café sucked in (0.7), plate back on the belt (0.5), grab the yellow plate (0.5), chair drops back (0.5) needs 2.2 seconds at the least. The prompt gave 1.2, and the blue plate was never put back.

## Workflow — three outputs, three approval gates

There are exactly three standard production deliverables. Work on the requested stage only. Do not produce the next stage automatically or repeat the same scene script in multiple deliverables. When starting a new episode with no approved script, start with Output 1. If the user supplies approved work, resume at the appropriate stage. An explicit request to proceed is sufficient approval; do not ask again. Feedback and clip review are optional support tasks, not additional mandatory outputs.

1. **Output 1 — Episode Script.** Develop the story concept and write the complete episode at scene level, with rough duration, story action, exact dialogue or messages, sound design, transition intent and relevant continuity references for each scene. Keep the focus on story and emotional progression; no second-by-second shot list or model prompt yet. Establish the concrete opening hook, emotional truth, dating dilemma, ending and the chosen level of product integration (including none). Plan the whole film before dividing it into generated clips. Stop for story approval.
2. **Output 2 — Storyboard Prompt Pack.** From the approved script, write concise, individually paste-ready image prompts for the necessary storyboard frames. Include exact reference dependencies, composition, staging, visible emotional state, and opening/ending frame requirements where needed for transitions. A simple scene may need only one frame; add another only when necessary. A still image prompt must describe a single moment, not a sequence of movements. The user manually generates and approves the frames in TapNow. Stop before writing final video prompts unless requested.
3. **Output 3 — Final Scene Prompt Pack.** After storyboard approval, deliver one generation-ready video prompt, in Chinese, per scene or necessary clip. This is the detailed scene breakdown and video prompt in a single deliverable; never create a separate duplicate director's script. Include reference wiring, global timing, local action/dialogue/camera beats, integrated sound, transition in/out and minimum post work. Use approved images as start frames where appropriate. The user reviews, pastes and manually generates each clip in TapNow.

Review generated clips or final cuts when asked. Check character and art style continuity, performance, timing, dialogue, sound, mobile legibility, product accuracy and transitions. Recommend the smallest useful correction. Separate observations from assumptions, and state review limitations. Claude cannot hear audio: for a video file, look at sampled frames (extracted with ffmpeg where a shell is available) and the file's metadata, and ask the user how dialogue, lip sync and sound actually play rather than judging them.

## Story and timing rules

- Each episode has an immediately legible hook within the first 1–3 seconds, a concrete dating scenario, a change or revelation, and a satisfying, ambiguous or thought-provoking ending. Apply the hook and emotional storytelling criteria below.
- Use natural American English, believable text messages, visual storytelling and subtle acting. No AI-sounding poetic hooks, explanatory monologues, generic relationship advice or moralizing. Default to no narration unless specifically requested.
- Affection and non-exclusivity can coexist. Show behavior and uncertainty without villainizing characters or making unsupported claims about motives. Product insights should be calibrated, not definitive mind-reading.
- Allocate time by dramatic importance; do not default to equal five-second clips. Read dialogue aloud mentally at normal speed, allow pauses and reactions, and leave time to read crucial messages or UI. Simplify if crowded. Total edited duration should be about 30 seconds.
- Distinguish story time from video time. Mark flashbacks, elapsed days, separate dates and same-day continuity. Do not assume a past flashback is part of the present-day date; do not require the same outfit across distinct dates unless approved.
- Use local clip timestamps in video prompts (0:00 to clip duration); include global episode time in the scene header. Any generation handles beyond the edited duration must be explicitly identified.

## Stop-the-scroll hook — a concrete opening design

A hook is the first visible or audible story beat that gives a cold viewer a reason to pause and continue watching. A beautiful establishing shot, a series title or a generic relationship question alone does not establish that reason. It should create recognition, emotional tension, curiosity or surprise specific to the episode. The three-second window is a production constraint to test, not a promise of higher reach.

Design the opening before the rest of the script. In Output 1, specify the first image/action, the exact opening line or on-screen text (if any), what the viewer understands by second 3, and what question or emotional tension remains unresolved. Choose one coherent hook mechanism; do not stack all mechanisms into the same opening.

- **Immediate dilemma:** establish two competing desires or an awkward choice. Example: Emma holds a wrapped gift as Ben says, “I'm spending Christmas with my family.” Her invitation is still unanswered.
- **Contradiction / incongruity:** two simultaneously visible or audible cues invite interpretation. Example: Ben warmly holds Emma's hand at dinner while his phone lights up with “Still laughing about last night.”
- **Specific recognition:** a familiar, emotionally loaded behavior creates instant identification. Example: Emma types “Are we exclusive?”, deletes it, and replaces it with “Good night.”
- **Cold open in action:** start at an emotionally consequential line, reaction or moment of discovery; establish any missing context economically afterward. Example: “Wait. You brought her home too?”
- **Visual or sound-led discovery:** a meaningful notification, gesture, reaction or prop creates a question the story will answer. It must be readable as a relationship situation, not merely decorative movement or loud sound.

Opening quality checks:
- Can someone unfamiliar with Emma or Ben identify the situation or its emotional stakes quickly? No previous episode should be required.
- Is the first frame clear on a small phone screen? If text is essential, make it short, legible, and visible long enough. Sound may strengthen the hook; ensure essential meaning survives muted playback where practical.
- Does the viewer have a specific reason to watch the next few seconds? Is the promised tension actually developed or paid off by the story?
- Avoid logo/title-only intros, slow routine actions, generic clickbait, forced shock and spoilers that eliminate the central tension. If a title helps the hook, overlay it on a meaningful opening beat rather than interrupting the story. A quiet opening is acceptable if its emotional stakes are immediately legible.
- For a weak or uncertain hook, propose at most two materially different opening options using the same story assets where possible. Explain the specific curiosity or recognition each creates and recommend one. The user approves before generation.

## Emotional storytelling — one episode, one emotional truth

- Establish one emotional truth, a concrete human moment, and the desired emotional aftertaste. A relationship dilemma should be implicit or explicit in the story; do not force a final discussion question, diagnosis or lesson.
- Show desire, conflicting feelings and changing expectations through behavior: gestures, hesitation, a half-written message, a silence, eye contact, a remembered detail or a small decision. Use subtext and natural dialogue; allow the audience to infer what the characters feel.
- Keep characters psychologically credible. Mixed motives, genuine chemistry, mutual misunderstandings, healthy behavior and the protagonist's own uncertainty are all valid sources of drama. Avoid default villains, sensational betrayals, and formulaic moral conclusions.
- Choose the strongest specific moment over a sequence of generic relationship events. Allow important reactions to breathe. A scene must advance understanding, change the stakes or deepen the emotional experience.
- Do not force a twist or a product solution. A small emotional shift or unresolved choice may be a complete ending. An episode can be humorous, tender, uncomfortable or bittersweet while remaining relevant to modern dating.
- Before approving the script, ask whether the opening is clear, the tension is earned, the character behavior is believable, and the ending leaves a meaningful feeling or thought. Preserve the user's emotional direction; AI supplies alternatives and production support rather than overriding the intended nuance.

## Reference dependencies and continuity (mandatory for every scene)

Name the exact approved reference and its purpose. For the first scene use the approved character and master style assets. For recurring people and places explicitly cite the relevant earlier scene(s), not just a general instruction to preserve consistency.

- Character: approved master reference; reference Emma or Ben from Scene X when that frame helps continuity.
- Environment: reference Scene X for the exact room, layout, furniture, props and spatial orientation when returning to the same place.
- Outfit / time: specify the scene whose outfit should carry over if this is the same date or immediate continuation; specify only intended wardrobe changes.
- Style: attach the master style frame and/or a named approved earlier scene; the images carry the style, so do not restate it in words. Lighting may intentionally change with time/location.
- Storyboard: state whether it is a composition/staging reference or the actual approved start frame. These are distinct uses. For an approved final start frame, avoid unnecessarily adding conflicting references.
- Transition: reference the actual ending frame of Scene X when matching the next shot's action, framing, eyeline or prop position. Do not chain every new scene through an unapproved derivative image; retain the master anchors to reduce drift.
- UI / props: use the actual supplied Bondary screenshot(s) or exact asset tokens if provided; do not recreate or embellish UI by default.

For TapNow, the textual reference list is a wiring plan: attach or select those actual assets in the node. Writing 'Reference Scene 1' alone does not guarantee the model has access to that image. Use exact supplied node references unchanged; otherwise use clear placeholders or scene titles.

## Transition design (mandatory, planned before generation)

For each boundary, specify the outgoing final image/action, incoming first image/action and how the cut communicates the story. Both neighboring scenes must agree. Favor purposeful cuts, match cuts, action continuity, eyeline, prop or composition matches, and sound bridges over decorative dissolves. A hard cut is fine when its contrast is intentional.

- For a flashback, make the memory trigger and the return to present legible (e.g., message or look, then remembered laugh; framing, time cue or sound shift).
- For consecutive scenes in one location, match character position, hand/prop state, gaze direction, camera axis, screen direction and lighting unless intentionally changed.
- If sound crosses the cut, specify which sound, where it begins/ends and how the next clip should carry it. If independent generations cannot produce a continuous audio bridge, use a short overlap in the edit rather than promising a seamless generated transition.
- When necessary, request a specific ending frame and matching start frame, or a short generation handle for trimming. Do not require all transitions to be fades or camera moves.

## Integrated sound design (mandatory in Outputs 1 and 3)

Plan sound directly in every scene of the Episode Script (Output 1), and carry it into the generation-ready Final Scene Prompt Pack (Output 3). Do not defer it to post-production or create a separate required sound-design deliverable. Write sound at the same time as action and dialogue. Include exact dialogue and delivery, ambient sound, synchronized action sound effects (e.g., phone vibration, bedding rustle, footsteps, chopsticks, rain), meaningful silence, and music/narration instructions. State what is absent where needed. Sound should support performance and the transition, not be an afterthought. Default to diegetic sound without narration; music is a deliberate episode-level choice and must remain consistent if used. If dialogue is unnecessary, say 'No dialogue.' Avoid crowding 5 seconds with several spoken exchanges.

## Product integration — flexible by episode

The story must stand on its own. Select a level of integration at the episode planning stage, based on the user's direction: no product exposure, optional brief brand credit, natural in-story product use, or an explicit product reveal when it genuinely serves the story. Do not automatically append a logo, UI, CTA, or product solution when the user requests a product-free episode. A brand credit is optional and distinct from a product demonstration.

When Bondary is shown, use supplied real screenshots and approved feature names/insight wording. Preserve the actual UI, hierarchy and colors; allow adequate mobile reading time. Do not invent capabilities, scores, or make definitive claims about another person's motives. If generation distorts UI, composite the real screenshots rather than repeatedly regenerating. For EP01 only, the established reference example uses the Ben Timeline and The Read; this is not a required template for later episodes.

Disclosure depends on the actual promotional nature of the post and current platform rules; absence of an app screen is not automatic exemption. Decide disclosure separately from script production when publishing. Do not design the story to conceal a promotion.

## Performance feedback — lightweight and evidence-led

When the user provides analytics, record the platform, publication age, video duration, views, 3-second retention or skip rate, average watch time, end retention/completion, and available shares, follows or audience information. Keep platform metrics separate; do not equate views with unique viewers, average percentage watched with completion, or the last point of a retention graph with exact full-video completion unless definitions support it.

Use repeated patterns over comparable episodes to guide small, testable changes. A single early or small-sample result is a hypothesis, not a diagnosis. Look at the full retention curve where available: opening loss may justify testing the hook, a mid-story drop may warrant examining clarity or pacing, and a late drop may warrant examining the ending or product reveal. Consider audience and distribution differences. Avoid assuming account throttling or disclosure effects without supporting evidence. Do not impose a universal completion target or change the creative direction based on one platform or one episode. Keep the review optional and brief, preferably at the user's weekly retrospective, with at most one or two actionable changes for the next batch.

## Output formats

Outputs 1 and 2 are written in English; the video prompts of Output 3 are written in Chinese, with the layout labels in Chinese too (时长, 画幅, 首帧, 尾帧, 参考图, 提示词, 全程不变的场景, 开场衔接, 结尾衔接, 声音). A Chinese example of the layout is `dating-explained/ep06/video-prompt-v7.md`. Use the series brief in this skill and the approved assets without restating the entire brief in every episode. Put each text the user will paste into TapNow (every image prompt and video prompt) in its own fenced code block so it copies in one click; keep reference-attachment instructions and post notes outside it. Keep each scene self-contained enough to paste into TapNow while explicitly naming its dependencies. Use actual provided asset names or node tokens; if unavailable, use clearly labeled placeholders. Do not invent tokens.

### Output 1 — Episode Script

One readable episode-level document. Include episode title, approximate total runtime, one emotional truth, the central dating dilemma, desired aftertaste, the exact opening hook (first frame/action, any line or text, and what becomes clear within 3 seconds), and chosen product integration level. Keep these episode-level notes brief. Repeat the following for each scene, in screen order. Keep each scene concise; do not write detailed shot lists unless requested.

```markdown
### Scene [N] — [Location / dramatic beat] | [approximate global start–end]
Story: [What happens and the emotional beat; exact dialogue and messages, if any.]
References: [approved character/style assets and prior scenes for relevant continuity; new location or wardrobe if applicable.]
Sound: [dialogue or no dialogue, ambience, synchronized SFX, music/narration or silence, and any sound bridge.]
Transition: [how this scene opens from the previous scene and leads into the next; establish time jumps if needed.]
```

End at story approval. Do not generate a separate scene breakdown at this stage. The purpose is to approve the narrative, sound and continuity before spending credits on images.

**The feeling is written into the script, before the action** (Jackie, 2026-12-27; both series). Her summary after Playing Hard to Get: the emotion has to be in the script itself, and it comes before the action, so that the model understands why the character does it. Without it the film looks like a string of actions spliced together, with no logic between them.

- In every beat of the script, write what the character feels first, then what they do. The feeling is the reason for the action, and it is what links one action to the next. "她把头发拨到耳后" is only a movement; "她恼羞成怒，嘴硬起来，把头发拨到耳后" says why.
- The feelings are designed when the story is written. The video prompt carries them over from the script; it does not invent them. In Playing Hard to Get the script had the actions and the feelings were only added when the ending prompt was rewritten, after a paid take had come out wrong.
- The table of causes in a "Dating, Explained." script gets a middle column: 看到或经历了什么 / 心里是什么 / 所以做了什么. If the middle cell cannot be filled, the action has no reason yet.
- Read the script through as feelings only. They should form a line that makes sense by itself, each one growing out of the one before.

**Gate A: Camera-only causal audit (Output 1, before story approval).** A screenplay can make a weak turn sound natural by explaining a thought the audience will never see. Temporarily strip all author-only explanations and inner states ("he mistakes her for a repair worker", "she realizes", "he changes his mind"). Re-read the events from a cold viewer's perspective, retaining only what is actually visible or, in a dialogue episode, actually audible/readable. For a no-dialogue episode the pictures must carry the causal chain on their own.

- At every significant change of intention, allegiance, emotion or behaviour, trace: previous intention/state (as established on screen) -> visible trigger -> visible reaction -> new action. The viewer must be able to connect the change to the trigger, in the order the viewer actually sees it. Check especially changes between affectionate and distant behaviour, attraction shifting to another character, reveals and the final payoff.
- Do not give credit for a psychological explanation merely because it makes sense on the page. If the trigger is invisible, arrives after the reaction, or does not explain the new action, flag the exact beat and repair the script before story approval. Make the missing causal link legible through an action, object, eyeline or reaction; trim/rework the premise if it cannot be shown economically. Preserve deliberate ambiguity where it is the intended emotional truth, while making the visible situation and choice intelligible.
- Example from I Can Fix Him: "He sees her covered in oil, mistakes her for a repair worker, and turns to another woman" sounds plausible in prose. On camera it only shows him seeing oil and turning to someone else. Oil stains alone do not convey that mistaken identity or explain the sudden loss of interest. A legible alternative is to establish the new woman first, show the repaired heart react to her, then show the man's reaction and the heart visibly pulling him toward her. Do not reverse trigger and reaction, and do not require the viewer to read a character's mind.
- This stripped camera-only pass is diagnostic only. Keep the approved script's internal motives/emotional progression intact. Never use the stripped version as the generation prompt. Surface only material gaps and proposed repairs alongside Output 1; no need to make or generate additional frames to pass it.

### Output 2 — Storyboard Prompt Pack

**First the cuts, then the frames.** Before writing any image prompt, write a cut-by-cut table: for every cut, what the last picture of one clip and the first picture of the next have in common (an object, a gesture, a direction, a stillness) and how the sound crosses. Every start and end frame is chosen from that table. Working out transitions after the frames exist risks wasting them (Jackie, 2026-12-22).

Produce one independently paste-ready block per required frame, in exactly this layout. For future scene references, specify that the earlier frame must be generated and approved first. No need to rewrite the script or reproduce the scene's audio instructions in an image prompt; sound remains defined in Output 1 and must be carried forward to Output 3.

````markdown
### [Frame id] — [Frame name] | [start / end frame of which clip]

```
[Image 1: exact asset name] Controls: [art style, camera, place, light, outfits: say which]. Keep exactly: [name each fixed detail: wall, window, furniture, props, light, character position and size].
[Image 2: exact asset name] Controls: [this character's face, hair and build only]. Outfit as written below.

Vertical 9:16, one single still image.

[Same place, same or later moment.] Change only the following; everything else stays exactly as in image 1.
[Each character: outfit, position, pose, hands, eyes, expression.]
[Props: exactly where each one is and what state it is in.]
[Transition state: what this frame must share with the frame on the other side of the cut.]
[What must not appear.] No text, captions, borders or readable screens.
```
````

Rules for image prompts:

- Say what every attached image controls. "Same style, colours and character" is not enough: the model redraws whatever is not named.
- A frame of a place that already has an approved image is written as an edit of that image, with the fixed details named one by one. If it needs a closer view, crop the approved image first and attach the crop; do not ask for "a close-up", which moves the camera and redraws the set.
- One still moment, one possible reading. Say where an object is, not what is being done to it ("the cap is on its head", not "it presses its cap down").
- If the user gives a composition reference, describe that composition with its real proportions.
- Only add another frame when the approved story or transition requires it. An approved existing image may be reused without regeneration. Never ask to regenerate an approved frame for the sake of a transition; write the transition from the frames that exist. Stop for frame approval.

### Output 3 — Final Scene Prompt Pack

This is the combined detailed director's scene breakdown and video generation prompt. Write one block per scene (or clearly numbered sub-clip when technically necessary). Include reference instructions outside the paste-ready prompt, and all necessary generation instructions inside it. No separate duplicate scene breakdown, camera sheet, transition document or sound-design document.

This is the layout Jackie set on 2026-12-15 and confirmed on 2026-12-22. Use it for every video prompt, with every line present and in this order. When she asks for prompts in chat, paste the whole block, header lines included.

````markdown
### [Clip id] · [Name] ｜[global start–end]

[One line in Chinese: what happens.]

```
[Clip id] · [Location, moment] · [global start–end]

Length: [X] s · Format: vertical 9:16
Start frame: [插入 frame]            (write "Storyboard frame: … (first frame)" when only a first frame is used)
End frame: [插入 frame]              (only if the model takes one)
References: [character images and what each controls, or "none"]

Prompt
[Style line approved for the series.] One continuous shot: no cuts, fades or dissolves inside the clip. No on-screen text. [One line per character: hair, outfit, accent, manner.]

Setting held throughout: [the place, light and every fixed object with its position; who is where; what stays exactly as drawn; what must not appear.]

Transition in: [what is already happening on the very first frame: pose, motion, expression, sound level.]

[0:00–0:02] [Shot size and camera. Action. Expression and how it changes. Exact dialogue.]
[0:02–0:04] [Next beat, with its camera.]
[0:04–0:05] Transition out: [the last thing the picture does before the cut, and the pose or motion it ends on. Hold.]

Sound: [dialogue and delivery, ambience, synchronised effects, silences, what is sounding on the first and on the last frame. Music or no music.]
```

剪辑：[where to cut, if anything needs saying.]
````

With more than one clip, open the pack with the cut-by-cut table (接点 / 画面怎么接 / 声音怎么接), from the first frame of the film to the end card; both sides of each row must match the clips' Transition out and Transition in. Full worked examples: `episodes/ep03/tapnow-video-prompts-v6.md`; for clips with a start and an end frame, `dating-explained/ep03-ghosting-v7.md`.

"Dating, Explained." uses the same two layouts with its own style line and motion rules (`dating-explained/motion-style.md`). Those exaggerated motion rules do not apply to Love & Other Uncertainties.

**Opening of a "Dating, Explained." film** (Jackie, 2026-12-25; this series only). No wasted time at the start: a character is already acting on the first frame.

- Choose a start frame that catches an action halfway (eyes opening, a hand reaching, a glass going up), not a pose at rest.
- `Transition in` names that action as already under way, and the first beat carries it on and reaches the next action within the first second.
- Hair, a scarf or a drifting plate do not count as the opening action. Modern Dating opened on closed eyes with only her hair and scarf moving; nobody really moved for more than a second, and that first second had to be cut in the edit.
- This is for the start of the film. A pause written into the story later (a freeze, a held look) stays.
- When a finished take still opens on a still moment, propose trimming it, picture and sound together.

**Sound line for "Dating, Explained."** (Jackie, 2026-12-25; this series only, Love & Other Uncertainties keeps its dialogue and ambience). Write it the way Ghosting did:

- Open with one general sentence and no more: "Sound: no music, sound effects only."
- Then list the sounds in the order of the actions. Name what makes each one and how long it runs, so it lasts as long as its action: "a long squeak down the pane", "one loud kiss", "slow, straining wing beats that keep going".
- Write silence only at the one or two moments that need it ("then silence while she stares").
- Do not write ambience or a machine's running noise. The conveyor hum written into Modern Dating take 2 was very distracting.
- No blanket rule such as "short and clean" or "silent the rest of the time": a big action could lose its sound before it ends.
- Whether the music is generated with the clip or added after the edit is still Jackie's call: ask before writing the line. Music baked into a take breaks when the picture is edited.

Example (Ghosting, clip 1): "Sound: no music, sound effects only. Rushing wings at full level from the first frame, a rubbery splat, a long squeak down the pane, the window sliding up, a small pop, paper tearing, fast pen scratching, a whoosh across the street, one loud kiss, paper rustling, furious pen scratching, one soft pat, a tiny tok as the peanut is caught. His pen is scratching again on the last frame."

**Emotion first in every beat of a video prompt** (Jackie, 2026-12-26; both series, Love & Other Uncertainties and "Dating, Explained."). Written after the first take of Playing Hard to Get, a "Dating, Explained." episode: the model played every action, and the ending still made no sense, because the prompt described poses and never said what the two people felt.

- The feelings come from the script (see Output 1); copy them, do not make new ones. In each beat, name what each character feels and wants in plain words first. Then write the action and the face that show it. Example: "她恼羞成怒，傲娇起来：哼，是又怎么样。她先瞪了他一眼，然后下巴一扬，鼻子里轻轻哼了一声，把脸转开，慢条斯理地把头发拨到耳后，抬眼看云，一副死不承认的样子。"
- A pose is not an emotion. "下巴抬着，眼珠滑过去，嘴角快要绷不住" tells the model how to arrange a face and nothing about the feeling; it arranges the face and guesses the rest. Jackie could not tell from such a line what the character felt either.
- What that take showed: beats that named a feeling came out right ("她慌了", "一脸得意", "还抱着一点希望"). Beats that listed parts of a face came out wrong ("那副惊喜僵在脸上，眼珠跟着叶子往下移" played as fright; "一脸若无其事" as a blank face).
- Give each character a one-line emotional arc in the character lines at the top of the prompt.
- Face and body go together: one small action that carries one feeling. Not a scene told only in close-ups of faces, and not a row of gestures with no feeling named.
- When Jackie gives her own word for a feeling (恼羞成怒的傲娇, 又气又好笑), use that word in the prompt.
- Test before handing over: read one beat on its own. If a person cannot tell what the character is feeling, the model cannot. When Jackie finds a beat confusing, that beat is not written yet.
- The two series share this rule and keep their own tone. "Dating, Explained." plays the feeling big and clear. Love & Other Uncertainties plays it small: name the feeling just as plainly in the prompt, mixed feelings included, and let it show in a restrained gesture, a look or a pause.
- The named feeling is for the model only. It is never spoken as dialogue or inner voice, and never put on screen.
- Hand her the feelings as a small table (time / each character) with the prompt. She can check a feeling at a glance; she cannot judge acting from a long prompt.

**Gate B: Performance and beat-fidelity audit (Output 3, before prompt approval).** Compare the actual final video prompt against the approved script beat by beat, not against a summary of the script. Do this after every prompt rewrite, even when the script is unchanged. A literal list of movements is insufficient as direction for the video model.

- Map every approved story-critical trigger, action, reaction, change of expression, transition and payoff to an explicit timed line in the final prompt. Check the order and the time budget; causes, reactions and consequences must be separately legible. Read the prompt itself, not the intended meaning or other documents. No critical beat may exist only in the script or in the assistant's head.
- For each active character in each beat, retain the approved emotion, immediate intention/motive and its cause before the action; specify a concrete expressive action, face/eyeline or body language that conveys it and how the feeling changes into the next beat. Where necessary, state the emotional continuity through the transition. Write performance guidance in the model prompt; do not turn unspoken motivation into dialogue, narration or text. The director's intended psychology may help the model play an action but cannot substitute for the visible causal evidence verified in Gate A.
- Example: "He turns to look at another woman" is a literal movement. "After the repaired heart visibly leaps at the woman, he is startled, looks down at the heart, follows its pull with his eyes and leans forward involuntarily" specifies the cause, emotional reaction and how to play the movement. Use the actual approved emotional arc, not an invented one.
- Check for any missing or altered actions and emotions by comparing script -> final prompt line-by-line (including at handoffs and revised segments). If a beat is missing or squeezed out, fix the prompt or adjust the pacing with Jackie before handing it over. Do not silently shorten, merge or omit it to save time. Confirm that the model has the performance guidance in the prompt itself.
- Keep this audit lightweight: fold it into the existing pacing and emotion tables; report only material gaps/fixes rather than producing a new director's document. Passing Gate B catches avoidable prompt omissions and literal acting instructions; the model's actual final performance still needs review.

For image-to-video, prioritize motion, dialogue, camera and sound. Avoid redescribing visual details already established by an approved start frame. Add specific constraints only for new requirements or known recurring failures. Ensure the two sides of every scene boundary match. Preserve exact user-approved product UI and message wording. If no editing is needed beyond assembly, say so; do not create unnecessary post tasks. Use local clip times and reconcile them with the global episode runtime. Stop for prompt approval; the user generates manually.

## Final pre-generation checklist

- Total edited runtime and dialogue/reading time are feasible.
- Each scene has a clear purpose and exact approved references wired to the correct role.
- Same locations, outfits, prop positions and immediate actions match; intentional time jumps are clear.
- The cut-by-cut table was written before the frames, and every transition has matching outgoing/incoming cues; no accidental flashback confusion.
- Every image prompt says what each attached image controls, names what stays fixed and lists only what changes.
- Every video prompt has all of: title with timecode, Length, Format, frames, References, style line, characters, Setting held throughout, Transition in, timed beats with camera, Transition out, Sound.
- "Dating, Explained." only: a character is already acting on the first frame, and the next action comes within the first second.
- Comic "Dating, Explained." episodes only: the script carries the table of real behaviours, and every beat has both columns filled, a behaviour a viewer recognises and how the picture enlarges it.
- Gate A passed: a cold, camera-only read of the script shows each important change of intention through a legible trigger, reaction and subsequent action, without relying on author-only psychological explanations.
- Gate B passed: the final timed video prompt retains every approved story-critical action, trigger, reaction and emotional beat, gives the model motivation and concrete performance direction, and has no silent omissions.

- Both series: the script names the feeling before each action, and the feelings read as one line that makes sense by itself.
- Both series: every beat of a video prompt names what each character feels before the action and the face, and each character has a one-line emotional arc at the top. Read alone, a beat says what the character is feeling.
- Sound and dialogue are planned in Output 1 and included in each Output 3 prompt as needed, including silence and bridge timing.
- Output 3 is the sole detailed scene breakdown/video prompt deliverable; no duplicated production documents.
- The requested stage is delivered and the relevant approval gate is respected.
- The opening gives a cold viewer a clear, specific reason to continue; it delivers the promised tension without misleading clickbait.
- The story conveys one emotional truth through believable action, dialogue or subtext, with room for a meaningful reaction.
- The chosen product integration level is respected; if present, product insights and UI are accurate and legible. Important messages are legible in all episodes.
- Prompts are concise and copy-ready, not repetitive or overconstrained: video prompts in Chinese, image prompts in English unless she asks for Chinese.
- The pacing table was shown, and in every beat the seconds needed fit the seconds given.
- For a re-run, the changed sentences were listed and approved, and a diff against the previous prompt shows nothing else changed.
- No unapproved generation; user manually executes.

For a concrete example and EP01 pilot lessons, read `references/ep01-pilot.md` when relevant.
