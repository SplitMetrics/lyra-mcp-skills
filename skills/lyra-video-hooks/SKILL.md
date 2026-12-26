---
name: lyra-video-hooks
description: Hooks for mobile app video ads in Lyra. Finds the audience's real pains (Brand Kit, reviews), turns them into 20 to 30 stem situations, writes hooks for each format from them, scores them with the team's rubric (30 to 4) and builds the four winners as finished videos on one shared body for an A/B test. Use for "hooks for my app", "4 hook variants", "write hooks / a hook bank", "score these hooks", "a visual hook", "a catchy / brainrot hook", "hook multiplier", "new hooks on this winner", "test new openings on this ad", "the hook is weak / hook rate dropped", "a stronger first 3 seconds", or a Lyra Hook template. The hook rules themselves live in lyra-ad-standard; builds follow lyra-video-ad-generation.
---

# lyra-video-hooks

Writes hooks from the audience's real pains, picks four by a checkable rubric, and turns them into finished videos in Lyra. This skill is **MORE** in More / Better / New: new openings on the same body, CTA and ending, so each test isolates the hook. Open each reference only at the step that names it.

**Other skills, when you need them.** What a hook is (four layers, mechanisms, awareness levels) and how not to sound like an ad: `lyra-ad-standard` (`../lyra-ad-standard/references/hook.md`, `../lyra-ad-standard/references/not-like-an-ad.md`) — read them before writing. Building the videos: `lyra-video-ad-generation` (its SKILL.md and the references its steps name). Canvas: `lyra-workflow-layout` before the build. Assembly: `lyra-video-editor`. A UGC body: `lyra-ugc-video`. A hook that shows the app: `lyra-ui-motion-video`. After the render: `lyra-result-check`.

**Fixed:** truth (no invented claims, reviews or numbers), the Brand Kit's facts and forbidden claims, Lyra's limits, the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Start here

**Hooks as text only ("write 10 hooks") are the same process, not a shortcut:** the Brand Kit (`get_brand_context`) and the brand's past ads first, then the pain map, ~30 stem situations, all ~30 scored by the rubric with the scores shown, the corrections, and only then the hooks asked for. Never hooks from general knowledge of the app. The on-screen text follows the hook's sound: a spoken hook gets a short line (up to ~40 characters), a silent one the full 8–14-word sentence.

**Load first, when the hooks become videos:** the skills `lyra-workflow-steps` (the 8 steps, cards for every question, the character pick, the price) and `lyra-video-ad-generation` (the base video rules). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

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

- The pains: `references/pain-map-and-research.md`, then the 20–30 situations: `references/stem-hooks.md`
- Writing: `references/writing-one-hook.md` and `../lyra-ad-standard/references/hook.md`; scoring all ~30, not 10: `references/rubric-format-corrections.md`
- Before showing the four: `references/common-mistakes.md`
- Building the videos: `references/build.md`

## How to work

