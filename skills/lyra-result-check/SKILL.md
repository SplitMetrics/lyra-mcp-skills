---
name: lyra-result-check
description: Check a finished Lyra video or image ad, automatically after every final render. Runs Lyra's evals on the result first, and only then looks itself - opens the result file in a browser, takes frames at every spoken line and every cut (every card, size and language for images) at full resolution, checks faces, hands and fingers, phone screen text and the logo, captions over faces and warped text, measures the sound (levels, clipping, silence, hard end, music under the voice), then reports "checked 14 frames, 2 problems" with the problem frames as pictures and a fix for each through lyra-fix. No browser → the evals, then a check list with timecodes for the user. Use after a render or a fix, and for "check the video", "look at the result", "any defects?", "is it ready to launch", "check the statics".
---

# lyra-result-check

Looks at a finished Lyra video or image ad the way a careful reviewer would, so the user doesn't find the six fingers, the misspelled app name or the cut-off music after launch. Claude opens the result file in a browser, takes frames at the moments that matter (every spoken line, both sides of every cut, the phone and hand moments, the CTA, the end card), looks at them at full resolution, measures the sound, and reports. **The goal:** one short answer, "Checked 14 frames, 2 problems", each with its time, scene, a picture of the frame, what is wrong and a fix with its price. Nothing invented, nothing graded without being seen or measured. Open each reference only at the step that names it.

**Other skills, when you need them.** What a finished ad must have (hook on frame 1, the CTA, the end card): `lyra-ad-standard`. Shared steps (links, picking a result, open canvas, credits): `lyra-workflow-steps`. The edit (composition, caption size and place): `lyra-video-editor`. Every fix: `lyra-fix`, only after the user's yes.

**The order never changes: evals first, own look second.** Same for videos and images. The Creative Analysis node is not a check: it is only for the references the user sends.

1. **Lyra's evals** (`evaluate_result`, then `get_evaluations` until done): they judge the result against the brand's evaluation rules and return warnings with the place and the fix. Nothing else is checked before they are back. How: `references/evals.md`.
2. **Claude's own look, after the evals:** confirm on the frame what they flagged, then only what they don't cover: hands and faces at full size, screen text against the user's screenshot, the measured sound (evals have missed silence at the end and clipped sound).

Evals spend credits, so they are in the build's approved price.

**When it runs.** Automatically after every final result (a video skill or `lyra-video-editor` rendered the final video, or an image skill finished its images), without asking, its evals already in the approved price; its report goes into the final report. After a fix: only the fixed part and the cuts around it. On request ("check the video", "anything broken?", "can we launch it?"). Not after intermediate stages.

**Fixed:** look before judging · frames chosen from the edit, not at random · say what was checked and what wasn't · every problem with a time, a picture and a fix · sound measured, never claimed "heard" · fixes only through `lyra-fix` and only after a yes.

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- Every check, first: `references/evals.md`
- Every check, all four: `references/scope-and-frames.md`, `references/what-to-look-for.md`, `references/sound.md`, `references/report-and-checklist.md`
- Before the report: `references/checks.md`

## How to work

0. **Run the evals and read every finding**: `references/evals.md`. Warnings go into the report with their fixes.
1. **What can and can't be checked, find the result, read the workflow, pick the frames, take them at full resolution:** `references/scope-and-frames.md`.
2. **Measure the sound** (silence at the start, a hard stop or silent tail, clipping, holes, music under the voice): `references/sound.md`.
3. **What to look for** (faces, hands, screen and logo, captions, text, safe zones, cuts, the CTA and the end card, severity): `references/what-to-look-for.md`.
4. **Report and the fix offer**, or **the check list** for the user when there is no browser: `references/report-and-checklist.md`.
5. **Mistakes and quality gates:** `references/checks.md`.

## Gotchas

- **No "done" without evals:** a final whose evals didn't run is not checked; say so if the tools failed.
- **Hide the player controls before every frame:** they cover the captions and the end card.
- **Full resolution:** the player shows a 1080×1920 video at about 420×750; draw the frame or a part of it at its real size for fingers and screen letters.
- **Screen text word by word** against the user's screenshot or screen recording, never "looks right".
- **The start and the end:** the hook text (8 to 14 words) on frame 1 and the hook started by 0.3 s; the CTA before the end card; the end card complete, 1.5 to 3 s, with sound to the last frame.
- **No browser, or the file won't download:** the evals still run; the check list for the user covers the rest.
- **Unsure → "please look at 0:07"**, neither a problem nor fine. Pronunciation, voice quality and lip sync are questions to the user.

## Reference files

| File | Read when |
|---|---|
| `references/evals.md` | Step 0: running Lyra's evals on the result, reading the findings, fixing or dismissing warnings |
| `references/scope-and-frames.md` | Steps 1 to 3: scope, the result and the workflow, the frame list, taking and looking at frames |
| `references/sound.md` | Step 4: the measuring script and how to read it |
| `references/what-to-look-for.md` | Step 5: the checks per area, safe zones, severity |
| `references/report-and-checklist.md` | Steps 6 and 7: the report, the fix offer, the check list without a browser |
| `references/checks.md` | common mistakes and quality gates |
