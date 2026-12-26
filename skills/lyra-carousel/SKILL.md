---
name: lyra-carousel
description: Carousel ads for mobile apps in Lyra, 2 to 10 cards that tell one consistent story (same person, world, palette, type and layout grid on every card), written as one carousel script and cut into cards by Lyra's Text Split node. Use for "a carousel for my app", "5 cards that tell a story", "swipe ad", "step by step carousel", "feature carousel", "before / after carousel", "photo dump / slideshow", "TikTok photo carousel", "split this text into cards", or a story, article or script to turn into cards. Core image rules come from lyra-static-image-generation.
---

# lyra-carousel

Builds a carousel ad as **one story told in N cards**: a hook card that stops the scroll and makes people swipe, middle cards that each carry one idea, and a last card that closes the loop as the standard end card. Every card belongs to the same set: the same person, world, palette, type and layout grid. The story is written once as one **carousel script**, and Lyra's **Text Split** node cuts it into one complete prompt per card, so the user edits the story in one place. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, the end card template and the words concept / angle / hook: `lyra-ad-standard` (read it before planning). The 8 steps of every build: `lyra-workflow-steps`. The base image rules (concept card, on-image text, realism, styles, models, persona, UI, errors): `lyra-static-image-generation`; if they disagree, the user wins, then this skill, then the base. The Brand Kit: `lyra-brand-kit`. Canvas: `lyra-workflow-layout`, before the first `run_node`. After the render: `lyra-result-check`.

**Other skills for their parts.** Card 1 is the hook: line checks and awareness levels from `lyra-video-hooks`. A person across the cards: casting and the one-story test from `lyra-ugc-video`. Real app screens: UI fidelity from `lyra-ui-motion-video`. A competitor's carousel as the reference: `lyra-copy-competitor-static` analyses it, this skill builds the set. Another segment or market: `lyra-audience-variations`; new angles: `lyra-ad-concept-multiplier`; sizes: `lyra-image-resize`; languages: `lyra-image-translation`; a video version: `lyra-video-ad-generation` or `lyra-ui-motion-video`.

**Fixed:** truth (no invented claims, reviews, numbers, UI or logos) · the Brand Kit's facts and forbidden claims · UI fidelity · Lyra's limits · how the Text Split node cuts · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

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

- The brief and the story: `references/brief-and-concept.md` and `references/thinking-and-story.md`
- The build: `references/build-and-prompts.md`; a card with an app screen: `../lyra-static-image-generation/references/app-ui.md`
- Before the report: `references/checks.md`; after the images: the skill `lyra-result-check`

## How to work

1. **How to think about a carousel** (story or showcase, how many cards), **the Story Bible** (character, world, palette, type, layout grid, continuity devices, device), **story arcs** for apps: `references/thinking-and-story.md`.
2. **The brief, the design sources** (where the look and colors come from, hex from pixels), **the concept** with the card list, the swipe test and the text budget: `references/brief-and-concept.md`. Approval as in `lyra-workflow-steps` Step 2.
3. **The split pipeline:** what Text Split does, writing the script for the splitter, connecting it, the user's own text as the source: `references/split-pipeline.md`.
4. **Build and run** (the graph per case, the plan example, run order, prompt rules): `references/build-and-prompts.md`.
5. **Check and hand over** (truth, naming, Meta and TikTok setup notes, mistakes, quality gates, after the test): `references/checks.md`. What the research says: `references/research.md`.

## Defaults (say them, don't ask)

A story carousel · 5 cards (3 when the idea is simple, up to 7 for steps or lists) · 4:5 for Meta Feed, the same ratio on every card; 9:16 for Stories and TikTok · English · Nano Banana Pro, 2K (4K for a card with a screen to read) · the anchor first (persona and card 1), then cards 2 to N with them as references · card 1 headline 8 words or fewer, middle cards 12 words or fewer · no counter on the image (Instagram and TikTok show their own dots), a small arrow on cards 1 to N−1 · the last card is the standard end card: logo or icon, a line closing the hook's pain, "Download", an arrow down, the store badge; no drawn button · every person as Persona A and B (two clearly different people, two nodes, count 1 each) · sizes and languages each in their own Lyra variation.

## Gotchas

- **Card 1 must work alone** and open a loop; a logo or branded header is not a hook.
- **One idea per card**; the last card adds no new information (it reaches a fraction of card 1's viewers).
- **The Story Bible's anchors word for word in every card prompt**, and the persona (and card 1) connected as references; otherwise the set drifts.
- **Whatever sits between two dividers becomes one card's prompt exactly**; anything outside the parts is lost. Write the script for the splitter, never feed it raw text.
- **Screens come from screenshots** (or a frame of the user's screen recording), each connected only to its card, checked word by word.
- **Logo, icon and badge are official files**, connected and placed exactly as supplied; not in the kit → found on the store pages and the official site, then confirmed.
- **Story order is locked** in Ads Manager; auto-ordering only for a showcase.

## Reference files

| File | Read when |
|---|---|
| `references/thinking-and-story.md` | story or showcase, card count, the Story Bible, continuity, story arcs |
| `references/brief-and-concept.md` | Step 1 and 2: the brief, design sources and palette, the concept, card list, text budget |
| `references/split-pipeline.md` | the carousel script, Text Split, connecting the cards, the user's own text |
| `references/build-and-prompts.md` | the graph per case, the plan example, run order, prompt rules per node |
| `references/checks.md` | truth, deliverable and naming, platform setup notes, common mistakes, quality gates, after the test |
| `references/research.md` | benchmarks, examples and structures from the research |
