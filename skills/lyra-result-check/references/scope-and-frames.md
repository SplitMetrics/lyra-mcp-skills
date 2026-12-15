# What can be checked, finding the result, picking and taking the frames

## What Claude can and can't check

| Can check | How | Can't check (asks the user) |
|---|---|---|
| Faces: identity, eyes, teeth, skin, the same person across cuts | frames | Pronunciation of the app name, voice tone, whether the voice is clear |
| Hands and fingers, objects held | frames at full resolution | Lip sync (needs sound and motion together) |
| Phone screen text, UI, the logo and icon | frames, against the user's screenshot and logo | Motion between frames: morphing, flicker, jitter (frames are still; only big ones are caught) |
| Captions: over a face, size, safe zone, words | frames, against the script | Pacing and how the ad feels |
| Text on images and on screen | frames, letter by letter | |
| Cuts: black frames, a jump of person, outfit or props, the end card | frames on both sides of each cut | |
| Sound: levels, clipping, silence at the start, a hard stop at the end, music under the voice in dB | measured in the browser (Step 4) | |

---

## Step 1. Find the result and read the workflow

1. `get_workflow` now, not from memory.
2. **The final video.** The final file is a link `https://app.lyra.splitmetrics.com/media/static/…mp4`. Where to get it:
   - **rendered in this chat:** the `url` from `get_run_results` of the Video Editor run;
   - **rendered earlier:** the tools return a result only for a run made in this chat. Open the workflow in the browser, press play on the node's preview and read the file link from the page (`document.querySelector('video').currentSrc`), or take the latest render from the Video Editor's **Results** drawer, or ask the user for the video link (one line: "Send me the link to the final video, from the Video Editor's Results"). Then move the tab off the workflow before any edit;
   - **no Video Editor yet** (the workflow ends on a clip): check the clip itself the same way, say that there is no edit yet (no captions, music or end card), and offer the edit by `lyra-video-editor`;
   - **the parts of the edit:** every clip, voiceover, music and image in the Video Editor's `video_rendering_composition` has a direct file link in `assetUrl`, with `startMs`, `trim`, `volume` and its track's `volume` and `muted`. Use them for the sound check (Step 4) and, when the render can't be had, to check the clips themselves (say then that captions, text layers and the end card were not checked).
   - Several Video Editors (cutdowns, languages) → check each one asked for, report each.
3. **The images.** The `url` from `get_run_results` when they were made in this chat; otherwise open the workflow in the browser and open each image node's result, or ask for the links. Statics, carousel cards, sizes, languages: every version.
4. **What it should look like,** to check against:
   - the script: the scenes, the lines (who says what and when), on-screen text marked for post, the CTA;
   - the composition: each clip's `startMs` and `durationMs`, layers (UI inserts, end card, text), the caption track (size, `position`), `canvas.durationMs`;
   - the user's app screenshots and logo (the pink section), for the screen and logo check;
   - the planned text on images (headline, offer, CTA, card text) and the Brand Kit's app name.
5. No result yet, or the render failed → nothing to check: say so and offer to finish or fix the node first.

## Step 2. Pick the frames (video)

Frames come from the edit, not at random. Build the list from the composition and the script:

| Moment | Frame | Why |
|---|---|---|
| **Start** | 0.0 s (frame 0) and 0.3 s | the hook text (a second hook of 8 to 14 words) and first caption word visible on frame 1, the hook's action or speech started by 0.3 s, no black frame |
| **Every spoken line** | the middle of the line (from the script timing, the VO, or the caption track's words) | face and mouth while speaking, captions over the face, the words |
| **Every cut** | ~0.1 s before and ~0.1 s after the cut (clip boundaries from `startMs`; shot cuts inside a multi-shot clip from the script) | person, outfit, props and place match, no black frame, no half frame |
| **Phone and UI moments** | the middle of each shot where the screen is visible, and of each UI insert | screen text, UI, logo |
| **Hands in action** | the middle of every shot where a hand holds or taps something | fingers, grip |
| **CTA** | the moment it is said or shown | the CTA comes before the end card |
| **End card** | its first frame and the last frame of the video | complete by the template (logo or icon, line, "Download", arrow, badge), 1.5 to 3 s, not cut short |

- Merge frames closer than ~0.3 s.
- Usual count: 10–20 frames for 15 s, 15–30 for 30 s, up to ~40 for 60–120 s and about 15 to 20 more for every extra minute (short drama: lines and cuts first, hands and screen moments where they are).
- After a `lyra-fix`: only the fixed part, the cut before it and the cut after it.
- Write the list down as a table (time · scene · what to look at) before opening anything: it is also the user's check list if the browser fails.

## Step 3. Take and look at the frames

Needs a browser **signed in to Lyra** (Claude in Chrome or the built-in browser). The result files are protected: they open only with the Lyra sign-in cookie, so they can't be downloaded into a shell, and a browser that isn't signed in gets an XML page with `MissingKey` / "Missing Key-Pair-Id" instead of the video. Then ask the user to sign in to Lyra in that browser (never type their password yourself) and open the file again.

1. **Open the file itself** (the `.mp4` or image link) in a new tab, not the workflow page: an open canvas can write its old state over later tool edits, and on the file's own page the frames can be drawn and measured.
2. **Hide the player controls and seek** to each time on the list:
   ```js
   const v = document.querySelector('video'); v.pause(); v.controls = false;
   v.currentTime = 7.4;
   await new Promise(r => v.addEventListener('seeked', r, { once: true }));
   await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));   // let the frame paint
   ```
   The controls bar covers the bottom of the frame, exactly where captions and the end card's "Download" and badge sit: always hide it. Without the two animation frames after `seeked`, the first drawing can come out empty: if a contact sheet is blank, draw it again.
3. **Look at full resolution.** The video in the window is small (a 1080×1920 video shows at ~420×750 px), too small for fingers and screen letters. Draw the frame, or a part of it, into a canvas over the page at its real pixels and take the screenshot of that:
   ```js
   let c = document.getElementById('qc') || Object.assign(document.body.appendChild(document.createElement('canvas')), { id: 'qc' });
   c.style.cssText = 'position:fixed;left:0;top:0;z-index:9;background:#000';
   const [sx, sy, sw, sh] = [300, 650, 480, 480];   // the part to look at, in video pixels
   c.width = c.height = Math.min(innerWidth, innerHeight);
   c.getContext('2d').drawImage(v, sx, sy, sw, sh, 0, 0, c.width, c.height);
   ```
   - **Overview first:** a contact sheet, 6–9 frames of the list drawn small side by side in one canvas, one screenshot. It shows continuity (the same face, outfit, props) at a glance.
   - **Then the details:** a crop of every face, hand, phone screen, caption and logo on the list.
   - Remove the canvas when done (`document.getElementById('qc')?.remove()`).
4. **Images:** open each image link; the same canvas crops for every text block, face, hand and logo. Carousels: every card. Sizes and languages: every version (a resize can drop or squash text; a translation can break letters).
5. **Keep the problem frames.** For every problem, save the crop that shows it (the screenshot or zoom tool's save-to-disk option) to show the user in the report.
6. Close the tabs you opened. If the workflow was open in a tab before, leave it as it was.

**No browser** → Step 7 (check list for the user).
