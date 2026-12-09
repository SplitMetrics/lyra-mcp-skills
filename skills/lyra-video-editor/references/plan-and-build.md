# Steps 1 to 3: read, plan and build the edit

## Step 1. Read what's there

1. `get_workflow`: the Video Editor node(s), their inputs and each input's selected result. No Video Editor yet → `create_video_composer_node`, label "Final: {length}", in the "Final" section on the right (`lyra-workflow-layout`), inputs connected in playback order. **Every new Video Editor gets its own rose section and STEP note right away**, by `lyra-workflow-layout`, also when Claude only came to edit. In the user's own workflow nothing else is moved or renamed without a yes: add the editor's section, then offer the full tidy-up in one line (sections, STEP notes, "(copy)" labels, stray nodes).
2. Read the composition. Empty or stale (variation, rerun) → rebuild it (`references/editor-facts.md` → Known behaviour). **No composition yet and the clips were made in another chat** (so `get_run_results` can't give their file links): open the Video Editor once in the browser; it imports the connected clips with their `assetUrl`, `sourceResultUuid` and real lengths. Do the Captions step in the same opening if captions are wanted, then close it and work by the tools.
3. From the script, collect: playback order, each scene's start and end second inside each clip (cut points), the VO text and length, the music length, the end card, the on-screen text lines (marked for post), the keywords, the CTA.
4. A missing result (a clip still running or failed) → finish or fix that node first (`lyra-fix`); never edit around a gap.

## Step 2. Plan the edit

A short timeline, readable in under a minute:

| Time | Video | Above | Sound |
|---|---|---|---|
| 0–3 s | Clip 1, 0–3 s (hook), punch-in at 1.5 s | Text "POV: you rehearsed it all morning and still said it in English" (pop in) | VO from 0.3 s · music 0.15 |
| 3–11 s | Clip 1, 3–11 s, punch-in at 6 s | UI insert 6–9 s · keyword "5 minutes" at 7.2 s | VO · music 0.15 |
| 11–13 s | Clip 1, 11–13 s | — | VO ends 13.8 s |
| 13–15 s | End card 2 s | — | music resolves, fade-out 1 s |

Plus one line each: captions (yes / no; no box, the highlight colour and where it comes from), transitions (cuts by default), resolution and framing (1080p, Fill), cutdowns if asked.

**Approval.** The editor is free, so a plan with only edits runs straight after it. Captions yes / no is always the user's choice, asked once (`references/captions.md`). New paid nodes (a short VO or music for a cutdown) go into one message with their credits (`lyra-workflow-steps` Steps 3 and 6).

## Step 3. Build the edit

1. **Composition by the tools** (`update_node`): order, trims, splits for punch-ins, speed, freeze, transitions, text and keyword clips, audio tracks (and SFX only if asked), volumes, mute, canvas length.
2. **Captions** (only if the user said yes): the one UI step. Open the Video Editor in Claude's browser, press Captions, wait for the words (up to ~90 s), apply the house style (outline, active word colour) or the box the user asked for, set the highlight colour from the video or Brand Kit, set size 80, leave the editor (or set `styleId`, `animation`, `highlightColor` by the tools afterwards). **Captions are timed to the source clip.** When the edit cuts or moves the clips, shift every caption clip and word by the same offset as the clip it sits on (`startMs` and each word's `startMs` / `endMs`), and drop the words that fall in cut-out parts. Then read the composition again: set `position {540, 1440}` on the caption track (there is no height field in the UI), restore any clip lengths that changed, `update_node`, `get_workflow`. Without a browser, ask the user to press Captions and say when the track is there; then set the rest by the tools.
3. Pre-render check, render, edit check, then `lyra-result-check` (Steps 4 to 6).

### Video: order, trims, pace

