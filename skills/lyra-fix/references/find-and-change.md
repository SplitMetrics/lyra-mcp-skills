# Steps 1 and 2: find the node, make the change

## Step 1. Find the node

1. `get_workflow` now, not from memory. Read the labels, the edges and the Video Editor's `video_rendering_composition`.
2. Map the user's words to nodes:
   - "scene 3", "the second shot", "the ending" → the node labelled with that scene; no labels → the clip in that position in the Video Editor (playback order, by `startMs`).
   - "banner C2", "card 4", "the 9:16 one" → the label or the Section that names it.
   - "her sweater", "the phone", "the room" → the earliest node that draws it (a character, a keyframe, a phone shot).
   - "the music", "the voice", "the captions", "the text on screen" → the audio node or the Video Editor.
3. **Inside one multi-shot clip.** The base skill builds one Seedance clip with several shots by default, so "scene 3" may be a shot inside one clip, not its own node. Find the shot's time range from the script and the composition, then pick a route in Step 2 → Video.
4. **Fix at the source.** A defect shows where it is born. Walk back along the edges from the node the user named to the earliest node that has the problem:
   - wrong in the keyframe or character image too → fix the image; the clip after it reruns from the fixed image;
   - right in the image, wrong only in the clip (fingers merge while moving, the face drifts) → fix the clip only;
   - wrong in every scene with this person (the sweater everywhere) → every node that draws it, with the same words (Step 2 → One element in several nodes); many nodes → maybe a variation (above).
   Claude can see images and videos only with a browser signed in to Lyra or after `lyra-result-check`. Without either, ask in one line: "Is it already wrong in the image 'Scene 3: kitchen', or only in the video?"
5. Several problems at once → collect them all into one fix round: one plan, one cost, one rerun of the shared nodes after them (one Video Editor render, not three).

---

## Step 2. The change

**Change only what was asked.** The picked results of the other nodes stay picked. In every prompt that stays, the anchors (character, place, style, phone), the user's own words, settings, references and frames stay word for word.

**Edit or new take.** Two ways to change a result, and they keep different things. Pick per problem and say which in the plan:

| | Edit of the result | New take |
|---|---|---|
| How | a new image node on Nano Banana Pro with the finished image connected, "change only…"; for video, the clip is then generated again from the fixed image | the same node, prompt or setting changed, run again |
| What stays | everything except the element: face, pose, framing, light (in a video the look; the motion is a new take) | the anchors in the prompt; face, pose, light and framing can shift |
| Use for | one element: sweater, prop, color, a hand, text, an object in the background | a glitch in the whole frame, a bad composition, another ending, "give me another one" |

**Cheapest fix first.** Go down the list and stop at the first that does the job:

