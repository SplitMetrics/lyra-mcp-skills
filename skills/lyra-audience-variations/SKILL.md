---
name: lyra-audience-variations
description: Audience variations of a mobile app video ad in Lyra. The same ad, message and edit, with the visible world changed for another part of the app's audience from the Brand Kit, one layer or a coherent bundle at a time - the person (character swap), wardrobe and styling, setting and background, props and vehicles, time and season, market markers, voice and language, polish - each built as a Lyra variation of the original workflow. Use for "swap the character", "same video with another person / another outfit / another room / another car", "a version for moms / men / 40+ / nurses", "localize for Brazil", "new faces or a new look for this winner", "test personas or settings", "persona A/B test". Not for a new angle or message on the concept (lyra-ad-concept-multiplier). Core video rules come from lyra-video-ad-generation; person, voice and speech from lyra-ugc-video.
---

# lyra-audience-variations

Takes a video ad that works (a Lyra workflow, a finished video, or a concept about to be built) and makes versions of it for other parts of the app's audience by changing **what the viewer sees and hears**: the person, their clothes, the room, the car, the time of day, the market, the voice. The message, the angle, the script, the beats, the camera and the edit stay. One version = one Lyra **variation** of the original workflow; the original stays Main as the control. Open each reference only at the step that names it.

**Why it works.** In app ads the visible world is targeting: in the first second the viewer reads from the face, the clothes, the room and the things around the person whether this is about them. The same proven message in another segment's world can stop people the original never did, and because the message stays, each version is a clean test of one visible thing.

**Other skills, when you need them.** The six blocks of every ad, CTA, end card and the words concept / angle / hook: `lyra-ad-standard`. The 8 steps of every build: `lyra-workflow-steps`. The base video rules: `lyra-video-ad-generation`; if they disagree, the user wins, then this skill, then the base. Person, place, voice, speech, camera setups, character card and realism: `lyra-ugc-video`. A phone moment or any UI: `lyra-ui-motion-video` (the screen never varies). New openings on a version: `lyra-video-hooks`. A new angle or a new reason: `lyra-ad-concept-multiplier`. A competitor's video as the source: `lyra-copy-competitor-ad`. Canvas: `lyra-workflow-layout`, before the first `run_node`. Assembly: `lyra-video-editor`. After the render: `lyra-result-check`.

**Fixed:** truth (no invented claims, reviews or numbers; an AI person is never a real customer) · the Brand Kit's facts and forbidden claims · casting ethics (no real people or lookalikes, no stereotypes, adults only as speakers) · the product and its real UI · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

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

- Step 1: `references/intake-and-map.md`
- A new person or world: `references/casting-and-world.md`
- The run: `references/prompts-and-run.md`; before the report: `references/checks.md`

## How to work

1. **Is it a variation or the multiplier, which layers can vary, mode A (one layer, a clean test) or B (the bundle for a segment or market), the one-story test:** `references/thinking.md`.
2. **The source, the original world card (V1), the Brand Kit, the variation map, the quiz:** `references/intake-and-map.md`.
3. **Casting and world-building** for each version: `references/casting-and-world.md`.
4. **The variation sheet** for approval (lock list, world cards, line audit, side by side): `references/variation-sheet.md`. Approval as in `lyra-workflow-steps` Step 2.
5. **Build:** the graph per source, a variation per version, which nodes to update and rerun, the portrait rules, frame swaps, voice: `references/build.md`. Prompts and run order: `references/prompts-and-run.md`.
6. **Check and hand over** (truth, naming, mistakes, quality gates, reading the test): `references/checks.md`.

## Defaults (say them, don't ask)

2 versions + the original as control · one variation per version, copied from the original, which stays Main and untouched · mode A for tests, B for a new segment or market · the cheapest informative layer first when the user has no preference (voice on a separate VO, a prop, wardrobe) · same length, ratio and platform as the original · real people on Seedance 2.5, references only, the original's resolution (720p by default), sound on · Nano Banana Pro for every image, 9:16, 2K (4K for close selfies) · every new person as Character A and B (two clearly different people, two nodes, count 1 each) · captions changed only where words changed · the same music, CTA and end card.

## Gotchas

- **Never in a variation:** the product and the feature, the UI (the user's screenshots or screen recording, the same in every version), claims, offer and CTA, the angle and the message, beats and timing, the hook mechanism. A change there is the multiplier or a new concept.
- **The border rule:** words changing beyond the identity-bound ones, or a new situation where another pain happens, is the multiplier, not a variation.
- **Different enough to count:** the tested difference reads at thumbnail size in the first second. A new T-shirt color teaches nothing.
- **The one-story test:** the layers still tell one life (a nurse needs the scrubs, the morning light and the tiredness).
- **Copied results stay** in a variation: rerun only the nodes that carry the changed layer, and read their prices before the approval.
- **Seedance by default for video** (2.5 for people, 2.0 for stylized and UI); the model and quality are a quiz question with price, time and pros and cons of each option (`../lyra-video-ad-generation/references/models.md` → Model choice); an original made on another model gets its versions on Seedance, said once in the plan. The original's movement to repeat → Seedance 2.5 with the original as a reference video. Kling, Veo, Gemini Omni and Runway only when the user asks for them by name.
- **A version for another segment changes the concept's segment part** in the Ads Manager name; motivation and awareness level stay.
- **Localizing a finished ad is done scene by scene,** never the whole ad in one generation: `references/build.md` → Localizing a finished ad.

## Reference files

| File | Read when |
|---|---|
| `references/thinking.md` | variation or multiplier, the eight layers, mode A or B, the one-story and "that's me" tests |
| `references/intake-and-map.md` | Step 1: the source, the V1 world card, Brand Kit and segments, the variation map, the quiz, defaults |
| `references/casting-and-world.md` | Step 1a: casting a person and building a world for a segment or market |
| `references/variation-sheet.md` | Step 2: lock list, world cards, line audit, side by side |
| `references/build.md` | the graph per source, variations, the layer map, the portrait rules, frame swaps, voice, connections |
| `references/prompts-and-run.md` | prompt rules per node, the clip pattern, run order |
| `references/checks.md` | truth and casting, deliverable and naming, common mistakes, quality gates, after the test |