- **Order:** clips in the script's order; `startMs` of each = the end of the one before. No gaps or black frames unless planned.
- **Trims:** `trim.sourceStartMs / sourceEndMs` to the planned seconds; `durationMs` = the trimmed length (÷ speed). Cut on action, at a scene boundary or at the end of a spoken line, never mid-word.
- **Pace (default for ads):** the picture changes every **2 to 3 s**. A change is any of: a cut inside the clip, a punch-in, a text or keyword pop, a UI insert or B-roll, a transition. In the **7 to 10 s** window put one stronger interrupt (a punch-in plus a keyword, a new angle, the app moment): viewers decide around then whether to stay. For Google App campaigns, at least two changes in the first 5 s. A slow, calm concept (ASMR, meditation, luxury) keeps its slow pace; follow the concept, say it in the plan.
- **Punch-in zoom (cheap cut without a new generation):** split the clip into two clips with the same `assetUrl` (the first trimmed to the cut point, the second starting there) and give the second a larger `position`, centered on the face or the subject: scale 1.15 to 1.3 (scale around the face point P = (px, py) from the clip's current `position`: width × s, height × s, x = px − s × (px − x), y = py − s × (py − y); e.g. s 1.25 on a face at (540, 620) gives x −135, y ≈ −165, 1350 × 2421). Alternate normal and punched-in on a talking head. Not when the zoom would crop the hands, the phone screen or the text in the frame.
- **Layers:** the main video at the bottom; UI inserts, logo, B-roll, text above, trimmed to their moment. A **screen recording** the user gives goes in as its own video layer, as is (trim, zoom with `position`, speed): the most exact UI there is. A UI insert covers the broken screen moment exactly (`../lyra-video-ad-generation/references/app-ui.md`). Split screen: two video clips side by side with their `position` (e.g. 540 × 1920 each, Fill).
- **Speed:** 1.1× to 1.5× to tighten a slow clip or land a beat, instead of a new generation. Not on clips with speech (the voice changes with it).
- **Freeze:** only to hold the last frame under the end card or the CTA. Never to stretch a clip with a person in it: a frozen person reads as a broken video. A clip that is short → speed it down a little (to 0.85×), reorder, or let the next clip start earlier.
- **Frozen tails:** a generated clip often stops moving after its line; trim the clip where the motion stops.
- **Transitions:** hard cuts by default. A transition only between different places or times, one kind per ad, 0.25 to 0.5 s; whip pan or zoom for energy, cross dissolve for calm. Every transition shortens the total: fix `canvas.durationMs`.
- **Effects:** for a reason: an entrance on text, a slow push-in (Motion / Camera) on a still image or the end card, an attention pulse on the CTA. No effects on faces in UGC.
- **Canvas:** 1080×1920, 1080p (720p for drafts, 4K only when asked); Fill by default, Fit when a clip of another ratio must stay whole.

### Audio: voiceover, music, clip sound, SFX

- **Voice first.** VO at full volume, starting within 0.3 s (the hook starts on frame 1), ending ~1 s before the end card (`../lyra-video-ad-generation/references/audio.md`). Too long → shorter text or a faster voice; never stretch the video.
- **Music:** under speech 0.1 to 0.2 (default 0.15); without speech it can lead (about 0.6 to 0.8). Trimmed to the video, ending on a musical resolve, ~1 s fade-out that ends on the last frame, never before it (in the editor on the music clip; no fade field seen in the composition yet). One music track per ad.
- **Clip sound:** a clip with speech keeps its sound and must have no music inside (one that has it is rerun, `../lyra-video-ad-generation/references/audio.md`); a clip without speech is muted (or ~0.2 ambience) under our music.
- **Sound effects (SFX).** Not added by default and not asked about every time. Where they come from, in this order:
  1. **In the video itself (default).** Sounds of the action (a bubble pop, a phone buzz, a door, a splash, a whoosh of a fast camera move) are written into the clip's video prompt in the sound line, and Seedance generates them with the clip (sound on). The video skills do this when they write the prompts (`../lyra-video-ad-generation/references/audio.md`); the editor adds nothing.
  2. **The user asks for a specific sound at the editing stage** (or a sound the clip didn't get): generate it in Lyra with an audio music node on **ElevenLabs** (`create_audio_music_generation_node`, `elevenlabs/music`). The prompt describes only the sound, e.g. "a single short soft whoosh, airy, no music, no melody, no rhythm", `force_instrumental` on, `music_length_ms` 5000 (the minimum, ≈ 7 credits). Trim it to the sound in the editor and place it on its own audio track named "SFX" at the planned moment, volume 0.3 to 0.6, never on top of a key spoken word. Its credits go in the same message as the plan.
  3. **The ElevenLabs sound doesn't work for the user:** say so and ask the user to send the sound file; upload it (`create_upload` / `open_upload_widget`, `attach_upload`) and place it the same way. Never invent a link.
- Several languages: one Video Editor per language, each with its own VO and captions.

### End card

The template lives in `../lyra-ad-standard/references/end-card.md`; this is how it is laid in the editor.
- **Length and sound:** the last **1.5 to 3 s** (2 s in a 15 s ad, 3 s in 30 s and longer), ending exactly on `canvas.durationMs`; music or VO to the last frame, no black frame, no silence at the end.
- **The ending type** was picked in the quiz: the **end card** (default), a **native** ending (the video ends on the person; the CTA in the speech is then required, and the app icon or name shows at least as a small panel in the last 2 s), or **both** for an A/B (one video, two endings in the edit, free).
- **The end card itself:** the client's own end card file first (Brand Kit "End card / packshot"), as an image layer. Otherwise by the template: the video's last frame blurred or darkened with a brand-colour panel over it (a frozen last frame + a panel image layer), the logo or app icon in the upper half, a line that closes the hook's pain, "Download" on its own line, an arrow down to the platform's button, the official store badge. From the video skill when it made one (an end card clip or image; `lyra-ui-motion-video` builds it).
- **Logo and badges as image layers**, official files only: the Brand Kit logo uploaded into the workflow (`create_upload` from `brand_logo_url` → `attach_upload`) and connected as its own layer; the editor's brand-kit logo track did not show in renders (Nov 2026), so don't rely on it and check the logo in the render. Badges still (Apple: one App Store badge, never animated), in the ad's language.
- **The CTA is not the end card.** It is said in the VO (or the speech) or shown as a text clip **before** the end card; "Download" on the card is part of the card. Text missing from the image (a price, a disclaimer) is a text clip, never generated.
- **Safe zones:** nothing important in the bottom ~20% and the right ~15% of a 9:16 frame.

### On-screen text and keywords

- **Lines marked for post** in the script (the hook text, key message, CTA). Never generated inside a clip. **The hook text is on frame 1**: a second hook of 8 to 14 words, not a caption of the spoken line (`lyra-ad-standard`).
- **Keywords:** 1 to 3 words of the VO or dialogue that carry the message (a number, the pain, the benefit, the app name) pop up as their own text clip **right after the word is spoken**: `startMs` = the word's start + ~0.1 s (from the caption words' timing or the VO script pace), on screen 0.8 to 1.5 s, an entrance effect (pop in, scale in). 2 to 4 per 15 s ad. With captions on, pick a keyword the captions don't show at that moment, or let the caption highlight carry it: the same words twice on screen at once read as noise.
- **Placement:** inside the safe zone (about 14% to 65% of the height on Reels), never over a face, never on the caption band (captions sit at 75%): keywords and headlines in the upper half (y ≈ 300 to 900); when the face fills that band (a centered talking head), between the face and the captions (y ≈ 1100 to 1250, on the chest, never on the hands holding the phone).
- **Style:** one text preset per ad, brand fonts and colours from the Brand Kit, high contrast; size 75 to 110 for keywords, 75 for longer lines. The same colour rule as captions: a keyword box or text colour from the Brand Kit, the logo or the video (e.g. white text on the video's own dark blue), never the default yellow.
