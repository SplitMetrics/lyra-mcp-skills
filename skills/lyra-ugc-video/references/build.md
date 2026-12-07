# Building the UGC video

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`.

| If the video is | Best approach (graph) | Models |
|---|---|---|
| **One person, one place, ≤15 s** (default) | UGC script (text) → character images A and B in the setting (two different people, user picks) → **one clip**, adaptive duration, the speech in quotes, 1 to 2 jump cuts written as "cut to" inside the clip → Video Editor (captions, ending) | nano-banana-pro · seedance-2.5 |
| One person, 15 to 30 s | as default, one clip up to 30 s adaptive; or 2 clips cut on a natural pause, same references, same voice anchor | seedance-2.5 |
| Two places or several moments (problem → result, day in my life) | character image → one image per moment made **from the character image** ("Change the setup and her pose: she is now… Keep the same woman, face, hair") with the character as input, so identity carries over → one clip per moment, or one multi-shot clip with all moment images as references ([Image1] scene 1, [Image2] scene 2…) → Video Editor | nano-banana-pro · seedance-2.5 |
| Hidden cam, interview, friend filming | character image (the person on screen; the filmer stays off-camera) → clip with the off-camera question and the on-screen answer, each tied to its voice | nano-banana-pro · seedance-2.5 |
| The user already has an end card, packshot or app video | as default; their end card is the ending; their screen recording goes in as a layer, as is (trim, zoom, speed) | video_composer |
| Shows the app | as default + phone image (character holds the phone, the user's screenshot) → short UI insert clip laid over in the Video Editor, or the phone image as a reference in the main clip (`../lyra-video-ad-generation/references/app-ui.md`) | nano-banana-pro · seedance-2.5 (UI insert: seedance-2.0, frame) |
| B-roll moments (hands, the pain object, the room) | 1 to 2 short clips (4 to 5 s, trimmed to 1 to 2 s) from keyframes with the same anchors, cut over the talking head in the Video Editor while the voice continues | seedance-2.5 |
| Two people (skit, interview, couple) | two character images → one shared keyframe of both in the place → clip with each line tied to its speaker by [ImageN] and the other person still; if the wrong person talks, one clip per line joined in the Video Editor | nano-banana-pro · seedance-2.5 |
| Two personas for A/B | one script → two character images → two clips → two Video Editors, everything else identical | nano-banana-pro · seedance-2.5 |
| Several openings on one body | build the body here, hooks from `lyra-video-hooks` (mode A) | as the hooks skill |
| Another language or market | same structure; the speech rewritten in that language (not translated word by word), the voice anchor with that accent; new clip | seedance-2.5 |
| Exact words or a fixed voice needed, or the user's own recording | VO (ElevenLabs, or the user's file uploaded) → audio reference in the Seedance 2.5 clip | elevenlabs/v3 · seedance-2.5 |
| Lyra UGC template picked | use_template → adapt (`templates.md`) → upgraded settings | as the template, upgraded |
| Many personas or formats, tight budget | character images for all, clips only for the 1 to 2 the user picks | seedance-2.5 |

**Clip plan.** UGC lives on jump cuts: they hide small drift, keep the rhythm and look native. Write them in the script (where the cut is, what changes: framing slightly closer, a new sentence). A new stimulus every 2 to 4 s (a cut, a B-roll, a gesture). Seedance's minimum is 4 s: short beats are trimmed in the Video Editor.

**Music.** Check each clip's own sound first. **Never inside the clip:** every UGC clip prompt says "Only her live in-camera speech and the room's natural sounds; no music, no background music, no soundtrack, no score", because music baked under the live voice can't be removed (`../lyra-video-ad-generation/references/audio.md`). Talking head, storytime, honest review, ASMR: usually no music at all, the room tone carries it. Vlog, POV, routine: light instrumental (lo-fi, soft pop beat), barely under the live voice (Lyra's UGC templates sit at about 0.05 to 0.1 track volume under in-camera speech; up to about 0.25 only under a clean studio voiceover), length = video + ~5 s, instrumental only (`../lyra-video-ad-generation/references/audio.md`).

**Video Editor.** One `video_composer` per final: hook clip (if separate) → main clip(s) → B-roll and UI inserts on a layer above → the CTA text panel under the spoken CTA → the ending: the standard end card (1.5–3 s, sound to the last frame), or native by the quiz (the video ends on the person, the app icon as a small panel in the last 2 s), or both endings for an A/B (`../lyra-ad-standard/references/end-card.md`). The on-screen hook text on frame 1 is its own layer (a second hook). Captions only if the user said yes (asked in the approval message): all speech, word by word, in one place, by the base rule (`lyra-video-editor` → Captions): size 80, at 75% of the height (y = 1440 on 1080×1920), never over the face. The editor makes them from the speech (caption track): set the size and position yourself once the track exists; the user checks the words and the app name; tell the user what to check. Keep the clip's own sound (it is the voice); mute only clashing B-roll sound.

**Layout.** Section "Script" (UGC script, character card), Section per persona (character image, keyframes, clips), Section "Final" (Video Editor). Labels: "Character: Dana", "Dana: doorstep 7 am (clip)", "B-roll: shoes on the step", "Final: P1 Dana · storytime running".

## Run options

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option. **A. Character images (recommended):** both persona images (A and B) and keyframes · **B. Clips** for the persona the user picked · **C. Everything** → the Video Editor. The clips take the persona the user picked: A is connected by default; picking B moves the connections (`../lyra-video-ad-generation/references/consistency.md`).
