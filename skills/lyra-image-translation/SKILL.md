---
name: lyra-image-translation
description: Translate and localize the text on finished app ad images in Lyra (statics, carousel cards, end cards, store screenshot captions) into other languages, keeping the design. Writes the copy for each market first (transcreation, glossary, length check), then picks the build per image - Lyra's Image Translation node, a Nano Banana Pro text-replace edit, a rebuild with localized screenshots, or a clean plate for the designer - and checks every letter. Use for "translate this ad into German and Japanese", "localize the banner for Brazil", "the same static in 5 languages", "RU / ES / PT versions", "translate the carousel", "Arabic version", "translate the text on the creative", or a winning static to roll out to new markets. Core image rules come from lyra-static-image-generation.
---

# lyra-image-translation

Takes an image that is already approved (a static ad, carousel cards, an end card, a store screenshot set) and makes it speak another language: the same ad, the same design, the same promise, with every word written for the new market. **Translation is copywriting first, rendering second:** the right words come first (a native headline that fits its zone, keeps the hook and says nothing the Brand Kit doesn't allow), then the build that puts them on the image. Open each reference only at the step that names it.

**Other skills, when you need them.** The 8 steps of every build: `lyra-workflow-steps`. The base image rules (on-image text, realism, models, edits, UI, errors): `lyra-static-image-generation`; if they disagree, the user wins, then this skill, then the base. The Brand Kit: `lyra-brand-kit`. Canvas: `lyra-workflow-layout`, before the first `run_node`. After the render: `lyra-result-check`.

**Other skills for their parts.** Other sizes: `lyra-image-resize` (languages first, sizes second). App UI: never machine-translated, the localized app's screenshots instead (`lyra-ui-motion-video`). A market version where the person or place changes too: `lyra-audience-variations`. Carousels: `lyra-carousel`. The headline as a hook in every language: line checks from `lyra-video-hooks`. Video VO and captions in other languages: `../lyra-video-ad-generation/references/audio.md` and `lyra-video-editor`. A competitor's ad in another language: `lyra-copy-competitor-static`.

**Fixed:** truth (no claim, price or offer a market's Brand Kit doesn't approve) · the Brand Kit's facts and forbidden claims per market · brand names, the logo and badges never translated (the official localized badge file instead) · the UI never machine-translated · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Start here

**Load first, before the quiz and before anything else:** the skills `lyra-workflow-steps` (the 8 steps, cards for every question, the price) and `lyra-static-image-generation` (the base image rules). Load them with the skill tool, not from memory; they hold the rules this skill builds on.

## How to work

1. **How to think about it** (what gets localized, what is kept), **the four routes** (Image Translation node, Pro text-replace edit, rebuild with localized screenshots, clean plate for the designer) and **the Image Translation node**: `references/thinking-routes-node.md`.
2. **The source, the markets, the glossary, the Localization sheet** with the copy table and back-translations, **writing the copy**: `references/intake-and-sheet.md`. Approval as in `lyra-workflow-steps` Step 2.
3. **Fit, scripts and direction** (length, CJK, right-to-left, what flips): `references/fit-and-scripts.md`.
4. **Build and run** (the graph per case, the plan example, the canvas with one variation per language, run order, prompt rules): `references/build-and-prompts.md`.
5. **Check and hand over** (truth and markets, naming, Meta and TikTok setup notes, mistakes, quality gates, after the test): `references/checks.md`.

## Defaults (say them, don't ask)

Every text block localized, nothing left in English unless it is on the glossary · the same ratio as the source, sizes after languages · the Image Translation node for short text (with the approved words as its instruction when possible), a Pro text-replace edit for hero ads and hooks, a rebuild with localized screenshots for images with UI · Nano Banana 2 at 2K for the node, Nano Banana Pro at 2K for edits and rebuilds (4K for small text) · count 1 per language · **each language in its own Lyra variation**, the main variation keeps only the master · the ad copy outside the image localized in the same sheet.

## Gotchas

- **Evals on every image:** a base or master image before anything is made from it, then every finished image; defects fixed before the report, one line in the chat (`lyra-workflow-steps`, checkpoint 4).
- **Write the words first, render second:** a copy table with the zone, the length and a back-translation for every block, approved before any run.
- **Translations run longer:** check the length against the zone; shorten the line, never shrink the type below legibility.
- **Image Translation never on images with UI:** it would translate the interface. Localized screenshots, or frames of a screen recording of the localized app.
- **Right-to-left markets flip what carries meaning** (chat bubbles, arrows, counters), not the photo.
- **Check every letter in every language**, by a speaker of that language when possible.

## Reference files

| File | Read when |
|---|---|
| `references/thinking-routes-node.md` | what gets localized, picking a route, the Image Translation node and its limits |
| `references/intake-and-sheet.md` | Step 1 and 2: source, markets, glossary, the Localization sheet, writing the copy, defaults |
| `references/fit-and-scripts.md` | length, scripts, direction |
| `references/build-and-prompts.md` | the graph per case, the plan, the canvas and variations, run order, prompt rules with patterns |
| `references/checks.md` | truth and markets, naming, setup notes, common mistakes, quality gates, after the test |
