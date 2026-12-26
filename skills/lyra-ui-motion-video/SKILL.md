---
name: lyra-ui-motion-video
description: App UI creatives in Lyra with every UI text kept exactly as in the user's screenshots - UI motion video ads (real app screens, buttons, cards, logo and icon in motion), end cards by the team's standard, and App Store / Google Play screenshot sets with variants. Use for "animate my app screens", "UI animation / motion design ad", "floating phone video", "show the app in the video", "end card with install button", "packshot like the App Store", "store screenshots", "screenshot set for Google Play", or screenshots to bring to life. Core video rules come from lyra-video-ad-generation.
---

# lyra-ui-motion-video

Everything where **the app's interface is on screen**: UI motion video ads, UI moments inside other videos, the end card, and App Store / Google Play screenshot sets. One job above all: **the UI the viewer sees is the UI the user sent**, every word, number, icon and color the same. UI here almost always means a mobile app's own screens on a phone, its icon, logo and store presence; websites and dashboards follow the same rules. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, the end card template and the words concept / angle / hook: `lyra-ad-standard` (read it before planning). The 8 steps of every build: `lyra-workflow-steps`. The base video rules (models, audio, consistency, errors, de-slop): `lyra-video-ad-generation`; if they disagree, the user wins, then this skill, then the base. The Brand Kit: `lyra-brand-kit`. Canvas: `lyra-workflow-layout`, before the first `run_node`. Assembly: `lyra-video-editor`. After the render: `lyra-result-check`.

**Other skills point here for UI.** A hook that shows the app (`lyra-video-hooks`), a UGC creator with a phone moment (`lyra-ugc-video`), any ad with a screen: their UI moments follow this skill's fidelity rules, model choice and checks. This skill owns videos where the interface and the brand are the main character, the end card build, and store screenshot sets.

**Fixed:** UI fidelity · truth (no features, numbers, ratings or badges the app doesn't have) · the Brand Kit's facts · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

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

- Every screen: `references/fidelity-and-screens.md`
- A phone in a hand or an end card: `references/phone-shot-and-end-card.md`
- The build: `references/build.md`; before the report: `references/checks.md`

## How to work

1. **Fidelity rules, asking for the screens, setting expectations, the fidelity ladder:** `references/fidelity-and-screens.md`. Read it first, every time.
2. **Which model for UI, how to think about UI motion, lifehacks:** `references/models-and-craft.md`.
3. **Assets and the fidelity map, the concept for approval, the style library:** `references/intake-concept-styles.md`. Approval as in `lyra-workflow-steps` Step 2.
4. **The phone shot** (screenshot + person or scene in one image) and **the end card** build: `references/phone-shot-and-end-card.md`.
5. **Build and run** (the graph per case, the Video Editor, layout, run order, prompt rules): `references/build.md`.
6. **Store screenshot sets** and store requirements: `references/store-sets.md`.
7. **Check and hand over** (truth, mistakes, quality gates, naming, after the test): `references/checks.md`.

## Defaults (say them, don't ask)

Reels / TikTok · 9:16 · 15 s (6 to 20 s for social) · English · no person on camera unless the concept needs one · VO on, or music-led with editor text · instrumental music · Seedance 2.0 with frames, 720p (1080p on the user's choice), sound on · Nano Banana Pro for every design frame, 9:16, 2K · clips 4 to 6 s joined in the Video Editor · on-screen text on frame 1 is a second hook of 8 to 14 words · the CTA in the VO or as editor text before the end card · the standard end card 1.5 to 3 s, sound to the last frame (a native ending only when the quiz picks it) · every person as Character A and B (two clearly different people, two nodes, count 1 each).

## Gotchas

- **Never invent or change anything in the UI.** Not in the user's screenshots or screen recording → not on screen. One screenshot → a one-screen video, no next screen.
- **Screenshots by default; a screen recording goes in as a layer** in the Video Editor (trim, zoom, speed), the most exact UI there is.
- **No text in a video prompt.** Headlines, captions, CTA and offer are added in the Video Editor; the only text a model may show is the UI already in its frame, kept unchanged.
- **Check every combined image against the screenshot** before any video is made from it. A wrong letter in a frame becomes a wrong letter in the whole video.
- **The more UI, the shorter the clip and the lower the rung.** Anything read word for word that keeps failing goes in as the original file on top.
- **Logo, icon and store badges are never generated**; no drawn install button on the end card, the arrow points to the platform's own.
- **Seedance by default for video:** Seedance 2.0 with frames for every UI shot, 2.5 for person-led clips; the model and quality are a quiz question with price, time and pros and cons of each option (`../lyra-video-ad-generation/references/models.md` → Model choice); Kling, Veo, Gemini Omni and Runway only when the user asks for them by name.
- **Image Translation never on UI screenshots:** localized app screenshots, only captions written per language.

## Reference files

| File | Read when |
|---|---|
| `references/fidelity-and-screens.md` | the hard rules, asking for screens, screenshot quality, "UI is hard", the fidelity ladder |
| `references/models-and-craft.md` | picking the model per UI moment, what UI motion is, motion principles, lifehacks |
| `references/intake-concept-styles.md` | Step 1 assets and the fidelity map, Step 2 the concept, the style library |
| `references/phone-shot-and-end-card.md` | a screenshot with a person or a scene; building the end card by the standard |
| `references/build.md` | the graph per case, Video Editor, layout, run order, prompt rules per node |
| `references/store-sets.md` | App Store / Google Play screenshot sets and their rules |
| `references/checks.md` | truth and fidelity, common mistakes, quality gates, deliverable and naming, after the test |
