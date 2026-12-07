# Steps 4 to 7: pre-render check, render, edit check, report

## Step 4. Pre-render check

Right before every Video Editor run (`lyra-workflow-steps` Step 5 plus these):
- every input has a result; each clip's `assetUrl` / `sourceResultUuid` is the result agreed (not an old one);
- the composition is not empty: a video track with clips;
- clip lengths and trims as planned, none cut to 5 s; `startMs` in a row; no gaps or overlaps except transitions;
- `canvas.durationMs` = the end of the last clip; no black tail;
- the timeline length is the planned length: a 10 s cut is 10 s, never the music's length; music and VO trimmed to it; no clip appears twice unless planned;
- VO ends ~1 s before the end; music trimmed, at its volume, fade on the last frame; clips without speech muted, clips with speech not; any SFX not on key words;
- picture changes every 2 to 3 s (unless the concept is slow), an interrupt at 7 to 10 s;
- captions as answered: no box (unless asked), highlight colour from the Brand Kit or the video (not the default yellow), size 80, `position` y 1440, words checked;
- the hook text on frame 1 (8 to 14 words); the CTA before the end card; the end card 1.5 to 3 s with sound to the last frame, the official logo and badge as layers;
- text, keywords and end card inside the safe zone, off faces and off the caption band;
- 1080×1920, 1080p, Fill / Fit as planned.

## Step 5. Render

`run_node` on the Video Editor; `get_run_results` until it is done (never run it twice while it runs). "Remotion render failed" → almost always an empty or stale composition: Pre-render check, fix, render again (free).

## Step 6. Edit check, then the full check

**Edit check (this skill, before the report).** A quick look only at what the edit itself can break, in Claude's browser signed in to Lyra: open the result `url` in its own tab, hide the controls, seek with JavaScript and look at:
- 0.1 s: the hook frame and its text;
- 0.2 s before the end: no black tail, the end card whole;
- one frame inside each caption phrase: no box (unless asked), the highlight colour readable and fitting the video, at 75%, the words right;
- each punch-in and keyword: faces still in frame, keywords off faces and off the caption band.
An edit problem found here (black tail, wrong caption place, a keyword over a face) is fixed in the composition straight away (free) and rendered again. Close the tab. No browser → skip to the full check.

**Full check → `lyra-result-check`.** Faces, hands, phone screen and logo, cuts, all text, and the measured sound (levels, music under the voice, hard stop) are checked by `lyra-result-check`, which runs automatically after every final render and goes into the final report. Don't repeat its checks here.

## Step 7. Report

Base link rules: one video → the video link + the workflow link; several (cutdowns, languages) → the workflow link and the label of each Video Editor.

> Parla · "café" · final 15 s: done. Video: {url} · Workflow: https://app.lyra.splitmetrics.com/workflows/{uuid}. Edit: 6 picture changes, punch-ins at 1.5 and 6 s, keywords "in English" and "5 minutes", captions (no box, the spoken word in the brand's teal) at 75%, end card 2 s. Editor renders are free. (The full check from `lyra-result-check` follows in the same report.)
