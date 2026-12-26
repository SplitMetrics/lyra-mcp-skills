---
name: lyra-image-resize
description: Adapt a finished app ad image in Lyra to other aspect ratios and ad placements (Meta Feed, Stories and Reels, TikTok, Google App campaigns, link ads, banners) without losing anything - every element, text, color and style kept, the layout recomposed for the new frame and its safe zones. Picks the build per image and ratio (Lyra's Image Resize node, a Nano Banana Pro recompose, a rebuild from the concept card, or a canvas extension or crop for the designer) and checks every element. Use for "make this in 9:16 and 1:1", "resize for Stories / Reels", "the same banner for Feed and Stories", "a 1.91:1 version", "all sizes for Meta", "a full size set", "Google App campaign sizes", "a 728x90 banner from this", or a winning static to roll out to every placement. Core image rules come from lyra-static-image-generation.
---

# lyra-image-resize

Takes an image that is already approved (a static ad, carousel cards, an end card, a phone shot) and makes it fit another frame: the same ad, the same elements, the same words, the same look, **recomposed** for the new ratio and its safe zones. Resize is recomposition, not cropping, and adaptation, not improvement: nothing added, nothing dropped, nothing "fixed". Open each reference only at the step that names it.

**Other skills, when you need them.** The 8 steps of every build: `lyra-workflow-steps`. The base image rules (on-image text, realism, models, edits, UI, errors): `lyra-static-image-generation`; if they disagree, the user wins, then this skill, then the base. The Brand Kit: `lyra-brand-kit`. Canvas: `lyra-workflow-layout`, before the first `run_node`. After the render: `lyra-result-check`.

**Other skills for their parts.** Other languages: `lyra-image-translation` (languages first, sizes second). App UI: fidelity from `lyra-ui-motion-video`; store screenshot sets have their own sizes there. Carousels: `lyra-carousel` (the set is resized together). Another audience or market: `lyra-audience-variations`. Video sizes: `lyra-video-resize` (a keyframe that must be recomposed for it comes here). Variants of a copied competitor static: `lyra-copy-competitor-static`.

**Fixed:** every element of the source kept, texts identical letter by letter, style and colors kept · the logo, icon, badges and UI only from official files · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Start here

**Load first, before the quiz and before anything else:** the skills `lyra-workflow-steps` (the 8 steps, cards for every question, the price) and `lyra-static-image-generation` (the base image rules). Load them with the skill tool, not from memory; they hold the rules this skill builds on.

## How to work

1. **How to think about a resize** (what changes, what never does, the moves) and **the Image Resize node** (what it does, its limits, price): `references/thinking-and-node.md`.
2. **Placements:** which ratio and which safe zone for Meta, TikTok, Google and banners: `references/placements.md`.
3. **The four routes** (Image Resize node, Pro recompose, rebuild from the concept card, crop or extension for the designer) and **the layout patterns by move**: `references/routes-and-patterns.md`.
4. **The source, the placements, the inventory and the Resize sheet** for approval: `references/intake-and-sheet.md`. Approval as in `lyra-workflow-steps` Step 2.
5. **Build and run** (the graph per case, the plan example, the canvas with one variation per ratio, run order, prompt rules): `references/build-and-prompts.md`.
6. **Check and hand over** (truth, naming, Meta and Google setup notes, mistakes, quality gates, after the test): `references/checks.md`.

## Defaults (say them, don't ask)

The full Meta set (the master + 9:16 + 1:1) · every element kept, texts identical · a 9:16 that follows the Reels zones, so it serves Stories and Reels · a route per image and ratio · Nano Banana Pro at 2K for every route, the Image Resize node included (4K for small text, a readable screen or a close face); Nano Banana 2.1 only for the strips 1:4, 1:8, 4:1, 8:1, which Pro does not have · count 1 per ratio · **each ratio in its own Lyra variation**, the main variation keeps only the master · languages before sizes · the approved source never edited or overwritten.

## Gotchas

- **Evals on every image:** a base or master image before anything is made from it, then every finished image; defects fixed before the report, one line in the chat (`lyra-workflow-steps`, checkpoint 4).
- **A resize never ends at "the node didn't work".** Lyra's Image Resize node first where it fits; a dropped element, a changed word or a warped face → a Nano Banana Pro recompose for that ratio only; still wrong → a rebuild from the original prompt; then the designer. Never the same failed run twice (`references/routes-and-patterns.md`).
- **The Image Resize node redraws the whole image**: the person, the screen, the logo and every letter must be checked against the source.
- **Nothing important in the platform's UI zones:** 9:16 keeps the top ~14% and bottom ~20–35% clear of text and CTA.
- **1.91:1 and banners need a designer trim:** build 16:9 with the top and bottom 4% free, then trim.
- **The logo and the screen get their uploads connected again** in a Pro recompose or rebuild, placed exactly as supplied.
- **An element dropped in the new ratio** is a failure unless the user said yes to it.

## Reference files

| File | Read when |
|---|---|
| `references/thinking-and-node.md` | what a resize is, the moves, the Image Resize node and its limits |
| `references/placements.md` | ratios and safe zones per placement |
| `references/routes-and-patterns.md` | choosing a route; how to lay out each move (add height, remove height, tall to wide, strips) |
| `references/intake-and-sheet.md` | Step 1 and 2: the source, the inventory, the Resize sheet, defaults |
| `references/build-and-prompts.md` | the graph per case, the plan, the canvas and variations, run order, prompt rules with patterns |
| `references/checks.md` | truth, naming, setup notes, common mistakes, quality gates, after the test |
