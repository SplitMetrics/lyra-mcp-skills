# Building versions in Lyra

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`.

| If the source is | Best approach (graph) | Models |
|---|---|---|
| **A Lyra workflow with a finished creative** (default) | **one variation per version** (below): `create_variation` copies the whole canvas with its results → `switch_variation` → `update_node` only on the nodes that carry the changed layers (layer map below) → rerun only those and what depends on them → Video Editor | as the original |
| The scene must stay exactly as in the original except the changed layer (strict mode A) | in the variation, a **frame swap** image node: the copied frame (still holding the original result) + the new element (portrait, outfit, car, room) → the clip takes the swapped frame instead of the old one | nano-banana-pro · as the original |
| A workflow on frame models (Seedance 2.0) | as the default; the new or swapped frame becomes the clip's first (and last) frame, linked right after it has a result and the user selected one. An original made on another video model: the versions are built on Seedance (2.0 frames, 2.5 for people), said once in the plan, since the control was made on another model | nano-banana-pro · seedance-2.0 |
| A version that needs its own workflow (another app or client, shared separately) | the workflow menu (⋮ next to the name) → **Save as a new workflow**; no MCP tool does this, so ask the user to click it (or do it in their browser if they allow), then work there as in the default row | as the original |
| **A finished video, the person speaks** | frames + transcript → the new portrait and world frames (frame swaps on the key frames) → **one Seedance 2.5 clip** with them as references, the speech in quotes (same or audited lines), the shot plan from the breakdown as "cut to" with lengths → optional: the original video as **[Video1], editing reference only**, when the timing must match closely (it can leak the old person or place: check) → Video Editor with the original's music, end card and UI inserts, if the user has the files | nano-banana-pro · seedance-2.5 |
| A finished video, no speech or a separate VO, the movement matters (a walk, a dance, a gesture) | new portrait → **Seedance 2.5** with the portrait and the original video (the user's own footage) as references; the movement comes close, not exact: say it in the plan → VO and music in the Video Editor | seedance-2.5 · elevenlabs/v4 |
| Voice or language only, with a separate VO | the cheapest version: a new VO node or voice (`list_voices`), the text in the new language if needed, new captions; no images or clips rerun | elevenlabs/v3 |
| Hands only (POV) | the hands are the person: skin tone, age of the hands, nails, rings, sleeves, watch; plus the surface and props under them; UI on screen → Seedance 2.0 frames | nano-banana-pro · seedance-2.0 |
| Car formats (car vlog, parked confession) | the car is a strong layer on its own: class, age, interior, what lies on the seat; swap it on the frames, keep the person and the mount | nano-banana-pro · seedance-2.5 |
| Two people | vary one or both, each with its own card and voice anchor; lines tied to [ImageN] | seedance-2.5 |
| A stylized character or mascot | a new original character, outfit or world in the same style family; the brand's own mascot is never replaced without the user's yes (it is brand identity) | nano-banana-pro · seedance-2.0 |
| A talking head node in the original | rebuilt as a talking clip: new portrait and background as references, the same lines in quotes, the voice anchor | nano-banana-pro · seedance-2.5 |
| A new market | mode B: person, setting, market markers, voice and language; the speech written in that language; screenshots or a screen recording of the localized app for the phone moment | seedance-2.5 |
| Many versions, tight budget | the changed images for all; clips only for the 1 to 2 the user picks; cheapest layers first | nano-banana-pro · seedance-2.5 |

### Variations: the way to make a version

In Lyra every version of a finished creative is a **variation** of its workflow: the **Create variation** button above the canvas (the `create_variation` tool) duplicates the whole space (every node, prompt, connection and result) into a new version. The original stays **Main** and untouched as the control; the change is written into the copy.

**Make a variation when:** the Brand Kit has two or more audience segments (one variation per segment) · the user wants another language or market · a person, wardrobe, setting or prop test · a fatigued winner gets a new look · the user names a change ("same, but a man in his 40s", "same, but in a car"). One variation = one version (one layer in mode A, one bundle in mode B).

**Step by step:**
1. `list_variations` → find the original (the main one, unless the user names another). Rename it if needed: `rename_variation` "V1 · Dana · office workers (control)".
2. `create_variation` with `copy_from_variation_uuid` = the original and `title` = code, what changed, segment, language: "V4 · Ana · nurses · EN", "V3 · stairwell · office workers · EN". The copy carries the original's results, so everything that doesn't change is already there and never reruns.
3. `switch_variation` to it (Lyra renames the workflow after the main variation; tell the user which one is open), then `get_workflow`.
4. Write the change in with `update_node`, only on the nodes that carry the changed layers (layer map below). Everything else stays word for word. Another segment or market with its own kit → `assign_brand_kit` on this variation (each variation has its own).
5. Read the price on the nodes that will rerun and put it in the approval message (`lyra-workflow-steps` Step 6: one question, then run everything). Unchanged nodes keep the copied results.
6. Repeat from step 2 for the next version (always copy from the original, not from another version).
7. When done, always `switch_variation` back to the original (it stays main, the control), and say which variation holds which version.

### The layer map: which nodes to update, what to rerun

| Layer changed | `update_node` on | Rerun |
|---|---|---|
| Person | the character node (new card, opening with "A different person from the original:"); the identity line in every image and clip that shows the person; the voice anchor | character → images with the person → clips → Video Editor |
| Wardrobe and styling | the outfit and styling in the character card; the same words in every image and clip prompt that names the outfit | character → images with the person → clips → Video Editor |
| Setting and background | the environment line in the character node (if it shows the place) and in every image and clip prompt | every image and clip that shows the place → Video Editor |
| Props and vehicles | the prompts of the scenes where the prop appears | those images and clips → Video Editor |
| Time, season, light | the light and time line everywhere; wardrobe if it follows | every image and clip of the scene → Video Editor |
| Market markers | the environment details everywhere they show | those images and clips → Video Editor |
| Voice and language | the voice anchor and the audited lines in clips with speech; or the VO node's voice and text | native speech: the clips with speech; separate VO: only the VO → Video Editor; captions in the editor |
| Polish and palette | the style line everywhere | almost everything |

After `update_node`, `get_workflow` on the variation and search every prompt for the old value (the old name, the old outfit, the old room): one forgotten node puts two worlds in one ad.

### The portrait: Lyra's Character Generation rules

When the person or the wardrobe changes, the new character follows the rules of Lyra's own **Character Generation** node, so it feels like a real person from Instagram Stories or TikTok. If the canvas has a Character Generation or Character Brief node (from a template), `update_node` its prompt (the tools can't create these nodes); otherwise the character is an Image Generation node (Nano Banana Pro) with a prompt written to the same rules:

- **Natural, not polished or "model-like"**; slightly imperfect: skin texture, asymmetry, natural posture.
- **Looks directly into the camera**: selfie or front-facing POV.
- **A believable real-life place tied to the product context** (the pain moment), not a staged production.
- **No text** in the image: no captions, no watermark; text is added in the Video Editor.
- **Matches the scene context**: pose, expression and framing fit the scene; the identity stays.
- **Framing by shot:** full body for lifestyle, action or environment (with footwear) · waist up for conversational, product-holding or testimonial · close-up for emotional hooks, reactions, hero frames.
- **Expression by the scene's mood:** excited or caught for a hook frame, thoughtful or tired for the problem, relieved or confident for the solution.
- **Framing by ratio:** 9:16 → the person in the central 65%, space for text top and bottom · 1:1 → waist up, centered · 4:5 → like 1:1 with a little more vertical space · 16:9 → full body or environment, off-center on the thirds.
- **The user's direction comes first** (scene, pose, expression, outfit, place).

### Frame swaps (when everything else must stay exactly)

Rerunning from the changed node down usually gives the same scene with the new element, because every other word of the prompts is unchanged. When the rest must stay exactly as in the original (strict mode A, or a finished video as the source), swap inside the frame itself:

- **Person swap** (keep the world, change the person): portrait first (by the rules above, as two nodes A and B, `../lyra-video-ad-generation/references/consistency.md`; the user picks), then one Image Generation node per key frame with the original frame (in a variation: the copied frame, before it is rerun) and the new portrait connected.
- **World swap** (keep the person, change the outfit, room, car, prop or light): one Image Generation node per key frame with the original frame connected, plus a reference image of the new element if there is one; the prompt keeps the person, pose, framing and phone exactly and changes only the named layer.

Check every swapped frame for **bleed** (traces of the old face, outfit, room or car), hands, the phone and the screen. Bleed → rerun with the "change only…" line moved to the start; still there after two tries → describe the scene in words and generate it fresh with the new element as the only reference for that layer.

### Voice

- **Native speech** (Seedance 2.5): rewrite the voice anchor for the person and market; keep the pace, so the timing holds.
- **Separate VO:** a new voice from `list_voices` (language, accent, gender, age, use case) with the same or audited text; check the real audio length (~1 s shorter than the video).
- **Exact words or a fixed brand voice:** a VO in the new language, then the speaking shots on a Talking Head node with that VO; Seedance with the VO as an audio reference still changes words (`../lyra-video-ad-generation/references/audio.md`). Brand words stay as given in every language.

**Connections.** A variation copies the original's connections, so the graph already runs end to end. Only new nodes need links (`lyra-workflow-steps` Step 4): a frame swap node → the clip instead of the old frame; a swapped frame on a frame model, right after it has a result. The "Variation map" and "Variation sheet" text nodes are notes for the user: they don't feed generation; consistency comes from the images connected as references plus the anchors written into every prompt.

**Layout and labels.** Each variation keeps the original's layout, Sections and order, so the user can flip between versions and see the same canvas. Put the "Variation map" and "Variation sheet" notes in the original's Sources Section before creating the variations, so every variation carries them. Relabel the nodes that changed with the version code: "V4 Ana: character", "V3: stairwell (frame)", "V4 Ana: clip", "Final: C1 · V4 nurses".

### Localizing a finished ad

Another market or new faces for an ad that already exists (the user's video or a Lyra workflow):

1. **Analyse it in Lyra first** (Creative Analysis node): every scene with its start and end, what is said, who is on screen, the screens and any text.
2. **A scene table** for approval: per scene, what changes (speech and language, the person, screens, on-screen text) and what stays. The timing of every scene stays as in the original.
3. **Build per scene,** each with its own keyframe or frame swap and its own clip of the original length: the new person from the casting, screens from the app's real screenshots in the new language (`lyra-image-translation` for text on them), speech in the new language with brand words kept as given. Never the whole ad in one generation: one long run drifts and can't be fixed in parts.
4. **Scenes that don't change** are reused from the original, cleaned by the rules in `lyra-video-editor` → Reusing the user's footage (no old captions or old-language UI).
5. **The edit:** the original's order and timing, new captions in the new language, the end card localized; one Video Editor per language, each in its own variation.

