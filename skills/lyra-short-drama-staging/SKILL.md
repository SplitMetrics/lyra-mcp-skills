---
name: lyra-short-drama-staging
description: Stages an approved short drama story for AI video and builds it in Lyra - splits it into as few whole generations (takes) as the model can hold, fixes the opening and held frame of every take and the seams between them before writing any take, writes a take card for each (what the camera sees first, whose face proves what, the other person's action, two signals, the held frame), then the build sheet, the cast and location images, the clip prompts on Seedance, voices, music, the Video Editor and the cutdowns. Use after lyra-short-drama, or for "stage this drama", "storyboard this story", "turn the beat sheet into clips", "build the drama in Lyra", "takes and keyframes for this script", or any finished drama script, synopsis-based script or older staging plan to produce.
---

# lyra-short-drama-staging

Turns a finished short drama story into a film in Lyra made of **the fewest generations that will do**. Where two generations meet is where a generated film looks most fake, so every take is as long a piece as the model can carry, written in enough detail to come out right the first time and to cut cleanly against the takes on either side. The order of work is **frames before takes**: first we fix the frames where takes meet, then we write what happens between them. The story comes from `lyra-short-drama`; this skill doesn't rewrite it silently and doesn't accept it blindly either: it thinks through every take, hook and seam and **proposes** (an extra take, a different way in), and the user decides.

**Other skills.** The 8 steps of every build (approval with the cost, pre-run check, run and report): `lyra-workflow-steps`. Core video rules (models, prices, audio, app UI, consistency, errors, de-slop): `lyra-video-ad-generation`. Canvas: `lyra-workflow-layout`, before the first `run_node`. Assembly, captions, cutdowns: `lyra-video-editor`. After the render: `lyra-result-check`. End card: `lyra-ad-standard`.

**Fixed:** the approved story's drop, the app's entry and the ending; approved lines, cast and claims; the Brand Kit's facts; no generated text, UI, logos or badges; no music inside a clip where someone speaks; the user's explicit choices.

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

- The takes: `references/takes.md` and `references/take-card.md`
- The cast and places: `references/cast-and-consistency.md`
- The prompts: `references/clip-prompts.md`; the build: `references/build-in-lyra.md`
- Before the report: `references/checks.md`

## How to work

1. **Inputs.** A beat sheet, a written script, a synopsis or an older staging plan; it needs a hero, events, the app's entry and an ending (only a topic → stop and offer `lyra-short-drama`). Plus the app and category, platform and length, the look, the language, 9:16, the model's length ceiling (`list_node_configs`; Seedance 2.5 up to 30 s, 2.0 up to 15 s). From a synopsis or unbroken text, first a **quick plan** in chat (takes as a list, total seconds, 3–5 proposals with cost, what's missing) and wait for "ok".
2. **Split into takes** (`references/takes.md`): a new take only for a new place or the length ceiling.
3. **The frame chain** (`references/seams.md`): the opening and held frame of every take and every seam, before any take is written. Read the seam lines alone, in order: a story should come out.
4. **Time per take:** a table of take, type, seconds and reason; the two or three takes that carry the film get the model's full length; when the total overflows, shorten the win and keep the pain.
5. **Write each take** between its frames with its take card (`references/take-card.md`, `references/frame-grammar.md`), then the **staging plan** for approval (`references/staging-docs.md`), with the decisions and proposals.
6. **After "ok": the build sheet** (English, one row per generation) and the build in Lyra: cast and places, phone images, clips, voices, music, Video Editors (`references/build-in-lyra.md`, `references/cast-and-consistency.md`, `references/clip-prompts.md`).
7. **Run with two stops:** the cast (A and B per person, shown in the chat, the user picks) and a pilot take; then the rest. Report, then `lyra-result-check`. Checks and naming: `references/checks.md`.

## Gotchas

- **One generation, one place:** a second location inside a take almost always breaks it. Parallel action (she overhears him) stays in one take, both faces in it.
- **A video model fills every second you give it:** set a take's length by its type, not by the beat sheet's timing.
- **Movement that runs through a cut looks like a glitch:** a take ends still, the next one moves. Keep speech and sharp sounds out of a take's first and last 1–2 s.
- **Never give a take its neighbour's frame as a reference:** the model copies it.
- **Every face the take depends on gets a close-up of its own, named in the prompt;** someone seen from behind or as a silhouette doesn't count.
- **Geography breaks quietly:** write where each object stands relative to the camera and the hero (a leaf can't fall on the keyboard from a plant behind her).
- **Show the choices in the chat.** After the cast runs, show A and B of each person with `show_run_results` and ask which; never leave the user to look in the nodes. Set the pick yourself.
- **The phone screen only from the real logo or screenshots,** else turned away; no notifications or OS UI; no feature names on cards.
- **One style for the whole film:** the style block is the same words in every take. A style change goes into every take and every take is checked after it; a fix to one scene must not push another back to the old look (`../lyra-video-ad-generation/references/consistency.md` → Style lock). Iterate on the same node; a second look to compare goes into a variation.

## Reference files

| File | Read when |
|---|---|
| `references/takes.md` | splitting the story into generations, take types and their seconds |
| `references/seams.md` | the frame chain: opening and held frames, seams, the seam readout |
| `references/take-card.md` | writing a take: the three questions, the usual first-pass problems |
| `references/frame-grammar.md` | direction, together or apart, shot sizes, the listener, situation patterns, whole-film audits, the take checklist |
| `references/staging-docs.md` | the staging plan and build sheet templates, decisions and proposals |
| `references/cast-and-consistency.md` | character cards, sheets A and B, place images, references per take, the phone moment, voices |
| `references/build-in-lyra.md` | the graph per look, the pilot gate, run order, Video Editor, layout, cutdowns |
| `references/clip-prompts.md` | the look and style anchors, dialogue modes, voice lock, prompt rules, patterns, music, captions, cards |
| `references/checks.md` | de-slop, common mistakes, quality gates, naming, after the test |
