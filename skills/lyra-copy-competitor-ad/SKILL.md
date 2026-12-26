---
name: lyra-copy-competitor-ad
description: Copy a competitor's video ad for a mobile app in Lyra. Analyses the reference video in the team's video creative classification standard (Lyra's Creative Analysis node every time, plus Claude's own frame by frame look), takes every fact from the user's Brand Kit, offers ways to retell the reference, rewrites the script for the brand and the request, then generates the new video. Two modes, close remake (same beats, timing and shots) or free adaptation (same idea and structure). Use for "copy this competitor ad", "make an ad like this one", "remake this video for my app", "do this TikTok / Reel for us", "analyse this ad and make ours", a Meta Ad Library or TikTok link to a video, or any video reference to adapt. Static ads, banners and carousels go to lyra-copy-competitor-static. Core video rules come from lyra-video-ad-generation.
---

# lyra-copy-competitor-ad

Takes a video ad that works for someone else, finds out **why** it works, and rebuilds that mechanism for the user's app: their pain, their feature, their person, their words, their brand. Five jobs in order: **analyse** the reference → **read the Brand Kit** and take every fact from it → **ask the user** how to retell it, with variations → **rewrite** the script → **generate** the new video. Open each reference only at the step that names it.

**Other skills, when you need them.** The six blocks of every ad, CTA, end card, proof and the words concept / angle / hook: `lyra-ad-standard` (read it before planning). The 8 steps of every build: `lyra-workflow-steps`. The base video rules (models, audio, app UI, consistency, errors, de-slop): `lyra-video-ad-generation`; if they disagree, the user wins, then this skill, then the base. The Brand Kit: `lyra-brand-kit`. Canvas: `lyra-workflow-layout`, before the first `run_node`. Assembly: `lyra-video-editor`. After the render: `lyra-result-check`.

**The format of the reference decides who builds the parts:** a person talking to the phone → `lyra-ugc-video` · the first 1 to 3 s, or several openings on the copied body → `lyra-video-hooks` · app screens, UI motion, the end card build → `lyra-ui-motion-video` · anything else → the base. **Statics** (one image, a carousel, several statics, a static from this video's key frame) → `lyra-copy-competitor-static`; for a video and a static from the same reference, run both on one Brand Kit sheet.

**Fixed:** the line between mechanism and identity (we copy how the ad works, never whose it is) · truth (no invented claims, reviews or numbers; the competitor's claims are never ours) · the Brand Kit's facts and forbidden claims · Lyra's limits · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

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

- The reference: `references/video-analysis-standard.md` and `references/analysis.md`
- Before writing: `references/copy-rules.md` and `references/transfer-map-and-script.md`
- The build: `references/build.md`; before the report: `references/checks.md`

## How to work

1. **Rules of copying and the two modes** (close remake or free adaptation): `references/copy-rules.md`. Read it first.
2. **The reference and the request** (sources, why this ad, what the user wants changed, defaults): `references/intake.md`.
3. **Analyse the reference** into one teardown with two layers (layer 1 the classification JSON, layer 2 the production breakdown), always with Lyra's Creative Analysis node first (it hears the sound, Claude can't), then Claude's own look for what it missed: `references/analysis.md`. Say in the plan what the node found. Layer 1 follows `references/video-analysis-standard.md` word for word.
4. **The Brand Kit sheet**, then **one message to the user**: the reference in 3 to 4 lines, the mode question in the kit's terms, 2 to 3 variations, the ending, only the open questions: `references/brand-kit-and-questions.md`.
5. **Transfer map and new script**, side by side with the reference: `references/transfer-map-and-script.md`. The concept for approval follows `lyra-workflow-steps` Step 2.
6. **Build and run** (the graph per reference format, the video reference policy, layout, prompt rules, run order): `references/build.md`.
7. **Check and hand over** (truth and rights, naming, mistakes, quality gates, reading the test): `references/checks.md`.

## Defaults (say them, don't ask)

Mode recommended by Claude, the user picks · same length, ratio and platform as the reference (9:16, Reels / TikTok if unclear) · English or the asked language · Seedance 2.5 for people, Seedance 2.0 for stylized or UI-led, 720p (1080p on the user's choice), sound on · Nano Banana Pro for every image · the reference video only analysed, not connected to generation · on-screen hook text on frame 1 is a second hook of 8 to 14 words · CTA inside the video, before the end card · the standard end card (1.5 to 3 s with sound), a native ending only when the user picks it · every person as Character A and B (two clearly different people, two nodes, count 1 each) · the competitor's name only inside the "Reference teardown" note.

## Gotchas

- **The Brand Kit is never skipped**, in the remake as much as in the adaptation. Gaps get pain hypotheses to confirm, a hidden screen or no claim, never something from the competitor's ad.
- **Teardown before script.** Frames every 3 s across the whole video, not the first frame; nothing invented, gaps marked "not seen" / "not heard".
- **Rewrite test on every line:** same job, new words; no run of about five words shared with theirs.
- **Look test on the whole video:** a viewer must not think ours is theirs. Change the person, place, palette or line until it passes.
- **Their claims, footage, music, UI and people never go in.** Our screens come from our screenshots or our screen recording (used as a layer in the Video Editor); missing → look on the store pages and the official site, then ask.
- **No "as in the reference" in a prompt.** Describe each shot in words; the model never sees their ad unless a video reference is connected on purpose (remake only, on request, with its job stated and a leak check).
- **Seedance by default for video** (2.5 for people, 2.0 for stylized and UI); the model and quality are a quiz question with price, time and pros and cons of each option (`../lyra-video-ad-generation/references/models.md` → Model choice). A signature movement to repeat, from footage we own → Seedance 2.5 with that video as a reference. Kling, Veo, Gemini Omni and Runway only when the user asks for them by name.
- **Page links from Ad Library or TikTok are not files.** Ask for the downloaded file or an upload in Lyra; don't retry the link.

## Reference files

| File | Read when |
|---|---|
| `references/copy-rules.md` | what we copy and never copy, the rewrite and look tests, remake vs adaptation |
| `references/intake.md` | Step 1: the reference, why this ad, the request, defaults |
| `references/analysis.md` | Step 1a: order of evidence, Creative Analysis node, Claude's own analysis, layer 1 and layer 2 |
| `references/video-analysis-standard.md` | writing or checking layer 1: taxonomy, schema, rules (Reference K) |
| `references/brand-kit-and-questions.md` | Step 1b and 1c: which kit, the sheet, gaps, conflicts, the message with modes, variations and the ending |
| `references/transfer-map-and-script.md` | Step 2: the map, the timing contract, word budget, hook, side by side table |
| `references/build.md` | the graph per format, video reference policy, layout, prompt rules, run order |
| `references/checks.md` | truth and rights, naming, common mistakes, quality gates, after the test |
