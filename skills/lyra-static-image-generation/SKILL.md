---
name: lyra-static-image-generation
description: Base skill for images in Lyra. Builds static ads and images for mobile apps end to end (concept, layout, on-image text, realism, model choice, references, sizes, languages) with a clear concept and layout, photo-real realism on Nano Banana Pro, de-slop and error handling. Use for "a static ad for my app", "an image ad / banner / creative", "4 statics to test", "a carousel", "a realistic photo of…", "a character / persona image", "a product or phone shot", "an illustration in our style", or a layout or reference to produce. Holds the core image rules the smaller lyra image skills point to.
---

# lyra-static-image-generation

The base image skill for Lyra: the core rules for every static ad and image (concept and layout, on-image text, realism, styles, models, references, consistency across a series, de-slop, errors). The smaller image skills (carousel, resize, translation, competitor statics, audience swaps) point here; video skills use it for keyframes and phone shots. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, end card, proof and the words concept / angle / hook: `lyra-ad-standard` (read it before planning). The 8 steps of every build: `lyra-workflow-steps`. The Brand Kit: `lyra-brand-kit` (source order: the chat, then the kit on the workflow or workspace, then ask; the chat wins, a conflict is said in one line). Canvas: `lyra-workflow-layout`, before the first `run_node`. After the render: `lyra-result-check`. Fixes: `lyra-fix`. If skills disagree, the user wins, then the smaller skill, then this one.

**Not for:** other sizes or languages of a finished image (`lyra-image-resize`, `lyra-image-translation`) · store screenshot sets and video end cards (`lyra-ui-motion-video`) · copying a competitor's static (`lyra-copy-competitor-static`) · the same image for another audience (`lyra-audience-variations`) · video (`lyra-video-ad-generation`).

**Fixed:** truth (no invented claims, reviews, numbers, UI or logos) · the Brand Kit's facts and forbidden claims · UI fidelity (the user's screenshots, exactly) · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Start here

**Load first, before the quiz and before anything else:** the skill `lyra-workflow-steps` (the 8 steps, cards for every question, the price). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

## The finished image, always

Kept here so it holds even when a reference file isn't opened. Check each line on every image before saying it's done.

- **The app screen is the real screenshot:** a scene with a plain screen first, then a Nano Banana Pro edit that puts the exact screenshot in (`references/app-ui.md`); never a screen the model drew, never a store promo frame with its headline.
- **Every word on the image** read letter by letter against the approved copy; a wrong letter is a fail.
- **The same person, palette and type** on every card and size.
- **An ad, not a design file:** no mockup frame, no device template around the whole image unless the concept asks for it.
- **Evals on every image:** a base or master image before anything is made from it, then every finished image; defects fixed before the report, one line in the chat (`lyra-workflow-steps`, checkpoint 4).
- **Done means generated and checked:** `lyra-result-check` ran on the images, the picked results are set, and anything left is the first line of the reply. The report ends with "Rules read:" for the files of this step (`realism.md`, `de-slop.md`, the checks, `lyra-result-check`).

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- The quiz and the plan: `references/static-steps.md` and `references/models.md`
- The concept and the look: `references/statics-concept-and-look.md`
- The app, a phone or a logo in the image: `references/app-ui.md`
- Before writing any prompt: `references/realism.md` and `references/de-slop.md`
- The build and the check: `references/statics-build-and-checks.md`; after the images: the skill `lyra-result-check`

## How to work

1. **The 8 steps with the statics specifics** (what to ask, the plan table, stages, canvas sections, run order, the report, what to check): `references/static-steps.md`.
2. **The concept and the look** (quality bar, inputs and defaults, image types, the concept card and layout map, on-image text, realism, styles): `references/statics-concept-and-look.md`.
3. **Build and check** (the graph per request, Lyra's image nodes, prompt rules with worked prompts, a series, common mistakes, quality gates, truth, naming, after the test): `references/statics-build-and-checks.md`.
4. **Details, when the step needs them:** the reference files below.

## Defaults (say them, don't ask)

Meta Feed · 4:5 master (9:16 for Stories / Reels, 1:1 when asked); other ratios recomposed, not cropped · English · photo-real unless the brand or brief says otherwise · Nano Banana Pro for every final, 2K (4K for small text, a UI screen or a close face) · one Image Generation node per ad, the whole layout and every text in the prompt · headline 2 to 8 words, up to 3 text blocks, text on about 20% of the canvas or less · hook, product and CTA in one frame; a CTA line, no drawn button for the Meta feed; the official logo or icon small in a corner · a carousel's last card is the standard end card · every person as Persona A and B (two clearly different people, two nodes, count 1 each) · each size and language in its own Lyra variation, the main one keeps the master.

## Gotchas

- **Logo, icon, badges and UI only from official files**, exactly as supplied. Not in the Brand Kit → look on the store pages and the official site, then ask. Never generated.
- **Screens come from screenshots** (a frame of the user's screen recording works too); no screenshot → the screen faces away or is out of frame.
- **"The only text in the image is …"** in every ad prompt, every text in quotes; then check every letter with the user before anything is built on the image.
- **Realism comes from observable signs** (pores, creases, one light logic, lived-in details), not from "8K, hyper-realistic, flawless".
- **Image Translation never on images with UI:** localized screenshots and text written in that language, a new Pro node.
- **Transparent background:** not on Nano Banana Pro; GPT Image 2 with `background: transparent`.

## Reference files and the old names

Other skills still say "base Reference D" or "Part 2 → Concept and layout"; this table maps the old names to the files.

| File | Old name | Read when |
|---|---|---|
| `references/static-steps.md` | Part 1 | the statics specifics of the 8 steps: questions, plan, stages, canvas, run order, report, verify |
| `references/statics-concept-and-look.md` | Part 2: Description to Styles | the concept card, layout map, on-image text, realism, styles, inputs and defaults |
| `references/statics-build-and-checks.md` | Part 2: Best way to After the test | the graph per request, image nodes, prompt rules, series, mistakes, quality gates, truth, naming |
| `references/models.md` | Reference A | image models, settings, prices, reference policy |
| `references/layouts.md` | Reference B | the layout library of static formats for apps |
| `references/styles.md` | Reference C | style cues and risks |
| `references/realism.md` | Reference D | the realism toolkit, light, materials, exclusions, fixes |
| `references/persona.md` | Reference E | persona rules and consistency across a series (A and B: `lyra-workflow-steps`) |
| `references/edits.md` | Reference F | edits and swaps, recompose for a new ratio |
| `references/app-ui.md` | Reference G | app UI, logo and icon in images |
| `references/sizes-and-languages.md` | Reference H | other ratios and languages |
| `references/errors.md` | Reference I | something failed |
| `references/de-slop.md` | Reference J | preventing and spotting slop |
| `references/meta-statics.md` | Reference K | what works for statics on Meta |
| `lyra-brand-kit` | Reference L | reading and using the Brand Kit |
