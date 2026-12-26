---
name: lyra-copy-competitor-static
description: Copy a competitor's static ad (one image, a carousel, several statics, or a key frame of their video) for a mobile app in Lyra. Analyses the reference in the team's static creative analysis standard (Claude's own look at the image, or Lyra's Creative Analysis node), takes every fact from the user's Brand Kit, offers a close remake and a free adaptation with variations, writes the new layout, text and Nano Banana Pro prompt, then generates the new static and its variants. Use for "copy this competitor static", "make a banner like this one", "remake this image ad for my app", "do this carousel for us", "analyse this static and make ours", "a static from this competitor video", a Meta Ad Library screenshot, or several competitor statics to learn from. Core image rules come from lyra-static-image-generation.
---

# lyra-copy-competitor-static

Takes a static ad that works for someone else, finds out **why** it works, and rebuilds that mechanism as a new static for the user's app: their pain, their feature, their person, their words, their brand. Six jobs in order: **analyse** the reference → **read the Brand Kit** → **ask the user** (remake, adaptation or both, with variations) → **write** the new static (transfer map, texts, concept card) → **write the prompt** zone by zone for Nano Banana Pro → **generate**, then offer variants. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, end card, proof and the words concept / angle / hook: `lyra-ad-standard` (read it before planning). The 8 steps of every build: `lyra-workflow-steps`. The base image rules (models, layouts, styles, realism, persona, edits, UI and logo, sizes, errors, de-slop): `lyra-static-image-generation`; if they disagree, the user wins, then this skill, then the base. The Brand Kit: `lyra-brand-kit`. Canvas: `lyra-workflow-layout`, before the first `run_node`. After the render: `lyra-result-check`.

**Other skills for their parts.** A video reference for a video → `lyra-copy-competitor-ad` (a static from a competitor video is built here). The app's UI, store screenshot sets → `lyra-ui-motion-video`. A persona or world for the audience → casting from `lyra-ugc-video`, other segments → `lyra-audience-variations`. The headline is the static's hook: line checks from `lyra-video-hooks`. New angles → `lyra-ad-concept-multiplier`. Sizes → `lyra-image-resize`, languages → `lyra-image-translation`. An animated version → `lyra-ui-motion-video` or `lyra-video-ad-generation`.

