# Prompt rules and run order

## Prompt rules (audience variations)

| Node | Write | Avoid |
|---|---|---|
| Variation map, variation sheet (text) | codes, segments, modes, layers changed, hypotheses, world cards, lock list, line audit, side by side | versions without a segment or a hypothesis; "a different vibe" without naming the layer |
| Portrait (character node) | "UGC phone photo" → "A different person from the original:" + the new card word for word → looking directly into the camera → a real place tied to the product context → framing by shot and ratio, expression by mood (Character Generation rules) → realism line → no text | details of the old card left in; "flawless", "editorial", model-like posing; a stereotype; text |
| Person swap (image edit) | each input's job first → keep list (room, light, angle, framing, pose, action, phone, objects) → replace only the person → mode B: other changed layers named → realism → no text | "the same woman, but older" (keeps the old face); re-describing the whole scene (it drifts) |
| World swap (image edit) | "[Image1] is the original frame: keep the person, face, hair, pose, the phone and the framing exactly" → change only the named layer, described concretely (class, age, materials, details) → realism → no text, no logos, no plates | changing two layers in a mode A swap; brand names, badges, readable signs |
| Clip | the original prompt; only the lines of the changed layers replaced (identity, wardrobe, environment, prop, light, voice anchor, audited lines); roles first | the old value left anywhere in the prompt; another camera, action or timing than the original |
| Clip with [Video1] (the user's own footage) | "[Video1] is an editing reference only: copy its cuts, shot lengths, camera movement and the person's actions. Do not copy the person's face, hair, body, clothing, the place or the voice; the person is [Image1]." | connecting it without a stated job; skipping the leak check |
| VO | the same text (mode A) or the audited text (mode B); a voice picked for the version | changing words in mode A; a voice that doesn't fit the face |

**Pattern: person swap (Nano Banana Pro, mode B).**

> UGC phone photo, same scene with a new person. [Image1] is the original frame: keep the front step, the door, the camera angle, the framing, her pose sitting on the step and the phone held at arm's length exactly. [Image2] is the new person: use her face, hair, skin and build. Replace only the person in [Image1] with the woman from [Image2]: Ana, 29, warm olive skin, dark straight hair in a low messy ponytail, faint marks from a face mask on her cheeks, light blue scrubs under an open navy jacket, the same new running shoes. The place changes only in light and two details: a low 9 am sun instead of flat morning light, a hospital lanyard hanging from her jacket pocket with no name on it. Shot on a 24mm phone front camera, deep focus, natural skin texture, visible pores, slight dark circles, no beauty filter. No text, no captions, no watermark, no visible phone screen.

**Pattern: world swap, the car (Nano Banana Pro, mode A).**

> UGC phone photo, same person in a different car. [Image1] is the original frame: keep the woman, her face, hair, outfit, pose, expression, the phone in the dashboard mount, the framing and the camera angle exactly. Change only the car: a ten-year-old compact hatchback, worn grey fabric seats, a child seat visible in the back, a water bottle and a parking receipt in the door pocket, a scuffed plastic dashboard; daylight through the side window as before. Generic car, no logos, no badges, no readable text or plates. Phone-camera look, deep focus, natural skin texture. No captions, no watermark.

**Pattern: what changes in a clip prompt (Seedance 2.5).** Only the lines of the changed layers are replaced: the identity line ("[Image1] is Ana: her face, ponytail, scrubs and navy jacket, and the doorstep in low 9 am sun"), the voice anchor ("Voice: woman, late 20s, warm low voice, neutral American accent, tired, unhurried") and the audited lines ("Third shift week I've 'started running'."). Camera, action order, cuts, sound line, end state and the avoid line stay word for word. One fix is allowed: if someone speaks and the original's sound line lets music in, add "no music, no background music, no soundtrack, no score" (`../lyra-video-ad-generation/references/audio.md`); music stays the original's track in the Video Editor.

---

## Run options (audience variations)

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option, multiplied by the number of versions. **A. Changed images (recommended):** portraits (A and B per person), wardrobe or world frames · **B. Frame swaps and phone shots** for the picked images · **C. Clips and Video Editors** · or **D. Everything** at once (count 1; no pause to pick). Voice-only versions on a separate VO cost only the VO. When an image has several results, the user selects one in Lyra before the next stage (references pin to the selected result).
