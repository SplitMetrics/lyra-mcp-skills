# Analysing the reference

## Step 1a: analyse the reference

The result is always one **teardown** with two layers, saved in the user text node "Reference teardown":

- **Layer 1, creative classification:** one JSON object in the team's static ad analysis standard (`references/static-analysis-standard.md`; the same standard as Lyra's "Ad creative analysis (image)" prompt). It says what the ad **is**, in fixed categories the team can compare across many ads.
- **Layer 2, production breakdown:** what Claude needs to **rebuild** it: the layout map with zone shares, text hierarchy and word counts, subject, style, the bet, why it works, the don't copy list. Layer 1 alone isn't enough for a remake.

### Order of evidence

- **The image is the source of truth.** Ad copy (title, caption, body, description) only fills gaps not visible on the image and never overrides what the image shows.
- Every field rests on evidence. Nothing is invented: a gap in layer 2 is written "not readable" or "not visible"; in layer 1 the source field says `inferred` where the schema allows it.
- Look at the whole image before classifying: the visible headline or hook text, the layout and spatial composition, the main objects, subjects or characters, UI elements, lists, panels, charts, the CTA button, the amount of text against imagery.

### Path 2: Claude's own analysis (default for statics)

Claude can see images, so this is the default and costs no credits.
- **The file is in Claude's environment** (attached in the chat, or staged from a connected folder): open it and look at it directly.
- **Small text:** crop and enlarge the zone before transcribing (a short script, for example PIL: `img.crop((x0,y0,x1,y1)).resize((w*3,h*3))`), or ask the user for a sharper original. Never guess a word: write "not readable" and ask.
- **Zone shares:** measure the zones in pixels (top and bottom of each block divided by the image height), so the layout map has real numbers, not impressions.
- **Colors:** the 2 to 3 dominant colors as hex from the pixels, most dominant first (a short script: downscale, k-means with 3 to 5 clusters, sort by pixel count, drop near-duplicates).
- **No file, only a description:** ask for the image. A static can't be copied from a description.

### Path 1: Lyra's Creative Analysis node