1. **Pains first.** Brand Kit → pain map; voice of customer from the store page and reviews; the intake quiz; first ideas in the first reply: `references/pain-map-and-research.md`.
2. **Stem situations.** 20 to 30 concrete core situations, each with one vivid detail, built from the pain map: `references/stem-hooks.md`.
3. **Hooks per format.** From each stem, the hook for the format it will be shot in (casual or expert talking creator, AI voiceover, micro-drama, song, caption post, UI, static). Draw on `references/hook-base.md` and, for feed-native formats, `references/catchy-and-brainrot.md`. Write each hook by `references/writing-one-hook.md`. About 30 hooks in total.
4. **Score and pick four** with the rubric below; format corrections in `references/rubric-format-corrections.md`; a worked example in `references/example-pawly.md`.
5. **Show the user** the four, the reserve and the choice (below). After the yes, save the full bank with scores in a "Hook bank" text node.
6. **Build** on one shared body: mode A (hook multiplier on an existing ad; the existing ad goes through a Creative Analysis node before any hook is written, since the agent can't hear its sound or timing) `references/hook-multiplier.md`, or mode B (short hook-led ads); graph, Video Editor per hook, run order, prompts: `references/build.md`. A Lyra Hook template: `references/hook-templates.md`.
7. **Check and hand over:** `references/common-mistakes.md`, then `references/after-the-test.md`.

## Hook selection rubric (30 → 4)

Score every hook in its format: spoken line + first frame + on-screen text together.

**Pass 1, drop at once if any:** invented numbers or facts (not in the Brand Kit); forbidden claims; opens with the brand or logo; no bridge to our pain (clickbait); can't be produced in this format (missing UI, hard physics, crowded scene); shames the viewer; duplicate of another hook (keep the stronger one).

**Pass 2, score 0/1/2 each (max 12):**
1. Open loop: the viewer wants to know what happens; the answer comes 5–10 s later.
2. Concrete: one vivid detail, a place, a moment you can picture.
3. "That's me": the segment recognises its own moment; words fit the awareness level.
4. Not an ad: sounds like a person telling a friend; no AI tropes ("we need to talk", "you need to see this", "game-changer").
5. Works muted: first frame already moving; the on-screen text is a second hook: one full first-person sentence with a concrete stake and a withheld reason ("I buried one of my three plants because I didn't know this"). Never a caption of the picture, a feature ("scan in 2 seconds") or a short fragment ("one couldn't be saved"). Readable in 2–3 s.
6. Bridge: the product is the natural answer to the loop.

Shortlist: ≥ 9 and no 0 on criteria 1 or 3. Tie → the VO that fits 3 s (≤ 15 words) and the stronger on-screen text. A 7–8 with a strong idea gets one rewrite of its weakest criterion, then a re-score.

**Pass 3, pick 4 from the shortlist:** four different hook mechanisms; at least two different pains (reasons, not wordings); one safe (closest to proven winners) + one strangest; all four fit the same ad body (a hook that needs its own body = a new concept, bank it). Highest scores win within these rules. Keep the rest of the shortlist for the next round.

The rubric doesn't predict the winner (the test does): it drops the weak and builds a four the test can teach something from.

## What to show the user

- The four: hook, mechanism and pain, score, one line "what it tests".
- The reserve from the shortlist: one line per hook.
- The full score table only on request, or as a text node on the canvas.

## Defaults (say them, don't ask)

Cold traffic · about 30 hooks scored, 4 built · 9:16 · Reels / TikTok · English · mode A (body + hook) when a body exists, otherwise mode B: 10–15 s ads · Seedance 2.5 for people, 2.0 for stylized or UI · 720p · sound on.

## Gotchas

- Four hooks with the highest scores are usually one idea in four wordings: pick by Pass 3, not by score alone.
- **Never show a pick without its score:** each of the four with its score out of 12 and what it tests; "safe pick, strange one" without numbers is not the rubric.
- **On-screen hook text, length by the sound:** a spoken hook → up to about 40 characters (a longer line goes to the VO, the text gets the short version); no speech in the hook → the full sentence, about 8–14 words in two lines (`lyra-ad-standard`).
- **Read the brand's earlier hooks first** (`list_workflows`, the hook banks and scripts): no line, number device or routine from them again ("plant number four", "every Sunday"), and no stock device the category is full of.
- On-screen text that captions the picture or repeats the VO: it must be its own hook (criterion 5).
- A strong hook that needs its own body is a new concept, not a hook variant: bank it.
- Body, music, CTA or ending differ between variants: lock everything after the cut point.
- A clip where someone speaks comes with music under the voice: the no-music sound line in every clip with speech.
- Hook clip set to 1.5 s is rejected: generate 4–5 s, trim in the Video Editor.
- Different face in hook and body: a still of the body's person as reference, or a faceless hook.
- Hooks written from the feature list: pains from reviews and real moments (stems), not features.

## Reference files

| File | Read when |
|---|---|
| `references/pain-map-and-research.md` | Step 1: pain map, voice of customer, quiz, debug from the numbers |
| `references/stem-hooks.md` | Step 2: stem situations, hooks per format, talking-creator rules |
| `references/hook-base.md` | Step 3: visual, verbal and sound hooks; awareness levels; what feels stale |
| `references/catchy-and-brainrot.md` | Step 3: feed-native formats (talking object, micro-drama, split screen, chat) |
| `references/writing-one-hook.md` | writing each hook: frame, line, on-screen text, sound |
| `references/rubric-format-corrections.md` | scoring hooks in a given format |
| `references/example-pawly.md` | a worked example of the rubric |
| `references/hook-multiplier.md` | mode A: new hooks on an existing body |
| `references/build.md` | building: graph, clip length, Video Editor per hook, run order, prompts |
| `references/hook-templates.md` | a Lyra Hook template fits or was picked |
| `references/common-mistakes.md` | before the run, and when something went wrong |
| `references/after-the-test.md` | reading the test, the next round |
