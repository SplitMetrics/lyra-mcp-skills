---
name: lyra-ad-concept-multiplier
description: 'Concept multiplier for mobile app video ads in Lyra. Takes a concept that works (a winning ad, a Lyra workflow, a finished video or a concept card) and makes new ads on the same concept, in one of two ways - A. New angles (the concept, who installs and why, stays; the angle changes: another mechanism and format, e.g. a doctor''s "prescription", a trainer busting a myth, a POV) or B. New reasons (the winner''s whole wrapper stays; only the reason to care changes: another pain, desire, objection, moment or feature from the Brand Kit). Each new ad is a Lyra variation. Use for "more ads like this winner", "same concept, new angles", "multiply this concept", "1 concept, 4 angles, 16 hooks", "same format, different pain / story / setting", "iterate on the winner". Not for new openings (lyra-video-hooks), the same script for another person or market (lyra-audience-variations) or a new concept (lyra-ad-concepts). Words as in lyra-ad-standard; core video rules from lyra-video-ad-generation.'
---

# lyra-ad-concept-multiplier

Takes a concept that works (or one the team wants to explore) and makes **new ads on the same concept**. The concept is who installs and why (segment + motivation + awareness level), the angle is the mechanism and format it is told through, the hook is the first 2–3 s, the reason is the concrete pain or desire inside the concept (`../lyra-ad-standard/references/concept-angle-hook.md`). Two ways, the user picks one (or both, as two rounds):

- **A. New angles** ("how we tell it" in the standard's test table): the concept stays; each new ad tells it another way (a doctor's "prescription", a trainer busting a myth, a POV, a 7-day challenge), with its own hooks. One concept → 3–4 angles → the hook rubric's four each.
- **B. New reasons** ("same wrapper, new reason"): a winner keeps everything that made it work (angle, format, beats, timing, hook mechanism, camera, person, look, music, CTA); only the reason to care changes, in the situation where it happens. One winner → 3 new reasons + the original as control.

One new angle or reason = one Lyra **variation** of the original workflow. A concept is the expensive thing to find; angles and reasons are where the next wins usually are.

**Other skills.** The 8 steps: `lyra-workflow-steps`. Core video rules: `lyra-video-ad-generation`. Canvas: `lyra-workflow-layout`, before the first `run_node`. Person, place, voice, speech, formats: `lyra-ugc-video`. Hooks per angle and the hook line per reason: `lyra-video-hooks`. A new feature screen or the end card: `lyra-ui-motion-video`. The same script for another person or market: `lyra-audience-variations`. A competitor's ad as the source: `lyra-copy-competitor-ad` first. A new concept: `lyra-ad-concepts`.

**Fixed:** truth (no invented claims, reviews, numbers or credentials; an AI person is never a real customer or expert), the Brand Kit's facts (every angle and reason answers a real pain or desire with a real feature), the locked part of the mode, the product's real UI, the Pocket (CTA, offer, end card), the user's explicit choices.

## Start here

**Load first, before the quiz and before anything else:** the skills `lyra-workflow-steps` (the 8 steps, cards for every question, the character pick, the price) and `lyra-video-ad-generation` (the base video rules). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

## The finished video, always

Kept here so it holds even when a reference file isn't opened. Check each line on the render before saying it's done.

