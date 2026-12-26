# Video specifics of the 8 steps

The steps themselves are in `lyra-workflow-steps`. This file adds what is specific to a video.

## Step 1: the quiz for a video

When the user gives a task for a video, run the three rounds of `../lyra-workflow-steps/references/quiz.md`: the idea, the script, production. The intake quiz covers the inputs in `video-ads.md` → Inputs and defaults; the defaults are its recommended options.

- **Options for the questions** (1–3 belong to round 1; the hook, story, product moment, tone, 8 and 8b to round 2; 4–7, 9 and 10 to round 3):
  1. **Idea:** 2–3 short concept options built on different pains or angles (one line each, the hook in quotes) + "my own idea".
  2. **Format:** person talking to camera (UGC) · a short story with scenes · animated / 3D · app screens in motion · POV.
  3. **Who is on screen:** 2–3 personas from the audience (age, vibe, place) · no person. Whatever is picked, two different characters A and B are made from it (`../lyra-workflow-steps/references/two-people.md`).
  4. **Length and placement:** always asked, unless the user already gave the length. Read the idea first and recommend the length it needs, with one line why; the card's options sit around that number. 15 to 30 s is a common length, not a rule. Short dramas and song ads often run over 60 s, and that is normal: never push for a shorter cut.
  5. **Voice:** the person speaks on camera · voiceover · music and text only; language.
  6. **Music:** 2–3 moods that fit the idea · no music.
  7. **App screens (always asked when the ad shows the app):** I find them on the official store page and site (recommended) · you send your own (screenshots or a screen recording) · use the ones already in Lyra (only when the brand has uploads) · no app screen in this ad. Never take them silently.
  8. **CTA / offer:** the Brand Kit's offer · a plain "Download" · other. The CTA sits inside the video, before the ending (`../lyra-ad-standard/references/cta.md`).
  8b. **Ending:** the standard end card (recommended) · native, ending on the person (CTA in the speech + the app icon as a small panel in the last 2 s) · both, for an A/B (`../lyra-ad-standard/references/end-card.md`).
  9. **Captions:** yes (recommended when someone speaks) · no.
  10. **Model and quality (always asked):** two questions next to each other: the model (Seedance 2.5, recommended for people · Seedance 2.0, recommended for 2D, UI and exact frames · HappyWan · Flux 3 Max, all four every time; Seedance 2.6, MiniMax H3 and Sora 2 named in the question as other options) and the quality (720p recommended · 1080p with its price); each with this plan's price at 720p and 1080p, the time per clip and one line of pros and cons (`models.md` → Model choice).
- **Always in a video quiz**, whatever else is skipped: the idea (1), who is on screen (3), the hook and the story (round 2), the ending (8b), the app screens (7) when the ad shows the app, and model and quality (10).

## Step 2: the plan, a worked example

| # | Node label | Node · model · key settings | Inputs (role) | Stage |
|---|---|---|---|---|
| 1 | Script (note for the user) | user text | — | — |
| 2 | Character A: Mia · 21, student, grey hoodie | image · google/nano-banana-pro · 9:16 · count 1 | — | 1 |
| 2b | Character B: Dana · 34, nurse, platinum bob, navy scrubs | image · google/nano-banana-pro · 9:16 · count 1 | — (switch in for A if picked) | 1 |
| 3 | Screenshot: speaking drill | upload image | — | 1 |
| 4 | Phone shot: speaking drill | image · google/nano-banana-pro · 9:16 | 2, 3 (references) | 1 |
| 5 | VO: full | audio · elevenlabs/v3 · voice | — | 1 |
| 6 | Music | audio · elevenlabs/music · 20 s · instrumental | — | 1 |
| 7 | Ad: 15 s, 3 shots | video · bytedance/seedance-2.5 · 15 s · 720p · 9:16 · audio on (ambience only) | 2, 4 (references) | 2 |
| 8 | Video Editor | video_composer | 7, 5, 6 | 3 |

**One clip by default.** A Seedance 2.5 clip holds up to 30 s and several shots ("cut to"), so one clip with the character and UI as references is the default. Split into separate clips only when: the ad is longer than 30 s · a UI moment needs its own insert (`app-ui.md`) · scenes need different models or exact frames · one shot failed and must be replaced · the user asks. Say in one line of the plan why you split or don't.

Stages: **1** = sources (images, voiceover, music; fast and cheap) · **2** = built on finished images (video, lip-sync) · **3** = assembly (Video Editor / composer).


## Step 4: canvas sections for a video

Its sections for a video ad, in reading order: **Script** (lime) → **Your app** (pink, when there are uploads) → **Cast** (violet) → **Keyframes / phone shots** → **Clips** → **Voiceover and music** (violet) → **Video Editor** (rose); one STEP note above each (`create_note_node`). Create the nodes and the frames in this order.

Connections specific to video: **first / last frame** from a generated image needs that image to have a result first (an uploaded image can be a frame right away): on frame models, say in the plan that the frame link is made right after the image runs, and make it automatically before running the clip. Frames are made at the video's ratio.

## Step 7: run order and report

Run order: sources → images → clips → Video Editor last. A video ad's final is the Video Editor result; clip links only when the user asks. **Show it in the chat:** `show_run_results` for the final render, so the video plays right in the chat, then the links. The same after the characters and keyframes (each stage with images is shown in the chat). Timing: images about 1 min, a Seedance clip 3 to 8 min, a Video Editor render 1 to 3 min.

Report:
> Parla · video ad · "café": done. Video: {video url} · Workflow: https://app.lyra.splitmetrics.com/workflows/{uuid}. Spent {x} credits · balance {X}. Canvas: STEP 1 Script → STEP 2 Cast → STEP 3 Keyframes → STEP 4 Clips → STEP 5 Voiceover and music → STEP 6 Video Editor. You picked Character A; B stays on the canvas. Open the workflow to edit any prompt and rerun.

