# Character, keyframes and clips (Step 5)

Everything here follows `lyra-video-ad-generation` (keyframes, models, prices, de-slop); this file adds what a song ad needs.

## The character

- **One character carries the whole song** (two for a couple story). A character sheet first on Nano Banana Pro, in the chosen style, with 3–4 signature details that never change (hair, one clothing item, one accessory, a color). Two different options for the user to pick, as in `lyra-workflow-steps`.
- Every keyframe has the sheet connected as a reference, so she stays the same through 10–20 scenes.

## Keyframes

- **One keyframe per line** (fast song) or per sentence (slow song), from the cut list with real times.
- **The scene shows the line literally:** "the time I saved" → golden clocks and coins around her; "I quit in week two" → a pile of abandoned course books. A line nobody can picture is rewritten, not illustrated vaguely.
- **Fast song:** bright, saturated, playful; split screens for the app: the character on top, the real app screen below (the screen from the Brand Kit's screenshots, never drawn by the model).
- **Slow song:** cool, dim light in the pain lines, warm daylight after the turn; the app as a phone in the hand, its screen from the real screenshots if shown at all.
- **No text in keyframes:** captions come in the edit; text in a keyframe melts in the clip.
- **Never ask the image model to leave room for captions** ("keep the middle band free", "empty space for text"): Nano Banana Pro answers with a split frame, two panels with a blank strip between them. Write "one single continuous image, not a split screen, not panels" instead, and place the captions in the edit where the frame allows.

## Clips

- Seedance by default (`lyra-video-ad-generation`, Model choice); each clip as long as its line, rounded up to the model's minimum and trimmed in the edit.
- **Sound line in every clip prompt:** "Sound: natural sounds of the scene only; no speech, no singing, no humming, no music, no soundtrack". The song is laid in the edit; any voice or music in a clip would fight it.
- **The character acts the line, she does not mouth it:** no talking, no singing mouth, unless the user chose a singing close-up (not tested yet: say so, price it and get a yes before trying).
- Fast song: one action per clip, quick and readable, camera moves short. Slow song: slow push-ins, small gestures, holds.
