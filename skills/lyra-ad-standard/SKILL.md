---
name: lyra-ad-standard
description: The one standard for how a converting mobile app ad is built, shared by every Lyra creative skill - the six blocks (hook, pain, product turn, proof, CTA, end card) with timing for 15, 30, 60 s and longer films, the four layers of a hook, how not to sound like an ad, concept to angle to hook, proof that shows what the text claims, CTA during the video, the end card template (logo, line, Download, arrow, store badge) and the checklist before and after the render. Read it whenever a Lyra skill plans, writes, assembles or checks a video, carousel or static ad, and for "the ending is weak", "add a CTA", "make an end card", "does this ad work". Other Lyra skills point here instead of keeping their own versions.
---

# lyra-ad-standard

Every converting ad has six blocks. The format (UGC, story, UI, cartoon, static) changes how a block is told, not whether it is there. A block can be short or merged with its neighbour, but not skipped: an ad without proof or without an end card is unfinished.

This file is the only place these rules live. Format skills (UGC, video ad, short drama, UI motion, multiplier, copy competitor, statics, carousels) say only how their format tells each block, and point here for the rest. Open a reference file only at the step that names it.

## The six blocks

| Block | Job | 15 s | 30 s | 60 s | What breaks most often |
|---|---|---|---|---|---|
| 1. Hook | Stop the scroll and show the ad is for this person | 0–2 s | 0–3 s | 0–3 s | silence at the start, a weak first frame, on-screen text repeating the speech |
| 2. Pain / situation | Make the viewer recognise their own moment | 2–4 s | 3–8 s | 3–15 s | the pain is taken from the feature list, not from life |
| 3. Turn: the product | What the person did, and with what; one feature per ad | 4–8 s | 8–16 s | 15–35 s | the screen turned away, the logo instead of the UI, a physically wrong action |
| 4. Proof | A reason to believe: result, comparison, demo, social proof | 8–11 s | 16–23 s | 35–50 s | "after" no better than "before", the frame doesn't show what the text claims |
| 5. CTA | What to do and why now, spoken or as text, before the end card | 11–13 s | 23–26 s | 50–55 s | no call at all, only a word on the end card |
| 6. End card | Lock the brand and hand the viewer to the platform's own button | 13–15 s | 26–30 s | 55–60 s | no logo, no call, a black frame, silence, a panel over a face |

Timing is a guide, not a law. Two hard limits only: **the hook starts on the first frame** (speech or action within 0.3 s), and **the end card lasts 1.5–3 s with sound to the last frame**.

Longer films have no upper limit: blocks 2–4 stretch into a story, the hook still lands in the first 3 s, and the product appears no later than the middle (in a short drama, right after the hero's lowest point). Format-specific cases (short drama, UGC without an end card, UI videos, statics and carousels, long videos): `references/format-notes.md`.

## How to use it

1. **Planning a concept or a test set:** decide concept → angle → hook, in that order, each level named before the next: `references/concept-angle-hook.md`. Frameworks, formats and executions to pick from: `lyra-ad-concepts`.
2. **Writing the hook:** the four layers, hook mechanisms, hooks by awareness level: `references/hook.md`. Picking 4 hooks out of 30: the rubric in `lyra-video-hooks`.
3. **Writing lines and on-screen text:** `references/not-like-an-ad.md`.
4. **Planning proof scenes:** `references/proof.md`.
5. **Placing the CTA:** `references/cta.md`.
6. **Building the ending:** `references/end-card.md`.
7. **Before the render and after it:** run `references/checklist.md` yourself before the video goes to the user. After the render, `lyra-result-check` looks at the frames and the sound.

## Easy to miss

- **The words:** concept = who installs and why (segment + motivation + awareness level); angle = the mechanism and format it is told through; hook = the first 2–3 s; reason = the concrete pain, desire or objection inside the concept. One meaning in every skill (`references/concept-angle-hook.md`, with how to read Lyra's node fields and the Ads Manager name).
- **On-screen hook text is a second hook**, not a caption: one full first-person sentence with a concrete stake and a withheld reason ("I buried one of my three plants because I didn't know this"), readable in 2–3 s. Its length depends on the sound: **a spoken hook** (the person or the VO talks in the first 3 s) → short, up to about 40 characters on one line, so it doesn't compete with the voice; **no speech in the hook** (music only, a visual hook, a silent opening) → the full sentence, about 8–14 words in two lines, because the text carries the hook alone. Never a caption of the picture ("my ficus"), a feature ("scan in 2 seconds") or a fragment ("one couldn't be saved"). It adds its own loop to the speech instead of repeating it.
- **The CTA is a call inside the video**, before the end card. "Download" on the end card is part of the end card, not the CTA.
- **Offers, prices, ratings, awards, numbers:** only from the Brand Kit or the user. Never invented.
- **Logo and app icon are never generated:** only official files. Not in the Brand Kit → find them yourself on the app's store pages and the official website, then ask the user to confirm; nothing found → ask before generation (`references/end-card.md`).
- **No real UI → no screen in the frame.** Never the logo on the phone screen in place of the interface.
- **Screens:** ask for screenshots by default. If the user gives a screen recording, use it as a layer in the Video Editor as is (trim, zoom, speed): it is the most exact UI there is.
- **Store badges:** official App Store / Google Play artwork only, downloaded from Apple's and Google's badge pages, in the ad's language; never generated, never animated.
- **Sound:** check each clip's own sound before laying music. A clip that already has music gets no score on top.
- **Safe zones in 9:16:** nothing important in the bottom ~20% and the right ~15% (TikTok / Reels UI).

## Reference files

| File | Read when |
|---|---|
| `references/concept-angle-hook.md` | planning a concept, an angle, or a set of concepts for a test |
| `references/hook.md` | writing a hook: layers, mechanisms, awareness levels |
| `references/not-like-an-ad.md` | writing spoken lines, captions and on-screen text |
| `references/proof.md` | planning the proof scene |
| `references/cta.md` | writing and placing the CTA |
| `references/end-card.md` | building the ending: sources, template, ending type, statics and carousels |
| `references/checklist.md` | before the render (structure) and after it (meaning) |
| `references/format-notes.md` | short drama, UGC without an end card, UI videos, statics and carousels, long videos |