- **Sound to the last frame:** room tone or a short sting under the end card; the last 2 s below −45 dB is a fail. Measure it, don't guess.
- **End card:** the app icon, one line from the Brand Kit, the CTA, an arrow to the button, the store badge; the app name once (an icon that carries the name gets no name line). Never a flat card with nothing but text.
- **Proof on screen:** whatever the script promises ("a new leaf", "it worked", "saved $200") is shown in the frame, not only said.
- **The app as a real screen in a hand:** the bare screenshot, cropped out of any store promo frame (no headline, phone frame or background); never a screen the model drew.
- **Hook text** on screen from the very first frame, never from 1 s or later.
- **Captions** break at meaning, never mid-phrase ("Yellow leaves on my / monstera" is wrong), and never over an app insert.
- **A person on screen → the user picks from two pictures:** A and B are generated and shown in the chat (`show_run_results` plus each one's `browser_url` as a link), then the pick card; never a pick from descriptions.
- **Nothing freezes:** no stretch of 1 s or more where the person, a hand or the camera stops dead in the middle of the action (a hand that moved and then hangs, a person who goes still). Cut the frozen part in the edit (free), or make the clip again with an action that lasts to its last second. A freeze frame only under the end card or a held CTA, never on a person mid-scene.
- **The same things stay the same:** the person, the hero object (the plant, the pot), the room and the light match in every shot.
- **Evals after every stage:** images before clips, clips before the edit, then the final render; one line in the chat each time (`lyra-workflow-steps`, checkpoint 4).
- **Done means rendered and checked:** the final render exists and `lyra-result-check` ran on it. Anything left (a render not run, a fix not made) is the first line of the reply. Work in a new variation ends with the original switched back to main. The report ends with "Rules read:" for the check and edit files (`lyra-result-check` and its files, `lyra-video-editor` checks).

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- First: `references/modes.md`, then the picked mode: `references/mode-a-angles.md` or `references/mode-b-reasons.md`
- The build: `references/build.md`; before the report: `references/checks.md`

## How to work

1. **Pick the mode with the user,** in plain words, with a recommendation (a validated winner whose format holds → B; a concept card, an early concept, or an angle that lives on its speaker → A). `references/modes.md`.
2. **The source and the bank:** read the source (workflow, video, card; a video goes through a Creative Analysis node first, `create_pattern_import_node`, because the agent can't hear it, and the plan says what it found), the Brand Kit and pain map, what already ran; write the bank of angles or reasons (8–12 rows), recommend 3. `references/bank-sheet-script.md`.
3. **Mode A:** the concept card, the angles, then hooks per angle after the angles are approved. `references/mode-a-angles.md`. **Mode B:** the Concept DNA (the mechanism, locked), the reason, its situation, the same person. `references/mode-b-reasons.md`.
4. **The multiplier sheet and the scripts** in the approval message, with the cost. `references/bank-sheet-script.md`.
5. **Build:** one variation per angle or reason, copied from the original, only what changes rerun. `references/build.md`.
6. **Check, name, hand over, read the test.** `references/checks.md`.

**Defaults (state, don't ask):** mode B for a validated winner, mode A for a concept card · mode A: 2–3 angles × 2 hooks for a first round · mode B: 3 reasons + the original as control, distance 2 (new situation), the same person · one variation per angle or reason · the same length, Pocket and music as the original · images first for new people and places.

## Gotchas

- **The angle and the actor.** An angle test freezes the concept, the actor and the ending (the standard). A new speaker for an angle (an expert, a parent) is a second variable: write "CHANGES: angle + speaker" on the card.
- **Mode B never touches the wrapper.** Changing the format, beat order, hook mechanism or person "so the reason fits" is mode A or a new concept; pick a reason that fits.
- **Different enough to count:** "too tired to cook" and "no energy for dinner" are one reason; "a trainer" and "a gym coach" are one angle.
- **Always copy a variation from the original,** never from another variation; check the Video Editor right after `create_variation` (it can come out empty).
- **Search every prompt for the old pain words** after rewriting a variation: one stray line keeps the old reason alive.
- **No new claims arrive with the new angle or reason;** the offer and the CTA stay.
- **Judge each new ad by the cost per result of its goal,** never by CTR alone.

## Reference files

| File | Read when |
|---|---|
| `references/modes.md` | choosing and explaining the mode; borders with the other skills |
| `references/mode-a-angles.md` | mode A: the concept card, angles and their speakers, hooks per angle |
| `references/mode-b-reasons.md` | mode B: the Concept DNA, the reason, the situation, the same person |
| `references/bank-sheet-script.md` | the source, the bank, the quiz, the multiplier sheet, writing the scripts |
| `references/build.md` | the graph per source, variations, the node map, prompt rules, run order |
| `references/checks.md` | truth and brand safety, naming, mistakes, quality gates, after the test |
