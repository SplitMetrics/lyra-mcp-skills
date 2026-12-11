# How to think about a resize, and the Image Resize node

## How to think about a resize

**What changes and what never does:**

| Changes | Never changes |
|---|---|
| the canvas (ratio, size) | the elements: product, person, phone and screen, headline, subline, CTA, logo, offer badge, background |
| where each element sits, its scale relative to the frame | the words: every text identical, letter for letter (line breaks may move, words may not) |
| how much background is visible (extended, never invented as a new place) | the style: palette, light, color grading, shadows, photo treatment, illustration style |
| the reading order **only** when the new shape forces it (side by side → top to bottom) | the type: font weight, color, style, case |
| the line breaks of a text block | the visual hierarchy: the primary element stays the most prominent |
| | the identity of people, the product, the logo, the UI |

**Four kinds of moves** (decide which one each ratio is, it picks the route):

| Move | Examples | What happens | Risk |
|---|---|---|---|
| **Small step** | 4:5 ↔ 1:1 · 4:5 ↔ 3:4 · 1:1 ↔ 5:4 | the same layout, a little more or less room; gaps tighten or open, the background extends a little | low: a Resize node usually does it |
| **Add height** | 4:5 or 1:1 → 9:16 | the layout stays vertical, the canvas grows up and down; text moves into the new safe zones, the background extends above and below | medium: the 9:16 UI zones push text and CTA inward |
| **Orientation flip** | 9:16 or 4:5 ↔ 16:9 / 1.91:1 · 1:1 → 16:9 | the layout is rebuilt: stacked ↔ side by side, text moves from top / bottom to a side column, the hero moves to a third | high: the model may crop, shrink the text or drop an element |
| **Extreme strip** | → 4:1, 8:1 (banners), 1:4, 1:8 (skyscrapers) | only a row (or a column) of elements fits: hero + headline + CTA side by side | very high: not every element fits; a user decision (below) |

**Extension or recomposition.** Two ways to fill a new frame, often together:
- **Extension (outpainting):** the canvas grows and the new area continues the source background (the same wall, sky, duvet, gradient, texture, light). Best when the source has calm background at the edges.
- **Recomposition:** the elements move and rescale inside the new frame (the headline from the top band to a left column, the CTA under the headline). Needed whenever the new shape doesn't fit the old arrangement.

**Primary element first.** Before planning, name the one element that carries the ad (a face, the phone with the screen, the product, the big headline). In every ratio it stays the most prominent: it gets the space first, then the headline, then the CTA, then the rest.

**Final test for every ratio:** put the new image next to the source at phone size. Same ad at a glance? Every element there, every word identical, the same look? The hero still the first thing you see? Nothing under the platform's UI, nothing jammed against an edge?

---

## Lyra facts: the Image Resize node (Oct 2026)

From `list_node_configs` and the MCP tools; re-check at the start of every build.

- **Action** `image_resize` on the image node type; Lyra's preset model is `google/nano-banana-2.1` (Dec 2026). **We set `model_name` to `google/nano-banana-pro`** for every ratio Pro lists (1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9). If the node refuses Pro, say so and make that ratio as a Pro recompose (Route B). Nano Banana 2.1 only for the strips. Nano Banana 2.1 parameters: resolution 1K / 2K / 4K (default 1K); aspect ratio `match_input_image`, `1:1`, `1:4`, `1:8`, `2:3`, `3:2`, `3:4`, `4:1`, `4:3`, `4:5`, `5:4`, `8:1`, `9:16`, `16:9`, `21:9`.
- **Tool:** `create_image_resize_node` (workflow_uuid, `aspect_ratios`, `model_name`, label). Then `connect_nodes` source → resize node **without a role**. One output per ratio. It generates nothing until `run_node`.
- **Ratios Lyra does not list:** **1.91:1** (Meta link ads, Google App and Display landscape), 2:1, 6:5 (300×250 is 1.2), 9:19.5 (App Store 1290×2796), 6.4:1 (320×50), any exact pixel size. Build the nearest listed ratio with the crop margin planned in (Placements table) and let the user's designer trim it, or ask for the user's own ratio list. Never send an unlisted value to the node.
- **Extreme ratios** (`1:4`, `1:8`, `4:1`, `8:1`) exist only on Nano Banana 2.1 and 2, not on Nano Banana Pro: strips and skyscrapers go through the Resize node (Route A) or the designer (Route D).
- **Whether the resize node shows resolution and an instruction field** is checked after creating it (`get_workflow`). When it shows resolution, set **2K** (4K when the image carries small text or a screen to read). When it has a prompt field that `update_node` can fill, the instruction from the Resize sheet goes there (pattern below). Write in the project notes what the first build shows, so the next build skips the check. No field reachable → Route A runs on the node's own rules, and anything that needs exact placement goes through Route B.
- **The source must have a result.** If the image node made several, the user selects one in Lyra first; the resize uses the selected result. If the source is regenerated later, the resized images are stale: rerun them.
- **The node re-renders the whole image generatively.** It extends and recomposes; it does not crop pixels. So the person, the screen, the logo and every letter are redrawn and must be checked again in every ratio. For pixel-exact assets (a legal-approved pack shot, a logo lockup, a store screenshot), say so and use Route D.
- **What the node does: its system prompt** (Lyra's `Image resize` system prompt), in short:
  1. **Preserve all visual elements:** product, headline, CTA, logo, offer badge, background, people; nothing dropped, cropped out or omitted.
  2. **Reorganize the layout for the new ratio:** wide → tall stacks the elements vertically, moves text from the sides to the top or bottom and gives the product more vertical space; tall → wide spreads the elements horizontally so text doesn't crowd the product.
  3. **Respect platform safe zones:** 9:16 Stories and Reels: top 15% and bottom 20% are UI overlay zones, all critical content (headline, product, CTA) in the center 65% · 4:5 Feed: the full frame is generally safe · 1:1 Feed: center-weighted, balanced on all sides · 1.91:1 link ads: little vertical space, the product and headline first, the CTA visible.
  4. **Maintain visual hierarchy:** the most important element (product, face, headline) stays the most prominent; secondary elements don't compete.
  5. **Preserve style and colors exactly:** palette, light, grading, shadows, photo treatment; an extended canvas matches the source background seamlessly (texture, color, light); no new colors, gradients or style changes.
  6. **Preserve typography:** the text content identical; weight, color and style identical; only the position changes.
  7. **Breathing room:** nothing cropped tight against the frame edges; margins around the product, headline and CTA.
  8. **Do not improve or enhance:** no upscaling, contrast, sharpening or "fixing"; the goal is the right adaptation, not a better image.
- **Consequences for the skill.** The node already knows the rules; what it doesn't know is **this** ad: which element is primary, where each element should go in each ratio, the exact texts, the screen that must stay identical, and the placement (Stories only, or Reels too). That is what the instruction carries, when the field is reachable. The same 8 rules are written into every Pro recompose prompt (Route B), so every route keeps the same standard.
- **One instruction for several ratios.** The node runs all its ratios from one instruction, so a layout plan per ratio is written as a short list ("9:16: … · 1:1: … · 16:9: …"). If the outputs mix the plans up, split the ratios into one node each.
- **Price** shows on the node next to Run, one generation per ratio; read it and say it before running (`lyra-workflow-steps` Step 6).
