# Building it in Lyra, run order, prompt rules

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-static-image-generation/references/models.md`.

| If the image is | Graph | Models |
|---|---|---|
| **A static with a simple layout, small steps (default)** | approved source (selected result) → **Image Resize node** with the ratios of that route (listed values), the instruction filled from the Resize sheet when the field is reachable → one output per ratio → check → misses fixed with a Pro recompose node for that ratio | nano-banana-pro |
| **A person, a face or hands large in the frame; the hero ad; an orientation flip with several text blocks** | approved source → **one Pro recompose node per ratio** (the ratio set in the node, 2K), the source connected as [Image1] | nano-banana-pro |
| **An image with app UI** (phone shot, UI card, in-app proof) | approved source as [Image1] + the screenshot upload as [Image2] (+ the logo as [Image3]) → one Pro recompose node per ratio, 4K when the screen must be read → word-by-word screen check | nano-banana-pro |
| **The source was built in this workflow and the layout changes completely** | **one Pro rebuild node per ratio**: the original prompt with only the layout part rewritten for the ratio, the same references connected, the approved image as a style reference ("[ImageN] is a style reference only: copy its palette, light, type style and grading; not its layout") | nano-banana-pro |
| **A carousel** (N cards) | per card the same route and the same plan; rebuilt sets through the split pipeline of `lyra-carousel` (the script's layout lines rewritten once for the ratio, the anchors unchanged) | nano-banana-pro |
| **1.91:1** (link ads, Google landscape) | Route A or B at **16:9** with the top and bottom ~4% clear → the designer (or the export step) trims to 1200×628 | nano-banana-pro |
| **Banners and strips** (4:1, 8:1, 1:4, 1:8) | the inventory decision with the user → **Image Resize node** at the strip ratio with the strip plan → check at the banner's real size → the designer trims to exact pixels | nano-banana-2.1 (Pro has no strip ratios) |
| **An end card or text card for a video** | Route B (or A for a plain card) at the video's ratio; the store badge stays a layer in the Video Editor, never generated | nano-banana-pro · video_composer |
| **Store screenshot sets** | `lyra-ui-motion-video` (Store screenshot sets); exact pixels by the designer | nano-banana-pro |
| **Pixel-exact asset** (legal-approved pack shot, logo lockup) | Route D: a plain crop or the designer's canvas; no generation | — |
| **Languages × sizes** | languages first at the master ratio (`lyra-image-translation`), approved, then each language resized here; count languages × ratios and say the total before running | nano-banana-pro |
| **Many images, many ratios, tight budget** (only when the user picks the cheaper option in the quiz) | Route A on Nano Banana 2.1 at 1K for every image, one node each → only the misses get a Pro node; images with a person or UI stay on Pro | nano-banana-2.1 → nano-banana-pro |

**Plan example** (`lyra-workflow-steps` Step 2 table, fictional budgeting app Coinly, one approved 4:5 static, full Meta set + 1.91:1, each ratio in its own variation):

| # | Node label | Node · model · key settings | Inputs (role) | Stage |
|---|---|---|---|---|
| 1 | Resize sheet | user text (note) | — | — |
| 2 | Ad C1: day-20 POV · 4:5 (approved) | image · nano-banana-pro (existing) | — | — |
| 3 | Screenshot: check-in | upload image (existing) | — | — |
| 4 | Logo | upload image (existing) | — | — |
| 5 | C1 · 9:16 · Stories + Reels | image · nano-banana-pro · 9:16 · 4K | 2 ([Image1] source), 3 ([Image2] screen), 4 ([Image3] logo) | 1 |
| 6 | Resize C1 · 1:1 | image resize · google/nano-banana-pro · 1:1 | 2 | 2 |
| 7 | C1 · 16:9 for 1.91:1 | image · nano-banana-pro · 16:9 · 2K | 2, 3, 4 | 2 |

Node 5 is the pilot (the person and the readable screen make it the hardest); node 6 is a small step on Route A; node 7 is a flip on Route B, trimmed to 1.91:1 at export.

Stages for resizing: **1** = the pilot ratio · **2** = the other ratios · **3** = designer trims and exports.

**Canvas.** **Each ratio lives in its own Lyra variation** (`create_variation` from the original, `switch_variation` into it, named by the ratio, e.g. "9:16 Stories + Reels"); the main variation keeps only the master. Inside a ratio's variation: Section "Sizes" to the right of the copied ads, the Resize sheet note first, then one node per source image at that ratio. So an Image Resize node gets one ratio, in the variation of that ratio. Labels with the ratio and placement: "C1 · 9:16 · Stories + Reels", "Resize C1 · 1:1", "C1 · 16:9 for 1.91:1". The approved images are never edited or overwritten.

## Run options (resize)

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option:

| Option | Runs | Results | Credits | Time |
|---|---|---|---|---|
| **A. Pilot ratio (recommended)** | the hardest ratio of the set (usually the flip or the 9:16 with a person or a screen), every image | one ratio: shows whether the plan, the route and the safe zones work | {x} | ~1 min |
| B. Whole set | every ratio of every image (Resize nodes + Pro nodes) | the full size set | {x} | ~1 to 3 min |
| C. Everything | languages × ratios | the full multi-language size set | {x} total | ~3 to 5 min |

- Recommend A when there are more than two ratios, any orientation flip, a person or a screen: a fix found on the pilot goes into the plans of the other ratios before credits are spent on them.
- C has no pause to check: a dropped element or a wrong letter repeats in every format. Only when the user accepts that.
- Route A charges one generation per ratio even when only one ratio failed; the fix goes to Route B for that ratio only.

## Prompt rules (resize)

| Node | Write | Avoid |
|---|---|---|
| Resize sheet (text) | per image and ratio: placement, move, route and why; the element inventory with priorities and exact texts; the layout plan per ratio with shares and safe zones; the fit check | prompts meant for the model; changed words |
| Image Resize node | ratios from the model's list only; the source connected without a role; a label with the image and the ratios; the instruction (when the field is reachable): the primary element, the layout plan per ratio, the exact texts, the screen and logo to keep unchanged, the placement's safe zone, "nothing dropped, nothing added" | unlisted ratios (`1.91:1`, `2:1`); several sources into one node; a long brief (the node already has the 8 rules) |
| **Pro recompose** | "Recompose [Image1] for {ratio in words}." → each input's job → the **keep list** (every element by name, every text in quotes, the person, the screen, the logo, palette, light, grading, type style) → the **layout plan** zone by zone with shares → what is extended and how (the same background, seamless) → the safe zone → "The only text in the image is …" → "Do not add, remove, restyle or improve anything." → a short "Avoid …" line | re-describing the scene as a new one; "make it better"; new text; two changes at once (a ratio and a new headline) |
| Rebuild (Pro) | the original prompt word for word with only the layout part rewritten for the new ratio; the same references with their jobs; the approved image as a style reference with its job stated | a new scene, new texts or a new style by accident; the approved image as a layout reference (it pulls the old layout back) |
| Canvas extension (Pro) | "Extend the canvas of [Image1] to {ratio}: keep the original image unchanged in the center, continue the background … seamlessly; add nothing" | moving or redrawing the original part |

**Pattern: instruction for the Image Resize node (Route A, ratios 9:16 and 1:1).**

> Primary element: the woman and the phone. Keep every element and every text exactly. 9:16 (Stories and Reels): extend the dark wall above and the duvet below; headline "Day 20. Money's gone." just below the top 15%, left-aligned, same size; the woman and the phone in the middle; the CTA line "Try it this week →" and the app icon above the bottom 30%; nothing in the top 14% or the bottom 30% but background. 1:1: tighten the gaps; headline at the top, the woman and the phone centered, the CTA line and the app icon at the bottom with even margins. Keep the phone screen unchanged. No new text.

**Pattern: Pro recompose, 4:5 → 9:16 (Nano Banana Pro, ratio 9:16 set in the node).**

> Recompose [Image1] for a vertical 9:16 Stories and Reels ad. [Image1] is the approved app ad. [Image2] is the app screen: the phone shows it exactly as supplied, every word and number unchanged: "Today's check-in", "20 sec", "Start". [Image3] is the app icon: place it exactly as supplied. Keep exactly: Mia, her face, curly hair, grey hoodie and pose, the phone in her hand, her bedroom in the evening, the warm lamp light from the right, the colors, the grading, the headline "Day 20. Money's gone." in the same heavy white sans-serif, left-aligned, and the lime #C6F432 CTA line "Try it this week →". Layout from top to bottom: 0 to 14%: the dark wall, extended, nothing else · 15 to 28%: the headline, the same size as in [Image1] · 28 to 64%: Mia and the phone, the screen front-facing and large · 64 to 70%: the CTA line, centered · 70 to 72%: the app icon, small, centered · 72 to 100%: the grey duvet and the noodle cup, extended, no text. The extended areas continue the same room, texture and light seamlessly. The only text in the image is the headline, the CTA line and the phone screen. Do not add, remove, restyle or improve anything. Avoid: cropped hands or head, a second person, duplicated objects, new text, a changed screen, sharpened or retouched skin.

**Pattern: Pro recompose, 4:5 → 16:9 for a 1.91:1 link ad (Nano Banana Pro, ratio 16:9 set in the node).**

> Recompose [Image1] for a horizontal 16:9 ad that will be trimmed to 1.91:1: keep the top 4% and the bottom 4% free of anything important. [Image1] is the approved app ad. [Image2] is the app screen: show it exactly as supplied. [Image3] is the app icon: exactly as supplied. Keep exactly: Mia, her face, hair, hoodie and pose, the phone and its screen, the bedroom, the lamp light from the right, the colors and the grading, every text and its type style. Layout, two columns: left column, 8 to 45% of the width: the headline "Day 20. Money's gone." on two lines, left-aligned, the same heavy white sans-serif, then the lime #C6F432 CTA line "Try it this week →" under it, then the app icon, small, at the bottom of the column, all on the dark wall extended to the left · right, 45 to 95% of the width: Mia and the phone on the right third, the screen front-facing. The extended wall continues the same texture, color and light seamlessly. The only text in the image is the headline, the CTA line and the phone screen. Do not add, remove, restyle or improve anything. Avoid: text over Mia or the phone, a shrunken Mia, new objects, new text, a changed screen.

**Pattern: canvas extension for the designer (Route D, Nano Banana Pro).**

> Extend the canvas of [Image1] to a vertical 9:16 frame. Keep the original image exactly as it is, unchanged, in the center. Continue the dark bedroom wall above and the grey duvet below seamlessly: the same texture, color, grain and the warm lamp light from the right. Add nothing: no objects, no text, no people.

**The 6 rules that matter most here:** (1) plan first: the Resize sheet (inventory, priorities, layout per ratio) approved before any run; (2) recompose, don't crop: every element kept, the primary element first; (3) words, style and colors identical, only positions change; (4) the placement's safe zones, Reels stricter than Stories; (5) the route per image and ratio: A for simple and fast, B for people, screens and flips, C for a new arrangement, D for pixel-exact and unlisted sizes; (6) every ratio checked element by element, letter by letter, before upload.
