---
name: lyra-fix
description: 'Fix one part of a finished Lyra video or image ad without rebuilding it. Finds the node where the problem is born, changes only what was asked by editing the finished image on Nano Banana Pro instead of generating it again (for video: the fixed image, then the clip again from it), checks that nothing else moved, reruns only what depends on it, renders again and reports the new result, the workflow link and the credits. Use for "the ending feels weak", "fix the ending", "something looks off", "regenerate scene 3", "change her sweater", "another ending", "she has six fingers", "the logo is warped", "the screen text is wrong", "redo banner C2", "fix the headline on card 4", "louder music", "go back to the old one", or a problem found by lyra-result-check. Not for another story, person, angle, audience, size or language (those are variations with their own skills).'
---

# lyra-fix

The repair skill for every Lyra creative, video and image. The creative skills build the ad; this one fixes a part of it after it exists: find where the problem is born, change that one thing, check that nothing else moved, rerun only what depends on it. **The goal:** the user says what is wrong in their own words ("she has six fingers in scene 3") and gets back the same ad with only that fixed, the price named before anything runs, and the old version still there to go back to. Open each reference only at the step that names it.

**The one thing to understand.** Changing one word in a prompt and running the node again does **not** change one thing: Lyra's models have no fixed seed, so the face, pose, light and framing come out different too. Only an **edit of the finished image** (the old image connected to Nano Banana Pro, "change only …") keeps the rest. For a video: fix the image the clip is made from, then generate the clip again from it.

**Other skills, when you need them.** The shared steps (pre-run check, credits, picking a result, links, open canvas, runtime failures, variations): `lyra-workflow-steps`. The base rules: `lyra-video-ad-generation` (video) or `lyra-static-image-generation` (images). The Video Editor, captions and on-screen text: `lyra-video-editor` (free fixes). Canvas changes: `lyra-workflow-layout`. Problems found by `lyra-result-check` come here; after the fix it checks again.

**Fixed:** change only what was asked · edit the result instead of regenerating it · fix at the source · compare old and new before calling it fixed · the cost in the same question · never an unchanged rerun · the old results kept · the right links.

## Start here

**Load first, before the quiz and before anything else:** the skill `lyra-workflow-steps` and the base skill of the format (`lyra-video-ad-generation` for a video, `lyra-static-image-generation` for an image). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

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

- First: `references/fix-or-variation.md`
- Before any change: `references/find-and-change.md`
- Before the rerun: `references/reruns-and-plan.md`
- The run and the report: `references/run-and-report.md`; before the report: `references/checks.md`
- After the fix: the skill `lyra-result-check` on the fixed part

## How to work

1. **Fix or variation:** a new person, story, angle, opening, size or language is a variation and goes to its skill: `references/fix-or-variation.md`.
2. **Find the node where the problem is born, then pick the cheapest change that works** (another existing result, a Video Editor change, an edit on Pro, a clip again from the fixed image, an insert, a prompt change, another model): `references/find-and-change.md`.
3. **What reruns, the plan and its cost in one question, in place or in a variation:** `references/reruns-and-plan.md`. Free fixes run straight away; everything paid waits for the yes.
4. **Run, compare, pin the new result, put it back in the edit, report:** `references/run-and-report.md`. Then `lyra-result-check` on the fixed part.
5. **Mistakes and quality gates:** `references/checks.md`.

**Keep the winner, change one thing** (a winning ad with one element changed for a test): `references/change-one-thing.md`. Ask "everything else identical?" first; frames edited on Nano Banana Pro and animated first to last frame beat a video reference for a small change.

## Gotchas

- **A fix made in a new variation leaves a readable canvas:** if the copy has no sections or STEP notes, lay it all out by `lyra-workflow-layout`, not only the new node.
- **Editing inside an image exists in Lyra** ("Tap to edit": Edit, Inpaint, Crop, Expand). Without an MCP tool for it, use the Nano Banana Pro edit node, or the editor in the user's browser: `references/find-and-change.md`. Never tell the user that Lyra can't edit an image.

- **Text and logo in a video are cheaper in the edit:** on-screen text and captions are fixed in the Video Editor for free; never a new clip for them.
- **Wrong screen text** → a UI insert from the user's screenshot or screen recording, not a new clip.
- **Pin the new result** on every node after it, or the edit keeps the old one.
- **Two rounds that don't fix it → stop:** the total so far and the other ways.
- **A style fix touches every scene:** a change to the look (2D, 3D, palette, light) goes into the style block of every node and every scene is checked after it, not only the one that was asked about.
- **"Go back"** = pin the old result again; nothing is deleted.
- **A new clip stays on the model the ad was made on** when it is in the recommended list (`../lyra-video-ad-generation/references/models.md`), else Seedance. Kling, Veo, Gemini Omni and Runway only when the user asks for them by name.

## Reference files

| File | Read when |
|---|---|
| `references/fix-or-variation.md` | deciding whether it is a fix at all |
| `references/find-and-change.md` | Steps 1 and 2: finding the node, the change ladder, writing the change, image edits, video, one element in several nodes |
| `references/reruns-and-plan.md` | Steps 3 to 5: the rerun list, the one-question plan with credits, in place or a variation, going back |
| `references/run-and-report.md` | Steps 6 and 7: pre-run check, run, compare, pin, the report |
| `references/checks.md` | common mistakes and quality gates |
| `references/change-one-thing.md` | a winner with one element changed: frames path, video to video, the splice |
