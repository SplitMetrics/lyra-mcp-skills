# Video ads: what's specific

## Description
Creates multi-scene video ads for mobile app paid ads in Lyra, SplitMetrics' node-based creative canvas, leaving a generated, reusable workflow on the canvas.
Use when the user asks for "a 15-second video ad for my app", "a 30 s / 1 minute ad", "a sequence of scenes", "stitch these clips together", or hands over a script or storyboard.
Works from a Lyra brand kit or app details in chat, app screenshots, a script, a reference ad (through the Creative Analysis node), or an existing workflow.
Not for: a UGC creator video (the UGC skill), a hook only (the hook skill), static images (the image skills). Those skills use this skill's rules for scripts, scenes, audio, consistency and de-slop.

## Quality bar
Stops the scroll from the first frame (speech or action within 0.3 s, the hook read by 1.5–3 s), keeps all six blocks of `lyra-ad-standard` (hook, pain, product, proof, CTA, end card), shows only real app features and real screens, reads as one consistent film (same person, place, light), sounds natural (voice not rushed, music without vocals under speech), no AI-slop look, and works with sound off.

## Inputs and defaults
**Required (ask if missing):** the app (brand kit or app card) · what the ad is about or the idea, if the user has one · app screenshots, if the ad shows the app.
**Defaults (the recommended options in the intake quiz; if the quiz is skipped, state them in the plan):** Reels / TikTok · **9:16** (16:9 only if asked) · **length suggested from the idea and asked** (`video-steps.md`, quiz) · English · voiceover on · music on (instrumental, its own music node in the Video Editor; never inside a clip where someone speaks) · **Seedance 2.5** recommended for real people, **Seedance 2.0** for illustration / UI-heavy · **720p** by default (1080p only when the user picks it, with its price) · ask which model and quality the user prefers in the intake quiz, with your recommendation and why · **sound on** at generation (mute in the Video Editor if needed) · Nano Banana Pro for keyframes · 1 result per node.
**Run:** everything after the one yes, in stage order (Step 6).

## Concept
A good concept names one pain the audience recognises, in their words, and shows the app solving it with one real feature, one beat per scene, the CTA inside the video before the end card (`lyra-ad-standard`). It also says **why** it should work: the user is trying to learn what works and why (System Preamble). Write it as the hypothesis + beats:
> Video, 15 s (fictional language app Parla). We believe people who just moved abroad will start a trial because they want to order a coffee without switching to English, told through a relatable café POV where the daily speaking drill works. 0–2 s hook: on-screen "POV: you rehearsed it all morning and still said it in English" (11 words), the barista waiting · 2–4 s she mumbles and points at the menu · 4–8 s on the train she does a 5-minute speaking drill (real screenshot), mouthing the words · 8–11 s the next morning she orders in Portuguese and the barista answers back (proof) · 11–13 s CTA "Try it today, it's free" · 13–15 s the standard end card. Voice: wry, warm. Music: light acoustic, instrumental.

Frameworks, formats and executions to pick a structure from: `lyra-ad-concepts`. Brief, scene fields, timing and montage rules: `brief-and-script.md`.

## Best way to build it
The user's explicit choices override any column. Model choice and price rules: `models.md`.

