---
name: lyra-video-ad-generation
description: Base skill for video ads in Lyra. Builds a mobile app video ad end to end (brief, script, scenes, keyframes, clips, voiceover, music, Video Editor assembly) with scene consistency, de-slop and error handling. Use for "a 15-second video ad for my app", "a 30 s / 1 min ad", "a sequence of scenes", "stitch these clips", or a script or storyboard to produce. Holds the core video rules the smaller lyra video skills point to.
---

# lyra-video-ad-generation

The main video skill for Lyra: the core video rules (models, brief, audio, app UI, consistency, prompt craft, errors, de-slop) the smaller video skills point to. Open each reference only at the step that names it.

**Other skills, when you need them.** How a converting ad is built (six blocks, hook, CTA, end card, proof, the words concept / angle / hook, Ads Manager names): `lyra-ad-standard`, read it before planning. Structures to pick from: `lyra-ad-concepts`. Canvas: `lyra-workflow-layout`, read it now, it lays out every build before the first `run_node`. Assembly and captions (stage 3): `lyra-video-editor`, read it now. After the final render: `lyra-result-check`, straight away. The same finished video in another aspect ratio: `lyra-video-resize`. Format skills (UGC, hooks, short drama, UI motion, copy competitor, variations) add their own rules on top of this one.

**The 8 steps** every build follows (context and quiz, concept and plan, one approval message with the cost, build, pre-run check, credits and run, run and report, verify), variations, two different people A and B, picking results, links, follow-ups and failures: `lyra-workflow-steps`, read it now. Whose instructions win: the user's in this chat → the skills' defaults → the Brand Kit's facts.

**Fixed:** truth (no invented features, UI, numbers, reviews or offers), the Brand Kit's forbidden claims (enforced absolutely), brand safety (no profanity, politics, unsubstantiated health claims, competitor digs), Lyra's limits. Everything is built on the Brand Kit: the user's chat → the kit connected to the workspace or workflow → ask once.

## Start here

**Load first, before the quiz and before anything else:** the skill `lyra-workflow-steps` (the 8 steps, cards for every question, the character pick, the price). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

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

- The quiz and the plan: `references/video-steps.md` and `references/models.md`
- Before writing any prompt: `references/video-ads.md` and `references/consistency.md`
- The app on screen (a phone shot, an insert, any UI): `references/app-ui.md`
- Every video (every video has sound): `references/audio.md`
- The edit: the skill `lyra-video-editor`; after the render: the skill `lyra-result-check`

## What is specific to video in the steps

1. **Quiz:** the video question bank, the ending type included: `references/video-steps.md`.
2. **Format skill first:** a story of 30 s or longer, a cartoon or an animated story → `lyra-short-drama` (the story) and `lyra-short-drama-staging` (the build); a person talking to camera → `lyra-ugc-video`. Load it before the plan. **Plan:** a worked node table, one clip by default and when to split, the stages: `references/video-steps.md`. The concept and the best way to build: `references/video-ads.md`. Prices: `references/models.md`.
4. **Build:** the canvas sections for a video, frame links on frame models: `references/video-steps.md`. Prompts: `references/video-ads.md` → Prompt rules.
7. **Run:** sources → images → clips → Video Editor last (load `lyra-video-editor` for it), the report example: `references/video-steps.md`. Then load `lyra-result-check` and run it on the render.
8. **Verify:** `references/video-ads.md` → Quality gates.

## Defaults (the quiz's recommended options; say them if the quiz is skipped)

Reels / TikTok · 9:16 · length from the idea, no fixed default: Claude suggests the seconds the story needs and asks how long the user wants it (`references/video-steps.md`) · English · voiceover on · instrumental music as its own node in the Video Editor · Seedance 2.5 for real people, Seedance 2.0 for illustration and UI · 720p (1080p only on the user's choice, with its price) · sound on at generation · Nano Banana Pro for keyframes · two different characters A and B for any person · one result per node · captions asked in the approval message · CTA inside the video, the standard end card.

## Gotchas

- **Seedance 2.5 takes references only:** an image connected as first / last frame errors out.
- **Music under speech can't be removed.** Every clip where someone speaks gets the no-music sound line; our music is its own node. `references/audio.md`.
- **Count 2 is not a choice of character:** it returns the same face twice. Two nodes, A and B, two clearly different people (`lyra-workflow-steps`).
- **A text node never makes a character consistent:** only the character image connected as a reference, plus anchors repeated word for word in every prompt.
- **Never generated UI, logos, icons or badges.** Real screenshots, the user's screen recording as a layer, official files; no screens otherwise.
- **No on-screen text in video prompts:** text goes on in the Video Editor.
- **No model makes 60 s in one clip:** two 30 s halves, joined in the Video Editor.
- **The VO is about 1 s shorter than the video;** too long → cut words, never regenerate the video.
- **A rerun with an unchanged prompt fixes nothing:** change the prompt, reference or model.
- **The user's words are never rewritten:** brand, product and feature names and every word the user wrote stay exactly as given, in every language. Listen for them in each clip; a wrong word → regenerate only that short clip, never the whole video (`references/audio.md` → The user's words).
- **Exact audio or a word-perfect script → Talking Head, not Seedance speech:** Seedance changes words even with the audio connected as a reference; the Talking Head node keeps the given audio. Check every word after (`references/audio.md`).
- **One style, locked:** the style anchor is written once and repeated word for word in every image and video prompt. After a style change (2D to 3D, warmer, another look) update every node that shows the style and check every scene, not only the one edited (`references/consistency.md`).
- **Pace:** the picture changes every 2 to 3 s; plan more, shorter shots ("cut to" every 2 to 3 s). One unbroken shot longer than 3 to 4 s in a UGC or performance ad is a fail; a slow format (a slow song, a calm story) says its pace in the plan.
- **Split screen:** each half is generated for the cell it fills and merged in the Video Editor, never two full 9:16 clips shrunk into a stack (`lyra-video-editor` → Split screen).

## Reference files

Other skills point to these by their old names ("base Step 6", "base Reference C", "Part 1"): the table says where each one is now.

| File | Old name | Read when |
|---|---|---|
| `lyra-workflow-steps` | Part 1: Steps 1–8, Whose instructions win, Two different characters, Variations, Follow-ups, Runtime failures, Base prompt rules, Common mistakes (every skill) | the steps of every build |
| `references/video-steps.md` | the video parts of Steps 1, 2, 4, 7 | the video question bank, the plan example, canvas sections, run order, report |
| `references/video-ads.md` | Part 2 | what's specific to video: inputs, concept, best way to build, prompt rules, mistakes, quality gates |
| `references/models.md` | Reference A | models, prices, settings, longer than a model allows |
| `references/brief-and-script.md` | Reference B | the brief, claims and brand safety, scene fields, timing, montage |
| `references/audio.md` | Reference C | voiceover, music, the no-music rule |
| `references/app-ui.md` | Reference D | the app's screen in the video |
| `references/consistency.md` | Reference E | anchors, references by model, hand-off between clips |
| `references/prompt-craft.md` | Reference F | image and video prompt craft, phrase bank, checklist |
| `references/errors.md` | Reference G | something failed |
| `references/de-slop.md` | Reference H | preventing and spotting slop |
| `references/meta-app-ads.md` | Reference J | what works for app ads on Meta |
| `lyra-brand-kit` | Reference I | reading and using the Brand Kit (the source order is in "Fixed" above) |