| # | Fix | Cost |
|---|---|---|
| 1 | Another result that already exists (count 2, an earlier run): pin it (`lyra-workflow-steps` Step 7) | 0 |
| 2 | A Video Editor change (`lyra-video-editor`): order, trims, a clip's own sound muted, music volume, speed, freeze frame, captions text, size and position, on-screen text, a logo or screenshot laid over a broken moment | 0 |
| 3 | A settings change on one node (duration, resolution, a reference's job, a frame instead of a reference where the model allows it) | that node's rerun |
| 4 | An image edit on Nano Banana Pro (Images below) | one image (+ the clip after it) |
| 5 | A clip generated again from the fixed image, or an insert clip for one shot (Video below) | one clip or one short clip |
| 6 | A new take: prompt change on one node | that node's rerun + its dependents |
| 7 | Another model for that node (the models file of the base skill: `../lyra-video-ad-generation/references/models.md`, `../lyra-static-image-generation/references/models.md`; up or down) | that node's rerun + its dependents |

### Writing the change

Find the words that cause the problem and replace only them. Add the request as concrete, renderable words, and a short constraint if it's a glitch.
- "change her sweater to a green one" → an edit: "Change only her grey hoodie to an oversized moss-green knit sweater…"; in the prompts of the nodes that stay, "grey hoodie" → "oversized moss-green knit sweater" so later reruns don't bring the grey one back.
- "six fingers" → an image edit of that hand ("Fix only her right hand: five fingers, natural anatomy, holding the mug…"), or in a new take simplify the hand action (one object, visible contact, fewer fingers in view) and add "five fingers on each hand, natural hand anatomy" to the constraints line. Never an unchanged rerun "for luck" (base rule).
- "another ending" → a new take of the ending only: rewrite the ending beat and the final frame line; the earlier beats, timing and VO stay unless the VO speaks over the ending (then the VO line too, its length checked).
- "the screen text is wrong" → `../lyra-static-image-generation/references/app-ui.md`: the screenshot connected, the fidelity line, the 3–5 key texts in quotes, a larger screen; in a video, the cheapest is often the screenshot or a phone shot laid over that moment in the Video Editor.
- In the plan show only the change: `before: "grey hoodie" → after: "oversized moss-green knit sweater"`, never the whole prompt.

### Images: the edit on Nano Banana Pro

The house way to change one element on an image. **Always Nano Banana Pro.** Never Lyra's `change_element_on_image` node (it runs on Nano Banana 2 and changes too much).
1. **A new image node** next to the source (`create_image_generation_node`), model `google/nano-banana-pro`, label "{source label} · fix: {what}" ("Scene 3: kitchen · fix: sweater").
2. **Connect the picked result of the source image** to it as a reference: it is [Image1]. Ratio `match_input_image`, resolution as the source (2K, or 4K when a screen must be read). Other references only when the change needs them (the screenshot for screen text, the logo file, the persona for a face fix).
3. **The prompt:** verb first, the one change, then the keep list in words, then "everything else exactly as in [Image1]":
   > Change only her grey hoodie in [Image1] to an oversized moss-green knit sweater with a ribbed collar. Keep everything else exactly as in [Image1]: the same woman, face, hair, skin and expression, the same pose and hands, the mug, the framing and camera angle, the kitchen, the light direction and color, the phone and its screen, every text. Do not add, remove or move anything else.
4. **Run, then compare** the new image with [Image1] side by side, at full resolution (a browser signed in to Lyra: open both image files and draw them next to each other into a canvas, as in `lyra-result-check` Step 3; Lyra's files can't be downloaded into a shell). Zoom into the face and hands. Check, one by one: the change happened, and fully (the whole sweater, both sleeves) · face, hair, skin, age, expression the same · pose, hands, fingers the same · framing, crop and camera angle the same · light direction, color and shadows the same · background, props and colors the same · phone screen, logo and every text the same, letter by letter · no bleed (traces of the old sweater, a half change).
5. **Not right on the first try** (the sweater didn't change, or something else moved): run the same node once more, with what drifted named in the keep list and "change only…" kept at the start ("…keep her face exactly as in [Image1], the same eyes and nose"). Then compare **both takes with [Image1]** and pick the one where only the element changed. Pin it on every node after it (`lyra-workflow-steps` Step 7) and say which one went on.
6. **Two takes, neither right** → change the way: a smaller change in words, the element described more concretely, a crop where the element is larger, or a new take of the image (it will look different; say so). Still failing → leave it for the designer and say exactly what.
7. **No browser to look:** say the image is ready and ask the user to compare it with the old one by the check in point 4.
8. **Several changes on one image** (the sweater and the mug): one change per edit, in a chain. Each next edit takes the **best result so far** as [Image1], not the original, or the earlier change comes back. Compare after every step. Keep the chain short (two or three edits); a longer one → a new take of the image from the fixed prompt.

**Lyra's own image editor ("Tap to edit" on a result).** The MCP tools have no call for it (Dec 2026: check the tool list each time, it may appear), so it runs in the browser: the user's signed-in Chrome, or the user does it by hand. The edit is kept with the image, under "Edits history".

| Mode | What it does | Model, price |
|---|---|---|
| **Edit** | a change described in words, the whole image redrawn | Nano Banana Pro, 23 credits at 2K |
| **Inpaint** | circle the place, describe the change; for one small area (a finger, a letter, an object) | Nano Banana 2.1, 6 credits at 1K |
| **Crop** | a cut to a free shape, 1:1, 4:5, 9:16 or 16:9; nothing is redrawn | 0 credits |
| **Expand** | the canvas grows, the original stays in the middle | Bria Expand, 6 credits |

- **Through MCP tools (the default):** the new Nano Banana Pro node above is the same edit as "Edit", on the same model at the same price.
- **Offer Inpaint** when the full edit moved other things twice, or only a tiny area is wrong: it is cheaper, but it works at 1K by default, so set a resolution that matches the source and compare after.
- In the browser, the credits shown next to the arrow are said and approved before it is pressed. After it, check with `get_workflow` and `get_run_results` which result the node hands on; the edited one must be the selected one before anything after it runs.

**Other image cases.**
- **Rerun the original node** (a new take) only when the problem is in the whole composition, or the user wants another version.
- **Text on the image:** an edit on Pro naming the exact spelling ("Change only the headline text to 'Finish what matters', same font, size, color and place"); after two fails leave a clean zone for the designer (image skill Reference I).
- **Children of the image.** A fixed static may have resized or translated versions made from it. List them in the plan and ask in the same question whether to redo them too, with their credits; default yes when the fix shows in them.
- **Carousel card:** edit only that card; the card keeps the Story Bible anchors word for word (`lyra-carousel`).

### Video

**The main way: fix the picture, then generate the clip again.** A clip is not edited directly. The image the clip is made from is fixed by the Nano Banana Pro edit above, compared with the old one, and then the clip is generated again from the fixed image with the same prompt. The image holds the look (person, outfit, place, light); the motion is a new take. Say so in the plan: "the look stays, the movement will be a new take".

1. **The problem is in the image the clip is made from** (the keyframe, the phone shot, the character): edit that image on Pro, compare, then generate the clip again from the fixed image: on Seedance 2.0 as the first frame (re-pointed to the new result, `../lyra-video-ad-generation/references/consistency.md`), on Seedance 2.5 as the reference in place of the old one. The clip's prompt stays word for word, except the words of the change ("grey hoodie" → "moss-green knit sweater"); the same model, duration, ratio, resolution and sound settings.
2. **The problem is only in the clip** (the image is right, the clip got the sweater wrong, a background object appeared): take the frame of that shot (Lyra's `extract_frames`, an image node action, up to 10 timestamps; or the keyframe if the shot has one), edit the frame on Pro, compare, and generate the clip again from it on Seedance 2.0 frames with the same prompt. Clips made from references only (Seedance 2.5): fix the element in the prompt and generate a new take with the same references; the look stays, the details of the frame can shift.
3. **A shot inside a multi-shot clip:** offer the insert in the plan, recommended for a small fix:
   - **A. Insert clip (recommended):** take the shot's frame (`extract_frames`), fix it on Pro, generate a new short clip only for that shot from it (a frame model, the same anchors, the shot's length from the script), and lay it over the original in the Video Editor at the shot's time. The rest of the ad stays exactly as it is. Cheaper.
   - **B. New take of the whole clip:** the fixed prompt for the whole clip. Every shot is generated again and can come out different, the good ones too. Costs the whole clip.
4. **A glitch in motion** (fingers merging while moving, morphing, a jump): a new take of that clip or an insert, with the hand action simplified and the constraint line; for continuity across the cut, start from the last frame of the clip before it (`extract_frames`) on a frame model.
5. **Text and logo in a video are cheaper in the edit.** On-screen text and captions live in the Video Editor: fix them there for free (`lyra-video-editor`), never regenerate a clip for them. A warped logo in a clip → the uploaded logo laid over that moment as an image layer, or the moment covered by the end card. Wrong phone screen text → a UI insert (`../lyra-video-ad-generation/references/app-ui.md`), or the user's screen recording as a layer: the phone shot on Pro with the screenshot connected, laid over the moment.

**Backup: a reference video** (only when the movement itself must stay exactly: a perfect take, a long gesture, lip sync that must not change). A new video node with the finished clip connected as a reference video ([Video1]) and, when the new element must look a certain way, the fixed image as [Image1]. The model watches the old clip and generates a new one that repeats its motion, camera and timing with the one change:
   > In [Video1], replace only her grey hoodie with the moss-green knit sweater from [Image1]. Keep the same person and face, the same hand movements, camera movement, timing, lighting and background exactly as in [Video1].
   It is still a generation and costs a clip of the same length. Models: Seedance 2.5 (reference videos up to 30 s in total) or Seedance 2.0 (up to 15 s), same duration, ratio and resolution. One change per run; small artifacts can appear next to the changed area. Offer it only as a second option in the plan, after the main way, and say it is not tested yet. *Not tested in Lyra yet (lyra-fix-test-plan F05, F08): whether a video can be connected to a video node through the tools, and how much the model keeps. If the test fails, this route is removed.*

**Talking clips (UGC, dialogue, in-clip speech).** A new take of a clip with speech makes the voice, the lips and the line again, and can bring music inside the clip back. So:
- a change off the face (outfit, background, prop) → the main way (fix the frame, new take) with the same line word for word, the same voice description and the no-music sound line (`../lyra-video-ad-generation/references/audio.md`); check the line still fits the length at a calm pace; if the voice must stay exactly, the backup reference video, and keep the original clip's sound in the Video Editor when the lips still match;
- a changed line → a new take of that clip (in-clip speech), or only the VO node (separate voiceover), then the Video Editor and the captions again.

### One element in several nodes

The sweater in three scenes, the logo on four cards: edit every node that shows it, with the same words in every prompt, in one fix round. Then compare the results with each other, not only with the old ones: the same sweater (color, knit, collar) in every scene. One of them differs → one more edit of that one, with the others as references for the element.
