# Building it in Lyra

## Best way to build it

The format of the reference decides the build. The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`.

| If the reference is | Build by | Graph | Models |
|---|---|---|---|
| UGC, talking head, storytime, vlog, skit, interview | `lyra-ugc-video` | character images (our persona as A and B, `../lyra-video-ad-generation/references/consistency.md`) → one Seedance 2.5 clip, speech in quotes, the reference's cuts written as "cut to" → B-roll and UI insert if the reference had them → Video Editor | nano-banana-pro · seedance-2.5 |
| A hook-led ad, or the user wants several openings on the copied body | `lyra-video-hooks` (mode B, or mode A on the new body) | as the hook skill | as the hook skill |
| UI motion, floating phone, demo of screens | `lyra-ui-motion-video` | our screenshots → design frames → one Seedance 2.0 frame clip per shot → end card → Video Editor | nano-banana-pro · seedance-2.0 |
| Lifestyle, POV, cinematic, real people without speech | base skill | character image → one multi-shot clip with "cut to" in the reference's order → VO + music → Video Editor | nano-banana-pro · seedance-2.5 |
| Illustration, cartoon, stylized, moving text | base skill | keyframe per shot in our style → Seedance 2.0 with frames → Video Editor | nano-banana-pro · seedance-2.0 |
| The mechanism is one signature movement (a dance, a gesture, a fall) | base skill | our character image + **a motion video we own or film**, never their footage → **Kling 3.0 Motion Control** (the only non-Seedance model, for an exact movement); speech parts stay on Seedance 2.5 | kling-v3-motion-control · seedance-2.5 |
| Longer than 30 s | `../lyra-video-ad-generation/references/models.md` | the script split in two parts at a natural beat, same references, two clips, joined in the Video Editor | seedance-2.5 |
| A split screen, chat thread or comment reply | `lyra-video-hooks` (catchy formats) | as the hook skill; bubbles and comments stylised, our own text | nano-banana-pro · video_composer |

**Shots, not micro clips.** As in the base skill, one multi-shot clip by default; split only for the base reasons (over 30 s, a UI insert, different models or exact frames, a failed shot, the user asks). A remake with many quick cuts still fits in one Seedance 2.5 clip when the cuts are written as "cut to" with their lengths.

### Video reference (the competitor's video in the generation node)

By default the reference video is **only analysed**: it sits in Section "Reference" and is **not connected** to any generation node. The montage comes from the script Claude writes (shot list with times), as the base skill's reference policy says.

Only in **remake mode**, and only when the user asks for the rhythm to be copied closer, the reference can go into the Seedance clip as **one video reference used as an editing reference only** (cuts, pacing, camera rhythm). Then:
- say once that it can leak their look (faces, outfit, colors, text, logo) into ours;
- write its job first in the prompt: "[Video1] is an editing reference only: copy its cut rhythm, shot lengths and camera energy. Do not copy its people, faces, clothing, places, colors, text, logos or sound.";
- check the result with the user against the "Don't copy list" before anything else; any leak → disconnect it and rerun with the script only.
Never use their footage as a frame, a layer, a B-roll or a motion source.

**Layout.** Section "Reference" (the uploaded reference, the Creative Analysis node if any, "Reference teardown" and "Transfer map" notes; nothing here feeds generation by default) → then the base layout: Sources (script note, character, screenshot uploads) → Images → Clips → Audio → Video Editor. Labels: "Ref: budgeting app UGC (analysis only)", "Script: remake C1", "Mia: sofa, day 20 (clip)", "Final: C1 remake · storytime money".

---

## Prompt rules (copy)

| Node | Write | Avoid |
|---|---|---|
| Reference teardown (text) | layer 1: one JSON object by Reference K; layer 2: the production breakdown; facts only, gaps marked "not seen" / "not heard" | guesses; enum values that aren't in the schema; paraphrased claims; long praise of the ad |
| Transfer map (text) | one row per element: reference → ours → keep / translate / drop → why | their lines copied in as "ours" |
| Script (text) | the new lines per beat with times and word counts; captions marked for post; the side by side table | their exact words, product name, slogan, claims |
| Character image | our persona's card from the user's audience (UGC rules); the reference's framing and camera setup described in words | their actor's description ("like the girl in the ad"); a lookalike; their outfit or set |
| Video clip | roles of references first ([Image1] is our character…), then the reference's shot plan **in words**: framing, camera setup, action per beat, "cut to" with lengths, our lines in quotes, sound line (when someone speaks: voices and scene sounds only, "no music, no background music, no soundtrack, no score", `../lyra-video-ad-generation/references/audio.md`), end state | "as in the reference video", "same as the competitor"; their text, logos, colors; a video reference without its job stated |
| Music | genre, tempo and energy curve of the reference's track, described | their track, the song name, the artist name (error) |
| VO | our words only, sized to the beat timing, ~1 s shorter than the video | their wording translated line by line |

Every prompt is self-contained (base rule): describe the shot itself, never "like the reference". The model never sees the competitor's ad unless a video reference is connected on purpose.

---

## Run options (copy)

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option. The analysis comes first and on its own: **Path 1** costs what the Creative Analysis node shows next to Run (say it before running) · **Path 2** costs no credits. Then: **A. Images (recommended):** character and keyframes · **B. Clips** for the picked images, with VO and music · **C. Everything** → Video Editor. Remake and adaptation together: the same options, multiplied by two.
