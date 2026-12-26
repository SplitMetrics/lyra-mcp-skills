---
name: lyra-ugc-video
description: UGC style video ads for mobile apps in Lyra, a realistic person talking to the phone camera in a real place, with their own voice and a speech built from the audience's pain, usually opened with a hook from lyra-video-hooks. Use for "a UGC video", "UGC ad for my app", "a creator / influencer style ad", "talking head", "testimonial style", "storytime", "car vlog", "street interview", "a skit", "day in my life", "honest review", or a Lyra UGC or Talking Head template. Core video rules come from lyra-video-ad-generation.
---

# lyra-ugc-video

Makes UGC style video ads for mobile apps, judged by installs, trials and payers. It casts a believable person from the Brand Kit's audience, puts them where the pain actually happens, gives them a voice that fits, writes what they say from the audience's real problem, then builds and runs the video in Lyra. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, end card, proof and the words concept / angle / hook: `lyra-ad-standard` (read it before planning). The 8 steps of every build: `lyra-workflow-steps`. The base video rules (models, audio, app UI, consistency, errors, de-slop): `lyra-video-ad-generation`; if the two disagree, the user wins, then this skill, then the base. The opening: `lyra-video-hooks`. Canvas: `lyra-workflow-layout`, before the first `run_node`. Assembly: `lyra-video-editor`. After the render: `lyra-result-check`.

**Fixed:** truth (no invented claims, reviews or numbers; an AI person is never a real customer), the Brand Kit's facts and forbidden claims, Lyra's limits, the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

**Four pillars, one story, all from the audience's pain:** the **person** (who talks, and why this viewer listens) · the **place** (where and when the pain happens) · the **voice** (how they sound) · the **speech** (what they say, in the audience's words, one real feature). An office worker at 7 am on her doorstep in brand-new running shoes, a bit out of breath, saying what every "I'll start Monday" person thinks: one idea. A glossy model in a studio saying "this app changed my life": four mismatched ideas.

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

- Step 1: `references/intake-and-concept.md`, then the one picked profile in `references/formats/`
- Before the characters: `references/person.md`
- Before the script and the prompts: `references/voice-and-speech.md` and `references/prompts.md`
- The app on screen: `references/app-ugc.md`; the hook: `references/hooks-in-ugc.md`
- The build: `references/build.md`; before the report: `references/checks.md`

## How to work

1. **Brand Kit, pain map, pain moment, quiz:** `references/intake-and-concept.md`. How UGC works for an app (make the invisible app felt, one feature, the store promise, triggers, polish level, category guide): `references/app-ugc.md`.
2. **The UGC concept** for approval: pain moment, persona, place, camera setup, format, hook options, spine with the lines, clip plan, music, ending (`references/intake-and-concept.md`).
3. **Person:** `references/person.md`. **Place and camera setup:** `references/place-and-camera.md`. **Voice and speech:** `references/voice-and-speech.md`. **The opening:** `references/hooks-in-ugc.md`. **The format:** its profile from the table below. **A Lyra UGC template:** `references/templates.md`.
4. **Build and run:** graph, clip plan, music, Video Editor and ending, layout, run order: `references/build.md`. Prompts, the clip pattern and de-slop: `references/prompts.md`.
5. **Check and hand over:** truth and AI disclosure, naming, mistakes, quality gates, reading the test: `references/checks.md`.

## Formats

One shared pipeline, fourteen format profiles. Pick exactly one from the pain moment and the user's words (selfie is the default), say it in the concept, and read only that profile. A profile holds what is specific to its format: camera and place, spine with an example, build row, sound, templates, what to watch out for.

| Format | What the viewer sees | Read |
|---|---|---|
| selfie (default) | one person grabs the phone and says it now | `references/formats/selfie.md` |
| vlog | walk and talk, or the car (parked or a mount) | `references/formats/vlog.md` |
| storytime | a quiet confession from bed or the couch, the app is the turn | `references/formats/storytime.md` |
| routine | GRWM, day in my life POV, the app in one moment | `references/formats/routine.md` |
| tutorial | "how I do it", step by step, the app does a step | `references/formats/tutorial.md` |
| review | honest review or objection first, one small true drawback | `references/formats/review.md` |
| first-try | first open on camera, an honest reaction | `references/formats/first-try.md` |
| old-way-vs-app | her old system, then the app | `references/formats/old-way-vs-app.md` |
| street-interview | a mic, a question, a stranger's answer | `references/formats/street-interview.md` |
| skit | two people, hidden cam, a couple | `references/formats/skit.md` |
| podcast | a podcast or insider clip, a confident opinion | `references/formats/podcast.md` |
| vo-moments | silent moments of her day, her voice over them | `references/formats/vo-moments.md` |
| asmr | whisper, close mic, a calm room | `references/formats/asmr.md` |
| hook-led | an object POV or door opening, then she talks | `references/formats/hook-led.md` |

