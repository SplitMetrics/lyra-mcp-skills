# The report, the fix offer, the check list without a browser

## Step 6. Report and the fix offer

One message, short, in the user's language, with the problem frames attached as pictures (each picture captioned with its time and problem):

> Checked **14 frames** and the sound of "Parla · café · 15 s" (start, 6 lines, 5 cuts, the phone shot, the end card). **2 problems:**
> 1. **0:07, scene 3 (kitchen) · blocker:** six fingers on her right hand around the mug, already in the frame before the cut *(picture)*. Fix: simplify the hand and add "five fingers on each hand" to the image "Scene 3: kitchen", rerun the image, clip 3 and the Video Editor, 361 credits.
> 2. **0:11, phone shot · visible:** the button reads "Strat" instead of "Start" *(picture)*. Fix: an insert of the phone screen from your screenshot over 0:10–0:12, 40 credits.
>
> Clean: the same face in every scene, captions under the faces, the end card complete. Sound: no clipping, the voice starts at 0.3 s, the music sits 15 dB under the voice and fades out on the last frame.
> Please listen whether the app name sounds right, and watch 0:04–0:06 at full speed: I check still frames, so a quick morph between them can slip past.
>
> Fix both through lyra-fix for 401 credits?

- **What was checked:** the number of frames, what they covered, and the sound. Never "checked the video" without the count.
- **Each problem:** time (m:ss) · scene or node label · severity · what is wrong, in plain words · its picture · the fix in one line (the cheapest that works, `lyra-fix` Step 2) · its credits from the nodes' `credits` in `get_workflow`.
- **Clean areas:** one line, so the user knows what passed.
- **Questions for the user:** pronunciation and voice (for a video with speech) and motion in any spot that looked suspicious.
- **No problems:** "Checked 14 frames and the sound, nothing broken", plus the pronunciation question. Don't pad the report.
- **The one question:** fix them through `lyra-fix`? The yes hands over to `lyra-fix` with all problems in one fix round (one plan, one cost, one Video Editor render). Nothing is changed or run in this skill.
- **Links** by `lyra-workflow-steps`: the result checked and the workflow.

## Step 7. Without a browser: the check list

When no browser is available (no Claude in Chrome, no built-in browser, or it can't open the result), two things first:
- **Lyra looks for you.** `create_pattern_import_node` (Creative Analysis, any text model from `list_node_configs`) in a "Check" section, the final video or image connected, a prompt with the checks of Step 5 by meaning: the same person in every scene, how many hands, which way the phone screen faces and what it shows, whether each frame shows what its line or text claims, text over faces, music in the pauses, the end card complete. Run it (its price in the same message as the result), read its text, report what it found with times. It sees a transcript and key frames, so it catches big defects, not every finger: say so.
- **Downloads blocked in Claude's sandbox:** tell the user once that adding `app.lyra.splitmetrics.com` and `upload.uploadcare.com` to the allowed domains of their Claude settings (Capabilities) lets Claude open the files itself next time.

Then the check list:
1. Say it in one line: "I can't open the video from here, so here are the moments to look at."
2. Send the frame table from Step 2 as the user's check list: time · scene · what to look at (fingers on the mug, the button text on the phone, captions under her face…).
3. Add the short checks from Step 5 for faces, hands, screen and logo, captions, text, cuts, end card, and the sound questions (music under the voice, a hard stop at the end, the app name).
4. Ask the user to tell you the times where something is wrong (a screenshot is best). Each one they name goes to `lyra-fix` the same way.

The frame table still comes from the edit: Claude reads the composition and the script with the tools even without a browser, so the times are exact. The sound settings (volumes, muted tracks, fades) can be read from the composition too; report them as settings.
