---
name: lyra-video-editor
description: 'Lyra Video Editor: assembly, mix, end card, text, captions (asked first, size 80, 75% height), pacing, keywords, SFX, render check, and 59/30/15 s cutdowns. The assembly stage of every Lyra video skill.'
---

# lyra-video-editor

The assembly and finishing skill for every Lyra video. The video skills (`lyra-video-ad-generation`, UGC, hooks, UI motion, short drama, copy competitor, variations, concept multiplier, fix) make the pieces: clips, voiceover, music, end card. This skill puts them together in the Video Editor (`video_composer`, 0 credits): it mixes the sound, adds text, captions and SFX, sets the pace, lays the end card, renders, checks the render and cuts the short versions. **It is the only source for the Video Editor and captions**; every other Lyra skill points here. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, the end card template and the hook text: `lyra-ad-standard`. The shared steps (one approval message, pre-run check, credits, picking a result, links, variations, open canvas, failures): `lyra-workflow-steps`. Audio and app UI rules: `../lyra-video-ad-generation/references/audio.md`, `../lyra-video-ad-generation/references/app-ui.md`. Canvas changes (cutdown editors, a "Final" section): `lyra-workflow-layout`. The finished video in another aspect ratio (a crop in a second Video Editor or a new generation): `lyra-video-resize`. After every final render: `lyra-result-check`.

**When it runs.** As stage 3 of a video skill: the plan already has the Video Editor node and the approval message already carries the captions question, so start at Step 2. On its own (edit, assemble, captions, music, end card, more dynamic, short versions): start at Step 1.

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
- **Clean up after connecting nodes:** opening or building the editor on connected nodes can lay every image source (app screens, the icon, keyframes) as a full-length layer. Remove every layer the edit plan doesn't name; the canvas ends on the last clip plus the end card, never later; the last 2 to 3 s are the scripted end card; every clip is trimmed to its own in and out, and one source is never laid twice by accident. Every Video Editor keeps at least one video node connected, or Edit Video stays greyed out for the user.
- **The edit stays in Lyra:** never render or composite a video outside Lyra (ffmpeg, another editor) and upload the finished file. If the edit needs something the editor can't do (a mask, a screen recording inside the phone, an alpha overlay), name what is missing, offer the closest way inside Lyra, and ask before doing anything else.
- **Captions read in chunks:** at least 2 to 3 words per caption, at most 2 lines, never over a face or the phone's UI.
- **Evals after every stage:** images before clips, clips before the edit, then the final render; one line in the chat each time (`lyra-workflow-steps`, checkpoint 4).
- **Done means rendered and checked:** the final render exists and `lyra-result-check` ran on it. Anything left (a render not run, a fix not made) is the first line of the reply. Work in a new variation ends with the original switched back to main. The report ends with "Rules read:" for the check and edit files (`lyra-result-check` and its files, `lyra-video-editor` checks).

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- Before building the edit: `references/editor-facts.md` and `references/plan-and-build.md`
- Captions (when the user said yes): `references/captions.md`
- Before and after the render: `references/render-and-report.md` and `references/checks.md`
- After the render: the skill `lyra-result-check`

## How to work

1. **Know the editor:** the composition fields as Lyra saves them, what the UI offers, known behaviour to check every time: `references/editor-facts.md`.
2. **Read, plan and build the edit** (order and trims, pace, punch-ins, layers, speed, transitions; voiceover, music, clip sound, SFX; the end card; on-screen text and keywords): `references/plan-and-build.md`.
3. **Captions**, only if the user said yes: `references/captions.md`.
4. **Pre-render check, render, edit check, report:** `references/render-and-report.md`. Then `lyra-result-check`.
5. **Short versions** (59, 30, 15 s): `references/cutdowns.md`.
6. **Mistakes and quality gates:** `references/checks.md`.

## Defaults

1080×1920, 1080p (720p for drafts), Fill · hard cuts · the picture changes every 2 to 3 s, a stronger interrupt at 7 to 10 s (slow concepts keep their pace) · the hook text on frame 1, a second hook of 8 to 14 words · VO at full volume from within 0.3 s, ending ~1 s before the end card · music 0.15 under speech, ~0.6–0.8 without, one track, the fade ends on the last frame · clips with speech keep their sound, others muted · no SFX unless the clip has them or the user asks · the CTA before the end card · the end card 1.5 to 3 s with sound to the last frame (2 s in 15 s, 3 s in 30 s), official logo and badge as layers · captions only when the user said yes: no box, size 80, at 75% of the height, highlight colour from the brand or the video, never Lyra's yellow · one Video Editor per language.

## Gotchas

- **Read the whole composition, change only the needed fields.** A rebuild from memory drops captions and volumes.
- **"Remotion render failed"** is almost always an empty or stale composition: run the pre-render check, fix, render again (free).
- **The timeline is the planned length,** never the music's length; no black tail.
- **Captions only on speech** (without speech they stay "Parsing…" forever), and a word check against the script every time: whispers drop whole lines.
- **The editor's brand-kit logo track didn't show in renders:** upload the logo and lay it as its own layer, then check it in the render.
- **A screen recording the user gives** goes in as its own layer, as is.
- **Keywords and text never over a face or on the caption band.**
- **The end card is never silent:** silence in the last 2–3 s is the most common defect in tests. Measure the last 2 s before you report.
- **One text at a time:** a CTA panel and the captions never say the same words together.
- **Split screen:** plan each half in the shape it fills before anything is generated. Top and bottom halves of a 9:16 frame are 1080×960: generate them in 1:1 and crop to the half; side by side halves are 540×1920: generate in 9:16 and crop to the column. The editor crops only at the canvas edge (`position`), it has no mask: push the extra part of each clip off the outer edge, and compose the subject in the part that stays (for columns, in the inner half of the clip). Each half fills its cell, no empty bands, no speed-up or freeze to make clips fit, and the two halves show different states (without the app and with it), never near-identical clips.
- **Reusing the user's footage:** old clips go into a new ad only where they fit it (same product, same language, no words that contradict the new script). A clip with burned-in captions, UI in another language, an old offer or another person's hands or face goes in only after cleanup (crop it out, cover it with the new caption band or an insert) or is rebuilt (screens from the real screenshots); never new captions laid over old ones. List each reused clip and what was cleaned in the plan.

## Reference files

| File | Read when |
|---|---|
| `references/editor-facts.md` | the composition fields, what the editor offers, known behaviour |
| `references/plan-and-build.md` | Steps 1 to 3: reading, the edit plan table, video, audio, SFX, end card, text and keywords |
| `references/captions.md` | captions: asking, style, colour, size and place, word check |
| `references/render-and-report.md` | Steps 4 to 7: pre-render check, render, edit check, report |
| `references/cutdowns.md` | 59, 30 and 15 s versions |
| `references/checks.md` | common mistakes and quality gates |