| If the request has | Best approach (graph) | Models | Why |
|---|---|---|---|
| **Nothing specific (default)**, real people, ≤30 s | character image (+ phone image with the real screenshot if the app is shown) → **one** multi-shot clip ≤30 s with both as **references** → VO + music → Video Editor | seedance-2.5 · nano-banana-pro | fewest nodes, one consistent look; Seedance holds identity from references |
| UGC / creator talking to camera | hand over to the UGC skill; if it runs here: Seedance 2.5 only | seedance-2.5 | Seedance is clearly better at people |
| 60 s or longer than 30 s | full script → two 30 s parts (or split text) with the same character and style references → two clips → Video Editor | seedance-2.5 | no model makes 60 s in one clip |
| Illustration, cartoon, stylized, moving text | keyframe per scene → clip with image as **frame** | seedance-2.0 | holds style; frames keep the picture exact |
| The app's UI on screen | user screenshots → phone image (character + screenshot) → short clip, or UI insert laid over in Video Editor (`app-ui.md`); a screen recording the user has → a layer in the Video Editor, as is | seedance-2.0 (frames) or seedance-2.5 (refs) | models break UI in long busy clips |
| Exact start and end frame | first + last frame per clip | seedance-2.0 | frames keep both pictures exact (not for people talking) |
| Very short product / nature shot | references → one short clip | seedance-2.5 | realism |
| Repeat a movement exactly from a video (the user's own footage) | character image + the motion video | seedance-2.5 (both as references) | carries the movement over closely, not exactly; Kling only if the user asks for it |
| A reference ad to adapt | Upload Video → Creative Analysis → script (written by you from its output) → as default row | as default row | keeps the mechanism, not the identity |
| Many drafts / tight budget | draft model for tries, rerun the winner on the recommended model | seedance-2.0-fast, seedance-2.0-mini | spend on the winner only |

## Prompt rules

| Node | Write | Avoid |
|---|---|---|
| Image (keyframe) | concept in 2–3 words → subject → action → setting → framing → light → color/lens → mood → style → visible details → exclusions in plain words. ≤500 chars. The moment it shows (start of the motion if used as first frame). | abstract adjectives; text; drawing the user's logo or UI |
| Video with a frame | motion only: what moves, camera move, pacing, end state; spoken line in quotes if the model speaks | re-describing the look; on-screen text |
| Action for the whole clip (every video prompt) | something moves until the last second: the action in beats that fill the clip ("she lifts the pot, turns it to the light, looks back at the camera and keeps talking"); the clip's duration set to the action, not longer; after the line ends, a small natural motion (a nod, a breath, a glance, the camera drifting) | a clip longer than its action, which freezes at the end; "holds", "stays still", "freezes", "pauses"; one short action in a 10 s clip |
| Sound line (every clip) | **no music in a clip where someone speaks** (`audio.md`). With speech: "Sound: dialogue and the natural sounds of the scene only (room tone, steps, a door, a cup on the table); no music, no background music, no soundtrack, no score, no song, no humming". Add "background music" to the Avoid line too. Without speech: no music ban needed (music from the generator can be muted in the Video Editor); with a separate voiceover and nobody speaking on camera: "no speech, no voice" | a clip with speech and no sound line (the model adds its own music under the voice) |
| Video with references | who is who first ("[Image1] is the character's face and outfit, [Image2] is the phone screen"), then scene and motion; must-keep identity early | mixing frames and references on Seedance; unassigned references |
| Video without image | full scene as for an image, then the motion | more than one scene per clip unless multi-shot with "cut to" |
| Voiceover | exact words only, one continuous text, numbers as spoken, sized to the video at the right pace, ~1 s shorter than the video | stage directions, labels, brackets; lines longer than the clip |
| Music | genre, era, BPM, instruments, energy curve (hook hit → build → CTA resolve), "instrumental only, no vocals" when anyone speaks, length = video + ~5 s | artist names; vocals under speech; length equal to the ad |

**Prompt length:** one shot 60–150 words (sweet spot 80–120); image-to-video 40–60% shorter; over ~300 words later instructions get ignored. Non-negotiables first.

**The 5 rules that matter most here:** (1) one scene, one main action, one camera move; (2) anchors repeated word for word in every prompt (`consistency.md`); (3) no generated text or UI, ever; (4) style from the brief, phone-real for UGC, no "stunning 8K" adjectives; (5) plan the end frame of every clip.

Full prompt craft (nine blocks, video formula, camera, light, materials, physics, phrase bank, checklist): `prompt-craft.md`.

## Common mistakes (this skill)
| Mistake | Prevention |
|---|---|
| Image connected as first/last frame on Seedance 2.5 (error) | Seedance 2.5 = references only |
| Character's face changes between scenes | Character image first, passed as reference to every scene; same model for all clips |
| UI on the phone garbled or invented | Real screenshots (or the user's screen recording as a layer); phone image + UI insert (`app-ui.md`) |
| 1080p used without the user choosing it | 720p by default; 1080p only when the user picks it in the quiz or asks, with its price |
| Decides the idea, person, voice and music alone | Step 1 intake quiz with options from the Brand Kit; explain the plan in plain words |
| Music fades out early / has vocals under the voice | Generate ~5 s longer, instrumental, trim in Video Editor |
| Voiceover runs over the video | Words for (video − 1 s) at a calm pace; shorten text or faster voice, never regenerate video |
| Artist name in the music brief (error) | Describe genre, tempo, mood |
| Sound turned off at generation | Keep sound on; mute in Video Editor |
| The model chosen silently, or a model outside the list offered | The model is a quiz question (`models.md` → Model choice): Seedance 2.5 recommended for people, 2.0 for stylized, UI and exact frames, then HappyWan and Flux 3 Max, with Seedance 2.6, MiniMax H3 and Sora 2 as other options, the quality (720p or 1080p) as its own question; Kling, Veo, Gemini Omni and Runway only when the user asks for them |
| Claims a text brief/script node keeps the character consistent | A text doesn't make the character consistent; consistency = character image as reference + anchors |
| Clips where someone speaks come with their own background music under the voice, a different track in each | The no-music sound line in every clip with speech + "background music" in Avoid; our music only as its own node in the Video Editor; a clip with speech that still has music is rerun |
| Whole graph in one Section, uploads at the end | One Section per stage, left to right, uploads next to the node they feed (`lyra-workflow-layout`) |
| First build with no STEP notes or colors, or `organize_nodes` run over the notes | Step 4 (`lyra-workflow-steps`): read `lyra-workflow-layout`, frames with colors and STEP notes by the MCP tools, no `organize_nodes` |
| Two near-identical characters to choose from (count 2) | Two nodes, A and B, two clearly different people, or the same described person in different outfits (`../lyra-workflow-steps/references/two-people.md`) |
| Clips out of order in the Video Editor | Connect in playback order; after results check and set `startMs` |
| Price guessed | `models.md` rates in the plan, node `credits` before the run |
| Too many references "because the model allows it" | Small, purposeful set; video/audio refs only on request |
| Captions added without asking, too big, or over a face | Ask in the approval message; `lyra-video-editor` → Captions: size 80, y = 1440 (75%), under the face |
| A 1-minute clip promised | Hard limit; two halves or split, joined in Video Editor |
| Re-describes the look in a video prompt with a first frame | Motion only; the frame sets the look |
| Splits a short ad into a node per micro-scene | One clip by default; split only for the reasons in `video-steps.md` |
| Same prompt rerun after a failure | Change the prompt, reference or model; after two fails rewrite the scene |
| CTA only on the end card, or the ad ends on a black frame or silence | The CTA in the VO or speech before the ending; the end card by the standard template, 1.5–3 s with sound |

## Quality gates
After each intermediate stage Claude sends the stage checklist (the final result is checked by `lyra-result-check`) and asks the user what they like and what they don't (`de-slop.md` has the full slop list):
- **Stage 1 (images):** Character A and B clearly different people (or one exact person in clearly different outfits) · same person in every keyframe · hands and phone natural · screen exactly like the screenshot · style right (phone-real for UGC) · nothing plastic or over-glossy.
- **Stage 2 (clips):** no music inside any clip where someone speaks (ask the user to listen, Claude can't hear) · face and outfit stable within and across clips · no morphing, flicker, warped hands · natural motion · UI correct while tapping · ends on the planned frame.
- **Stage 3 (final):** hook from the first frame, read by 1.5–3 s · scenes in order, the CTA inside the video before the ending · the ending as picked (end card 1.5–3 s with sound, or native) · voiceover not rushed, ends before the video, app name pronounced right · under speech only our music from the Video Editor, instrumental, trimmed with a fade · 9:16, planned resolution (720p by default), planned length · captions (only if the user said yes) size 80, at 75% of the height, never over a face (`lyra-video-editor` → Captions) · other text inside the safe zone.
Pass = the user is happy with every point that applies. Fix only what fails, within the agreed budget, with its credits.