Lyra's analysis node, **Creative Analysis** (action `pattern_import`), can take an image. The MCP tools can **create**, run and read it (`create_pattern_import_node`, any text model from `list_node_configs`; the prompt asks for the fields of `references/static-analysis-standard.md`).
1. `get_workflow` on the user's workflow: a Creative Analysis node on the canvas → connect the uploaded reference to it if it isn't (`connect_nodes`), read its price next to Run, say it, run it after a yes, read the output.
2. No such node → create it next to the uploaded reference and connect it, when the user wants Lyra's own breakdown next to Claude's; otherwise Path 2 alone (Claude sees images well).
3. **Output already in the standard** (Reference L) → becomes layer 1 after a check: exact property names, exact enum values, all required fields, `visual_summary` first, `cta_custom_text` when `cta_type` is `custom`, 2 to 5 `key_claims` in the claim format, 2 to 3 hex colors, no extra properties. **Output in another shape** (Lyra's Creative Anatomy: Source, Structure, Message, Execution, Concept Summary) → map it into the standard; fill what it doesn't say from Path 2.
4. The node's output is a source, not the new static. The rewrite is still written by Claude, by this skill's rules, from the Brand Kit.

### Layer 1: creative classification (JSON)

Written exactly by Reference L: one valid JSON object, the schema matched literally (exact names, exact enums, no additional properties, all required fields), `visual_summary` first, `key_claims` in the format `"[exact element from creative] — [why it works / what it communicates]"`, `cta_custom_text` when `cta_type` is `custom`, `color_palette` 2 to 3 hex codes. In a pipeline that expects the raw object, return only the JSON, nothing before or after it. In this skill the JSON goes into the "Reference teardown" note, and the user gets a short readable version in Step 1c.

### Layer 2: static production breakdown (template)

Short, factual, one line per field, in the same note under the JSON:

1. **Header:** platform and placement · ratio and pixel size · single image or carousel (number of cards) · whose ad (internal only) · how long it has run, if known.
2. **The bet (one line):** "They bet [segment] will [action] because [reason] (the concept), told through [angle: mechanism and format]." This is what we copy.
3. **Layout map** (the heart of a static copy), top to bottom and left to right:

| Zone | From → to (% of height) | What is in it | Exact text | Type: weight, size feel, case, color | Notes |
|---|---|---|---|---|---|
| 1 | 0 → 22% | chat: user bubble right, app bubble left | "…" / "…" | rounded sans, regular, white on grey / on pink | bubbles stylised, not iOS |

4. **Reading order:** what the eye reads first, second, third (and why: size, contrast, position, a face).
5. **Text hierarchy and budget:** each block (hook, headline, subline, rows, CTA) with its word count; total words; share of the frame covered by text.
6. **Visual elements:** the hero (person, mascot, product, phone, chat, table, result) · props · background · light and camera if it's a photo (phone-real or camera-real, lens feel, light source).
7. **Style:** `visual_production` in words, palette, typography style, level of polish, what makes it look native or designed.
8. **The app in the ad:** UI shown or not, which screen, phone or flat card, the result shown, how much of the frame.
9. **CTA and offer:** button text, shape, color, position; offer if any.
10. **Their claims** (from `key_claims` and anything else on the image), listed so we never reuse them.
11. **Why it works:** 2 to 3 short reasons.
12. **Don't copy list:** the identity of this ad by name (their app name, mascot, slogan, illustration style, photo, palette, typeface, exact layout trade dress).
13. **Can't be reproduced truthfully:** what depends on something the user doesn't have (a real review, a rating, a personalised number, a feature, a physical product, a celebrity) and the nearest truthful version.

### Carousels

- **Layer 1 per card:** one JSON per card (the standard reads one image), `format: "carousel"` on each, in the card order.
- **Layer 2 for the set**, plus a **card list:** # · role (hook, problem, feature, proof, offer, CTA) · main visual · exact text · what carries over between cards (the shared anchors: background, type, persona, frame).
- What makes the set work: card 1 is the hook and must stand alone; the swipe promise ("3 reasons…", a story to finish); the last card closes with the CTA. These are mechanism; copy them.
- Remake: the same number of cards and the same role per card. Adaptation: the number may change (2 to 10), the arc stays.

### Several references

1. One teardown per reference (layer 1 and a short layer 2 each), labelled R1, R2, R3.
2. A **pattern sheet** (user text node "Pattern sheet"): the layer 1 fields they share (that shared part is the mechanism the category bets on), what varies between them, which one runs longest. Example: "all three: `hook_type: question`, `composition: chat_ui_layout`, `visual_production: illustration_vector`, CTA as a custom plan button; varies: mascot, palette, offer".
3. The copy is built on the pattern: usually mode B (the shared mechanism in our own execution), or mode A of the strongest single reference. Say which, in one line.
4. Never stitch elements of several competitors into one ad (a headline from R1, a layout from R2, a mascot from R3): that copies three identities. Take the shared mechanism, execute it once in the brand's look.

### Static from a competitor video

When the user wants a static from a competitor's video ad (to test the same concept across placements):
1. **Frames:** with the video file in Claude's environment and ffmpeg: frames every 1 s, plus about 2 per second in the first 3 s (`ffmpeg -i ref.mp4 -vf "fps=1,scale=1080:-1" frames/%03d.png`); without a shell, ask the user for screenshots of the moments they like (at least the first frame, the proof moment, the end card).
2. **Pick the key frame with the user:** usually the hook frame (the first frame, the thumbnail), the proof moment (the result on screen, the reaction), or the end card. Recommend one in one line.
3. **Analyse the key frame with Reference L** (`format: "static_image"`), plus a one-line summary of the video's arc in layer 2, so the static keeps the video's bet. The full video teardown, if the user wants a video too, is `lyra-copy-competitor-ad`.
4. A frame is not a static ad yet: it usually has no headline and no CTA. The copy adds the headline (the video's on-screen hook text, rewritten; 8 to 14 words as in the video, shorter only when the layout's text budget needs it) and a CTA line from the kit, in clean zones.
