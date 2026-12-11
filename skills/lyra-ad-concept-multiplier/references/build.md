# Building it in Lyra

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`.

| If | Best approach (graph) | Models |
|---|---|---|
| **Mode B, a Lyra workflow with a finished creative** (default for B) | **one variation per reason** (below): `create_variation` → `switch_variation` → the character node keeps its copied result (the identity) → the scene image(s) rewritten for the new situation, with the character connected as reference → the clip prompt: content lines replaced, locked lines word for word → new VO text if the VO is separate → rerun only the changed nodes → Video Editor with the same timings | as the original |
| Mode B, **distance 1** (re-word, same place) | variation → `update_node` on the clip's speech and app moment, and the VO; the images stay | as the original |
| **Mode A, a built ad as angle 1** (default for A) | one variation per angle: a new character node or prompt (the angle's person as A and B, `../lyra-video-ad-generation/references/consistency.md`) → the angle's scene image(s) with that character as reference → the body clip on the concept's spine with the angle's script → the angle's hooks by `lyra-video-hooks` mode A (one Section per hook inside the variation, each with its own Video Editor) | nano-banana-pro · seedance-2.5 |
| Mode A, **a concept card only** | `create_workflow` → angle 1 built with the matching skill (UGC, base, UI) → then one variation per further angle, as the row above | as the matching skill |
| The angle or reason shows **another feature** | + `create_upload` of the new screenshot → phone shot by `lyra-ui-motion-video` (screenshot + character) → reference for the clip, or a short UI insert in the Video Editor | nano-banana-pro · seedance-2.5 / 2.0 |
| A workflow on **frame models** (Seedance 2.0) | a new keyframe per shot (character as reference; mode B: the old keyframe's framing written in words) → the frame linked right after the image has a result and the user selected one | nano-banana-pro · seedance-2.0 |
| **A finished video** (the user's own), no workflow | DNA or concept card from the breakdown → mode B: a still of the person as the identity reference; mode A: a new character per angle → per angle or reason: scene image → **one Seedance 2.5 clip** with the shot plan as "cut to" with lengths → optional in mode B: the original as **[Video1], editing reference only**, when the timing must match closely; check that the old place and words don't leak → VO and music → Video Editor | nano-banana-pro · seedance-2.5 |
| **Story formats** (skit, micro-drama, interview, talking object series) | mode B distance 3: the same characters and roles, one new episode per reason, the same episode structure and length · mode A: a new character or role per angle in the same format | seedance-2.5 (people) · seedance-2.0 (stylized) |
| **A visual hook concept** (object POV, fourth wall, visual metaphor) | the mechanism stays, the object moves into the new situation (the fridge camera → the gym bag camera; the giant heavy head → a giant stack of flashcards) | as the original |
| **A UI motion concept** | the style, motion vocabulary, layout and end card stay; the new reason changes the headline and the screen (another feature, another benefit), by `lyra-ui-motion-video` | as the original |
| A new ad that needs its own workflow (another client, shared separately) | workflow menu (⋮ next to the name) → **Save as a new workflow**; no MCP tool does this, so ask the user to click it (or do it in their browser if they allow), then work there | as the original |
| Many angles or reasons, tight budget | mode B distance 1 reasons first; mode A 2 angles × 3 hooks; images for all, clips only for the 1 to 2 the user picks; or drafts on a fast model and the winner on the recommended one | seedance-2.0-fast for drafts |

### Variations: the way to make an angle or a reason

In Lyra every version of a creative is a **variation** of its workflow: the **Create variation** button above the canvas (the `create_variation` tool) copies the whole space (every node, prompt, connection and result). The original stays **Main** and untouched as the control (A1, or A1-R1 in mode B); the new angle or reason is written into the copy.

**Step by step:**
1. `list_variations` → find the original (the main one, unless the user names another). Rename it if needed: `rename_variation` "C1 · A1 · storytime · too tired to cook (control)".
2. Put the notes ("Concept card" or "Concept DNA", "Angle bank" or "Reason bank", "Multiplier sheet") in the original's Sources Section before copying, so every variation carries them (notes don't feed generation).
3. `create_variation` with `copy_from_variation_uuid` = the original and `title` = code, angle or reason, person or situation, language: "C1 · A2 · teacher · EN", "C1 · A1 · R2 · takeout costs · office kitchen · EN". The copy carries the original's results, so what doesn't change (music, end card, screenshots, and in mode B the character) never reruns.
4. `switch_variation` to it (Lyra renames the workflow after the main variation; tell the user which one is open), then `get_workflow`.
5. Write the angle or reason in with `update_node`, by the node map below. New nodes if needed (a character in mode A, a scene image, a new screenshot upload, a phone shot, hook clips and their Video Editors), connected at build time with `connect_nodes`; `disconnect_nodes` an image of the old place or old person from the clip if it would pull them in. **The proof beat changes with the reason:** the words promise a new result ("moved her to the window, new leaf"), so the frame must show it, by a new proof shot or a reused insert that shows exactly that; a proof line over a shot of something else is a fail.
6. `get_workflow` on the variation and search every prompt for the old one: the old pain words, the old place, old props, old lines, and in mode A the old person. One forgotten line puts two ads in one.
7. Read the price on the nodes that will rerun and put it in the approval message (`lyra-workflow-steps` Step 6: one question, then run everything). Unchanged nodes keep the copied results.
8. Repeat from step 3 for the next one (always copy from the original, never from another variation).
9. When done, always `switch_variation` back to the original (it stays main, the control), and say which variation holds which angle or reason.

### The node map: what to update, what reruns

| Node | Mode A (new angle) | Mode B distance 1 (re-word) | Mode B distance 2 (re-situate) | Mode B distance 3 (re-story) |
|---|---|---|---|---|
| Character (identity) | new person for the angle: rewrite and rerun (A and B) | stays, result copied | stays as the identity reference; the new outfit and state go into the scene image prompt | stays; a second character added if the plot needs one |
| Scene images, keyframes | the angle's place, with the new character as reference → rerun | stay | new situation: `update_node` (or a new node with the character as reference) → rerun | as distance 2 |
| Screenshot, phone shot | new if the feature changes; a phone shot with a new person reruns | stay, unless the feature changes | same | same |
| Clip(s) | the angle's body: identity, place, action, speech, voice anchor rewritten; camera and length from the concept's spine | content lines: speech, app moment | content lines: environment, props, light, the action's content, speech, app moment | + plot lines, who says what |
| Hook clips | about 5 new per angle (hooks skill) | — (the hook line is in the main clip) | — | — |
| VO (if separate) | new text and a voice that fits the new person | new text, same voice and length | same | same |
| Music | stays (new only if the angle's emotion really differs; say why) | stays | stays | stays |
| End card, logo | stay | stay | stay | stay |
| Video Editor | one per hook inside the angle | reruns with the same timings; captions changed in the editor UI | same | same |

**Mode B: never rerun the character node** to "refresh" it: a new run is a new face, and the series loses its person. Keep the copied result and pass it as a reference.

**Mode B locked lines in a clip prompt** (copied word for word from the original): the roles of the references, the camera setup and moves, the cut structure and lengths ("cut to" with times), the sound line (if someone speaks and the original's lets music in, add "no music, no background music, no soundtrack, no score": `../lyra-video-ad-generation/references/audio.md`), the voice anchor, the end state of each shot (only its place details adjusted), the avoid line. **Content lines** (rewritten): the environment, props, light source, the content of the action, the spoken lines in quotes, the app moment.

**Connections.** A variation copies the original's connections, so the graph already runs end to end. Only new nodes need links (`lyra-workflow-steps` Step 4): a new character → every image and clip that shows the person; a new scene image → the clip as a reference; a new screenshot → the phone shot → the clip; hook clips → their Video Editors; on frame models, the new keyframe right after it has a result. The text notes don't feed generation; consistency comes from the images connected as references plus the anchors written into every prompt.

**Layout and labels.** Each variation keeps the original's layout, Sections and order, so the user can flip between variations and see the same canvas. Mode A adds one Section per hook. Relabel the nodes that changed with the angle code: "A2 teacher: character", "A2: classroom (scene)", "A2: body clip", "A2H3: homework squats (hook clip)", "Final: C1A2H3 · teacher homework", "R2 takeout costs: office kitchen (scene)", "Final: C1A1R2 · takeout costs".

---

## Prompt rules (concept multiplier)

| Node | Write | Avoid |
|---|---|---|
| Concept card / Concept DNA (text) | mode A: the concept card by `lyra-ad-standard`, why it works, the lock list · mode B: element by element, mechanism (locked) and content, why it works, beat slots with times and jobs | what the ad is "about" without naming the mechanism |
| Angle bank / Reason bank (text) | the team's sheet: ID, concept, the angle or reason in one line, segment, bucket, evidence, flag; plus the mode's columns | one angle or reason reworded several times; a row without a real feature or a segment |
| Multiplier sheet (text) | mode A: angle cards and the tree · mode B: lock list, situation cards, beat sheet with word counts; hypotheses | "a different vibe" without naming the angle or reason |
| Character (mode A) | the angle's person in the structure of Lyra's Character Prompt node (a note per angle): **Character** (age range, gender, ethnicity) · **Appearance** (build; hair: colour, length, style; face details with small imperfections; distinctive features) · **Style** (outfit, style vibe, accessories) · **Behavior** (expression, natural and subtle; pose, selfie or direct to camera; action tied to the app) · **Environment** (a specific real location, context, natural imperfect lighting, camera feel: front camera, handheld) · then the image prompt: up to about 500 characters, subject first, camera angle, environment, action, light, with the words "natural", "realistic", "UGC style", "not polished" · and the negative prompt, always with "studio lighting, overproduced, perfect skin, model look, cinematic, 3d render, illustration, text overlays, watermark, blur, distortion". A role is shown by the situation and props, not by titles | a white coat with a stethoscope as proof; "Dr." or job titles in text; a lookalike; a stereotype or caricature of the role |
| Scene image (mode B, same person, new situation) | "UGC phone photo" → "[Image1] is [name]: keep the face, hair, skin and build exactly" → the new situation in full: place, moment, 2 to 3 lived-in details, light source, props → outfit and state that fit it → the original shot's framing and camera setup, in words → realism line → no text | "the same scene, but in a library" (keeps the old room); details of the old place; text, logos, brands |
| Clip | mode A: the angle's spine and camera told in words, the angle's identity, place and speech · mode B: the original prompt with content lines replaced, locked lines word for word; roles of references first | mode B: another camera, cut structure or timing; the old place, person or words left anywhere |
| VO | the new text, sized to the original's length | a VO longer than the clip minus 1 s |
| Music | unchanged by default | a new track "for variety" (it breaks the comparison) |

**Pattern: scene image, same person in the new situation (mode B, Nano Banana Pro, distance 2).**

> UGC phone photo, same person in a new place. [Image1] is Nina: keep her face, hair, skin texture and build exactly. She sits at the table of a small office kitchen at lunch, her head resting next to a half-eaten supermarket sandwich, a paper coffee cup and her phone face down beside it, a microwave and a fridge covered in notes behind her; flat daylight from a window on the left and a cold ceiling light. Navy cardigan over a white tee, hair in a low ponytail, tired eyes. Shot on a phone front camera at arm's length, slightly above eye level, the selfie framing of a storytime video, deep focus, natural skin texture, visible pores, slight dark circles, no beauty filter. No text, no captions, no watermark, no logos, no visible phone screen.

**Pattern: what changes in a clip prompt (mode B, Seedance 2.5).**

> Locked, word for word: "[Image1] is Nina: her face, hair and navy cardigan. [Image2] is the scene. Handheld selfie at arm's length, front camera, slight natural wobble… cut to (2.5 s)… cut to (3.5 s)… Sound: only natural room tone and action sounds, no music, no soundtrack, no score. Voice: woman in her late twenties, soft American accent, tired, unhurried. Avoid: morphing faces, identity drift, outfit change, warped hands, text on screen."
>
> Content, new: "She drops her head onto the table next to the sandwich, looks up into the camera and says: 'I tried every way to stop paying for takeout.' Cut to: a banking app showing 50% spent, closer. Cut to: a coupon in her hand, closer. Cut to: a cheaper delivery app, closest…"

**Pattern: a mode A angle character (Authority figure: the teacher, Nano Banana Pro, in the Character Prompt node's format).**

> Prompt: Woman in her early 40s, a teacher, warm brown skin, short natural hair, reading glasses pushed up, cardigan over a plain blouse, front-facing selfie at arm's length in an empty classroom after school, whiteboard behind her with a stick-figure doing squats, she raises her eyebrows about to give homework, late afternoon window light, natural, realistic, UGC style, not polished, visible skin texture.
>
> Negative prompt: studio lighting, overproduced, perfect skin, model look, cinematic, 3d render, illustration, text overlays, watermark, blur, distortion, readable text, logos, name badge.

---

## Run options (concept multiplier)

**Run order, not a menu** (`lyra-workflow-steps`, Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option. **Mode A:** **A. Angle images (recommended):** each angle's person (A and B) and scene · **B. Angle bodies** for the picked people · **C. Hook clips and Video Editors** (the rubric's picks per angle) · or **D. Everything** at once (count 1; no pause to pick). **Mode B:** **A. New scene images (recommended):** every reason's situation · **B. Clips, VO and Video Editors** for the picked images · or **C. Everything** (count 1). Mode B distance 1 reasons skip A and cost only the clip and the VO. When an image has several results, show them in the chat and set the user's pick yourself before the next stage (references pin to the selected result).