**Fixed:** the line between mechanism and identity (we copy how the ad works, never whose it is) · truth (no invented claims, reviews or numbers; the competitor's claims are never ours) · the Brand Kit's facts and forbidden claims, checked at every step · UI fidelity (the user's screenshots, exactly) · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Start here

**Load first, before the quiz and before anything else:** the skills `lyra-workflow-steps` (the 8 steps, cards for every question, the price) and `lyra-static-image-generation` (the base image rules). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

## The finished image, always

Kept here so it holds even when a reference file isn't opened. Check each line on every image before saying it's done.

- **The app screen is the real screenshot:** a scene with a plain screen first, then a Nano Banana Pro edit that puts the exact screenshot in (`../lyra-static-image-generation/references/app-ui.md`); never a screen the model drew, never a store promo frame with its headline.
- **Every word on the image** read letter by letter against the approved copy; a wrong letter is a fail.
- **The same person, palette and type** on every card and size.
- **An ad, not a design file:** no mockup frame, no device template around the whole image unless the concept asks for it.
- **Evals on every image:** a base or master image before anything is made from it, then every finished image; defects fixed before the report, one line in the chat (`lyra-workflow-steps`, checkpoint 4).
- **Done means generated and checked:** `lyra-result-check` ran on the images, the picked results are set, and anything left is the first line of the reply. The report ends with "Rules read:" for the files of this step (`realism.md`, `de-slop.md`, the checks, `lyra-result-check`).

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- The reference: `references/static-analysis-standard.md` and `references/analysis.md`
- Before writing: `references/copy-rules.md` and `references/transfer-map-texts-prompt.md`
- The build: `references/build-and-variants.md`; before the report: `references/checks.md`

## How to work

1. **Rules of copying and the two modes** (close remake or free adaptation): `references/copy-rules.md`. Read it first.
2. **The reference and the request** (sources, why this ad, what the user wants changed, defaults): `references/intake.md`.
3. **Analyse the reference** (one static, a carousel, several statics, a key frame of a video) into one teardown: layer 1 the classification JSON, layer 2 the production breakdown with the measured layout map: `references/analysis.md`. Layer 1 follows `references/static-analysis-standard.md` word for word.
4. **The Brand Kit at every step**, the sheet, then **one message to the user**: the reference in short, the mode question in the kit's terms, 2 to 3 variations, the CTA, only the open questions: `references/brand-kit-and-questions.md`.
5. **Transfer map by zones, new texts, concept card, the Nano Banana Pro prompt**, with two worked prompts: `references/transfer-map-texts-prompt.md`. The concept for approval follows `lyra-workflow-steps` Step 2.
6. **Build, run order, variants, prompt rules:** `references/build-and-variants.md`.
7. **Check and hand over** (truth and rights, naming, mistakes, quality gates, reading the test): `references/checks.md`.

## Defaults (say them, don't ask)

Both modes offered, Claude recommends one · the reference's ratio and placement (4:5 Feed if unknown, 9:16 for Stories or Reels, 1:1 for a square reference) · English or the asked language · Nano Banana Pro for every final, 2K (4K for small text, a UI screen or a close face), count 2 per concept · the reference only analysed, never connected to generation · hook, product and CTA in one frame; a CTA line, no drawn button for the Meta feed, the small official logo or icon · a carousel's last card is the standard end card · every person as Character A and B (two clearly different people, two nodes, count 1 each) · sizes and languages each in their own Lyra variation, the main one keeps the master · the competitor's name only inside the "Reference teardown" note.

## Gotchas

- **The Brand Kit is never skipped**, and every cell in the "Ours" column has its kit source; no source, it doesn't go in. Gaps get hypotheses to confirm, no screen or no claim, never something from the competitor's ad.
- **Measure the layout, don't guess it:** zone shares from the image, every text block with its word count.
- **Rewrite test on every text block, look test on the whole static.** Their palette, typeface, mascot, slogan and hex codes never go in.
- **Logo and icon are never generated:** official files only. Missing → look on the store pages and the official site, then ask. Screens come from the user's screenshots (a frame from their screen recording works too).
- **No "like the reference" in a prompt.** Layout top to bottom with shares, every text in quotes, "The only text in the image is …".
- **A chat, post or review in the static is stylised and ours:** never a copy of iOS, WhatsApp or Instagram UI; a review or rating only when real and in the kit.
- **Check every letter** at phone size before the user sees the result; a block that keeps failing → Ideogram test or a clean zone for the designer.

## Reference files

| File | Read when |
|---|---|
| `references/copy-rules.md` | what we copy and never copy, the rewrite and look tests, remake vs adaptation |
| `references/intake.md` | Step 1: the reference, why this ad, the request, defaults |
| `references/analysis.md` | Step 1a: order of evidence, Claude's own look or the Creative Analysis node, layer 1 and 2, carousels, several references, a static from a video |
| `references/static-analysis-standard.md` | writing or checking layer 1: taxonomy, schema, the worked example (Reference L) |
| `references/brand-kit-and-questions.md` | the kit at every step, Step 1b and 1c: which kit, the sheet, gaps, conflicts, the message with modes, variations and the CTA |
| `references/transfer-map-texts-prompt.md` | Step 2: the map by zones, the new texts, the concept card, writing the prompt, the layout wireframe |
| `references/build-and-variants.md` | the graph per reference type, run order, variants after the copy, prompt rules |
| `references/checks.md` | truth and rights, naming, common mistakes, quality gates, after the test |
