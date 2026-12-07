# Building it in Lyra, run order, prompt rules

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`.

| If the video is | Best approach (graph) | Models |
|---|---|---|
| **Default: 15 s UI motion ad** | uploads (screenshots, logo, icon, badges) → one design frame per shot (screenshot connected, "exactly as supplied") → **one Seedance 2.0 clip per shot, 4 to 6 s, design frame as first frame** (+ last frame for a state change), motion-only prompt → end card (frame clip) → Video Editor: clips in order + text and layers + VO + music | nano-banana-pro · seedance-2.0 |
| **A lot of person, some UI** (UGC, talking head, lifestyle) | character image + phone shot → main clip on **Seedance 2.5** (both as references) → UI check with the user → if the screen came out wrong (or the UI moment is planned as important), a **separate UI-only clip on Seedance 2.0 with the phone shot as frame**, laid over that moment in the Video Editor | seedance-2.5 + seedance-2.0 |
| A lot of UI in one ad | split: one clip per screen or state, Seedance 2.0 frames, joined in the Video Editor; no clip carries more than one screen change | seedance-2.0 |
| A state change | screenshot A and B (or checked design frames of both) → first + last frame, one tap | seedance-2.0 |
| A screen that must be read word for word | the clip moves the phone; for the read moment, the exact screenshot laid over the screen area (phone still), or a 1.5 to 2 s hold of the design frame as an image clip | video_composer |
| Headlines, offer, CTA, captions | Video Editor only (text tool, or a transparent PNG text card from the user's designer); never in a generation prompt | video_composer |
| Animate an existing static ad or end card | the image as first frame on Seedance 2.0; the prompt says what moves when and what stays | seedance-2.0 |
| Many variants, tight budget | design frames for all; clips on seedance-2.0-fast (720p) for tries; the winner rerun on seedance-2.0 (720p, or 1080p on the user's choice) | seedance-2.0-fast |
| Store screenshot set | see "Store screenshot sets" below | nano-banana-pro |

**Why several clips here, not the base skill's one clip.** UI needs exact frames per shot, one of the base skill's reasons to split (Step 2); say it in one line of the plan. **Connections (`lyra-workflow-steps` Step 4):** connect the whole graph at build time. An uploaded screenshot can be a first or last frame right away; a generated design frame becomes a frame link right after it has a result (say this in the plan and make the link automatically before running the clip). Keep count 1 on design frames when the user picks option C.

**Design frames.** The exact picture a clip starts (or ends) on, made before any video: Nano Banana Pro, 9:16, 2K, the screenshot connected; the screen shows **the reference image exactly as supplied**; the phone almost front-facing, the screen large; the background from the brand palette; space left for the text that comes later in the Video Editor, inside the safe zone. When the shot is just the screen itself (no phone), the uploaded screenshot can be the frame directly, with no image generation at all: the safest option.

**Video Editor.** One `video_composer` per final. Video tracks in playback order; image tracks above for screenshots, text cards, logo, badges (position x/y/width/height, duration, opacity). Layers are static. Clip sound muted or lowered under VO and music. All headlines, captions and the CTA are added here; tell the user exactly which text to add or check and where. The CTA comes before the end card; "Download" on the end card is not the CTA. End card 1.5 to 3 s at the end, music or VO to the last frame.

**Layout.** Section "Assets" (uploads + "Fidelity map") → Section "Design frames" (phone shots, end card) → Section "Clips" → Section "Audio" → Section "Final". Labels: "Frame: hero phone · Today Top 3", "Clip 2: tap Plan my day (A→B)", "End card: iOS", "Final: C1 · floating hero phone".

## Run options

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option. **A. Design frames (recommended):** phone shots, design frames and end card, count 1 (2 for the hero frame if the user wants a choice) · **B. Clips** for the frames the user approved, with VO and music · **C. Everything** → the Video Editor. C only if the user accepts unchecked frames; the fidelity check is why A comes first.

## Prompt rules (UI)

| Node | Write | Avoid |
|---|---|---|
| Fidelity map (text node) | every element with source, rung, model, motion and its exact texts; the shot list; every Video Editor text line word for word | text meant to be generated |
| Design frame / phone shot (image) | each input's job → the device and how it's held or placed → "the screen displays [ImageN] exactly as supplied; preserve the layout, typography, spacing, icons, colors and every word and number; do not redesign, simplify, translate or add anything" → the key texts in quotes → backdrop from the brand palette → soft light, controlled glass reflections → composition (screen front-facing, large, legible, space for editor text, central 65%) → "no other text, no captions, no watermark" | "8K, hyper-detailed" stacks; a phone brand logo; extra UI or widgets; strong tilt; fingers or glare over text |
| UI clip with a frame (Seedance 2.0) | task line → "Treat the image as frame 0; keep the layout, every text, icon and color exactly as in the image" → timeline: what moves, when, one element at a time, small amplitudes → **what stays still** → camera (locked, or one slow push-in) → end state, "holds in final position" → sound line → avoid line → the list of texts visible in the last frame | re-describing the look; rotation, flips, orbits; any new text, numbers or captions; several elements at once |
| Clip with first + last frame | "The first image is the exact start, the last image is the exact end. Continuous transition: …" one physical cause (a tap, a slide); what stays identical in both | a third state; motion the two frames don't explain |
| Brand motion background | abstract shapes, gradients, light and particles in the brand colors, slow looping motion, empty center | any text, letters, numbers, logos, icons, UI |
| Sound line (every clip) | "Sound: only soft UI sounds (a light click on the tap, a soft whoosh); no music, no speech, no voice" | leaving it open |
| End card image | the official icon or logo connected; the line and "Download" in quotes, an arrow down; brand colors; space for the badge layer | a generated logo or badge, a drawn install button, ratings that aren't real |
| VO and music | `../lyra-video-ad-generation/references/audio.md` | artist names; VO repeating what the viewer reads |

**Pattern: UI clip from a frame (Seedance 2.0, first frame).**

> Short motion design shot for an app ad. Treat the image as frame 0: keep the phone, the screen layout and every text, icon and color exactly as in the image. 0 to 1 s: the phone drifts up a few centimeters and settles. 1 to 3 s: the camera makes one slow push-in toward the screen. 3 to 4 s: the "Plan my day" button glows softly once. 4 to 5 s: a gentle light sweep crosses the glass; everything holds in its final position. The screen content, all text and the icons stay perfectly still and sharp the whole time; only the phone, the light and the button glow move. Sound: only a soft airy whoosh and a light click; no music, no speech. Avoid: new text, captions, subtitles, text morphing, letters changing, extra icons, UI redesign, rotation, perspective distortion, flicker, warping, watermark. Text visible in the last frame: "Today", "Top 3", "Plan my day".

**Pattern: phone shot (Nano Banana Pro, two inputs).**

> UGC phone photo. [Image1] is Mia: her face, curly hair in a loose bun, grey hoodie, her desk by the window in morning daylight. [Image2] is the app screen. Mia holds a modern smartphone close to the camera, screen facing us, almost straight on, her thumb at the lower edge away from any text. The phone screen displays [Image2] exactly as supplied: preserve the layout, typography, spacing, icons, colors and every word and number; do not redesign, simplify, translate or add anything. Visible on screen: "Today", "Top 3", "Plan my day". Natural skin texture, phone-camera look, deep focus, soft window light, no glare over the screen. No other text, no captions, no watermark, no phone brand logo.
