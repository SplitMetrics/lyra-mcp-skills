# Building it in Lyra

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`. The takes come from the build sheet: one video node per take.

| If the drama is | Best approach (graph) | Models |
|---|---|---|
| **Realistic or 3D, dialogue** (default) | beat sheet + build sheet (text) → character sheets (A and B per person, shown in the chat, the user picks) → place images from the picked sheets → phone image (hero + logo or screenshot) → **pilot take** (the hook or the most demanding dialogue take) → after the user's OK, the remaining takes of 15 to 30 s → music → Video Editors (the film and its cutdowns) | nano-banana-pro · seedance-2.5 · elevenlabs/music |
| A long film (no upper limit) | as default; takes by the split rule, about one Seedance 2.5 take per 15 to 30 s | same |
| 2D anime, storybook, kawaii | as default, but takes of 8 to 15 s on Seedance 2.0; narrator (mode B) by default; multi-shot clips take the character sheets and keyframes as references (as Lyra's Bunny and Kitten story templates do); a single-shot clip that must match its keyframe exactly takes it as first frame instead; never frames and references in one node; frame links are made right after the keyframe has a result (`../lyra-video-ad-generation/references/video-steps.md`) | nano-banana-pro · seedance-2.0 · elevenlabs VO + music |
| Stop-motion, knitted, clay, felt | keyframe per scene; one video model for the whole film: Seedance 2.0 with the keyframe as first frame (as Lyra's Knitted Doll template) when the film is narrated, Seedance 2.5 refs when characters speak; "subtle stop-motion feel" in every clip | nano-banana-pro · seedance-2.0 or 2.5 |
| Realistic confession | one speaker sheet (face close-up + full body) → the set keyframe → 2 to 3 clips of the talk with listener cutaways → past flashes as short clips → mode C | nano-banana-pro · seedance-2.5 |
| Exact words or fixed voices (mode A, voice lock) | each character's lines as ElevenLabs VO → audio reference in the Seedance 2.5 clip | elevenlabs (v4 / v3 as listed) · seedance-2.5 |
| Series of 2 to 3 episodes | one workflow: shared Cast section, a Section and a Video Editor per episode | as default |
| A drama system (many heroes for one app) | build the first film; each new hero, reason or language as a Lyra variation of it (`lyra-audience-variations`, `lyra-ad-concept-multiplier`) | as default |
| Several openings on one film | the film here, openings from `lyra-video-hooks` mode A, each its own short take cut onto the shared body | as the hooks skill |
| Another market | mode B: new VO only; mode A: new clips with lines written in that language (or voice lock); `lyra-audience-variations` for the rest | as default |
| Tight budget or story test | motion comic (keyframes + slow camera moves) or drafts on Seedance 2.0 Fast at 720p; rerun the winning story on the full models | seedance-2.0-fast · seedance-2.0 |
| A competitor's drama to adapt | `lyra-copy-competitor-ad` analysis (beats, timing, mechanism) → a story by `lyra-short-drama`, then this skill's build | as default |

**Takes, not clips per beat.** One video node per take from the build sheet; the hook is its own take (the piece replaced in hook tests). Takes are trimmed in the Video Editor, never stretched.

**Pilot take gate.** Before spending on all the takes, run one: the hook or the hardest dialogue take. The user checks style, faces, voices, lip-sync and the pace. Fix the prompt, the references or the model on the pilot; only then run the rest. Say this in the plan; it saves the most credits in this format.

**Video Editor.** One `video_composer` per film and per cutdown: clips in playback order → title cards and chapter markers on the layer above → the phone or logo insert if needed → the end card → music on its own track (no clip with dialogue carries music), the clips' own sound kept for dialogue and ambience, the VO track in mode B or C. Captions for all speech, if the user said yes. Check the order and set `startMs` after the clips have results.

**Layout.** Section "Story" (beat sheet, build sheet, ad copy) → Section "Cast" (character sheets, uploads: logo, screenshots) → Section "Keyframes" (locations, phone image) → Section per act or episode ("Act 1: the fall", "Act 2: the app", "Act 3: the win") with its takes → Section "Audio" → Section "Final" (Video Editors: film and cutdowns). Labels: "Cast: Mia", "Place: kitchen night", "T2 · the drop (20 s)", "Final: D1 75 s", "Cut: D1 59 s", "Cut: D1 30 s".

## Run order

**Always with two stops** (the most expensive format in the set, said in the approval message with each stage's credits): the cast, shown in the chat for the pick; then the pilot take; then the rest on the user's yes.

As in the base skill, credits are read from the nodes, never guessed. This is the most expensive format in the set: in the plan, say so and give the take count × seconds per take; read every node's price and show each option's credits plus the whole-film total, before anything runs.

| Option | Runs | Results | Credits | Time |
|---|---|---|---|---|
| **A1. Cast** | character sheets (A and B per person) | shown in the chat; the user picks A or B per person | {x} | ~1 min |
| **A2. Keyframes** | location keyframes + phone images (from the selected sheets) | every scene's look | {x} | ~1 to 2 min |
| **B. Pilot take** | the hook or the hardest dialogue take | style, faces, voices checked on one clip | {x} | ~3 min |
| **C. The rest of the film** | remaining takes + music (+ VO in narrator or mixed mode) | all pieces | {x} | ~5 to 10 min |
| **D. Final** | Video Editors (no credits) | the film and the cutdowns | 0 | ~1 min |

Whole film: {x} credits · balance {X}. Run A1, then A2 after the user's selection (references pin to the selected result), then B, then C.