**Pain → format, in short:** a feeling → selfie or storytime · a moment in the day → vlog or routine · a method → tutorial · a doubt → review · a new or surprising app → first-try · a social pain → skit or street-interview · a trust problem → podcast · a calm category → asmr · a tired opening → hook-led.

## Defaults (say them, don't ask)

Cold traffic · Reels / TikTok · 9:16 · length suggested from the idea and asked, the end card included · English · one persona, as Character A and B (two clearly different people, two nodes, count 1 each) · native speech in the clip, no separate voiceover · hook from `lyra-video-hooks` · CTA in the speech before the ending · ending: the standard end card (1.5–3 s with sound), native only when the quiz picks it · captions asked in the approval message · phone screen hidden unless there are screenshots or a screen recording · Seedance 2.5, references only, 720p (1080p on the user's choice), sound on, duration adaptive · Nano Banana Pro for every image, 9:16, 2K (4K for close-up selfies).

## Gotchas

- **Seedance 2.5 recommended for UGC**, references only (its first / last frame fields error out). The model and quality are still a quiz question with prices, times and pros and cons (`../lyra-video-ad-generation/references/models.md` → Model choice); HappyWan is the cheaper pick, MiniMax H3 the cheapest (expressive, but its sound must be lowered in the edit).
- **Music under the live voice can't be removed.** Every clip with speech says "Only her live in-camera speech and the room's natural sounds; no music, no background music, no soundtrack, no score"; our music, if any, goes in the Video Editor.
- **The phone is the camera.** Every prompt says who holds it and how; it never mentions a second phone in the scene, and the screen faces her unless there is a real screenshot.
- **No default AI casting:** never the young, slim, glossy haired, studio clean woman the image model gives when nothing is said. Vary age, body, look, style and setting across the brand's ads; offer 2 to 3 casting ideas from the audience in the concept, then A and B from the pick.
- **A plastic image makes a plastic video.** Check skin and room on the character image before spending video credits.
- **Too many words breaks lip-sync.** About 2.5 words per second, one short sentence per 3–5 s, the speech ends about 1 s before the clip ends. Count them.
- **The CTA lives in her speech**, before the ending; "Download" on the end card is not the CTA.
- **On-screen text on frame 1 is a second hook**, not a caption of the line.
- **An AI person is never a real customer or expert:** no fake testimonials, ratings, "verified user", white coats or titles.
- **Hook and body by the same person:** same character card and voice anchor, or they won't cut together.
- **TikTok pace:** a new shot every 2 to 3 s (at least 10 cuts in 30 s): plan more, shorter shots and "cut to" inside a clip. Two long single-shot clips are a fail, even when she talks well.
- **The user's words and the user's audio:** brand words are said exactly as given, never rewritten; an audio file to keep, or a script to say word for word, goes on a Talking Head node with that audio, not Seedance speech (`../lyra-video-ad-generation/references/audio.md`).

## Reference files

| File | Read when |
|---|---|
| `references/app-ugc.md` | thinking the idea: principles, what feels stale, how an app is made visible, triggers, polish level, category guide |
| `references/intake-and-concept.md` | Step 1 and 2: Brand Kit fields for UGC, pain moment, quiz, the concept with an example |
| `references/person.md` | casting, the character card, realism, image settings, two personas |
| `references/place-and-camera.md` | the place of the pain, phone optics, the eight camera setups |
| `references/voice-and-speech.md` | voice anchor, language, off-camera voice, the spines (15 s, 30 s, others), speech rules |
| `references/hooks-in-ugc.md` | when to use the hook skill, how the two work together |
| `references/formats/*.md` | the picked format only (table above) |
| `references/templates.md` | the user picked a Lyra UGC template: how to adapt it |
| `references/build.md` | the graph per case, clip plan, music, Video Editor and ending, layout, run order |
| `references/prompts.md` | writing prompts, the clip pattern, the prompt checklist, de-slop |
| `references/checks.md` | truth and AI disclosure, deliverable and naming, common mistakes, quality gates, after the test |
