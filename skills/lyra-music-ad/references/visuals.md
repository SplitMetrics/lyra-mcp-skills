# Character, keyframes and clips (Step 5)

Everything here follows `lyra-video-ad-generation` (keyframes, models, prices, de-slop); this file adds what a song ad needs.

## The look

The user picked it in round 1. One look for the whole ad: never a real person in one scene and a cartoon in the next, unless the user asked for the mix.

**Real (UGC style).** The person looks like someone filmed on a phone, not a model or a render; she is never presented as a real customer or a real review.
- Casting, skin, clothes and image settings: `../lyra-ugc-video/references/person.md`. Place, light and camera setups: `../lyra-ugc-video/references/place-and-camera.md`. Skip that skill's speech and voice rules: nobody talks in a song ad.
- No default AI casting: not the young, slim, glossy woman the model gives when nothing is said. The person comes from the app's audience.
- Mix the setups through the song so it does not become ten identical selfies: selfie, propped phone, filmed by a friend, close-ups of hands and objects.
- Lines are shown with real things and actions, nothing magical. "The time I saved" → she closes the laptop at five and leaves with her coat on, not golden clocks in the air.
- Check the skin and the room on the images before any clip: a plastic image makes a plastic video.

**Animated.** One style named in every prompt with the same words (3D Pixar-like, 2D cartoon, watercolor, clay, felt); lines can be shown with impossible things.

## The character

- **One character carries the whole song** (two for a couple story). A character sheet first on Nano Banana Pro, in the chosen look, with 3–4 signature details that never change (hair, one clothing item, one accessory, a color). Two different options for the user to pick, as in `lyra-workflow-steps`.
- Every keyframe has the sheet connected as a reference, so she stays the same through 10–20 scenes.

## Keyframes

- **One keyframe per line** (fast song) or per sentence (slow song), from the cut list with real times.
- **The scene shows the line literally:** "the time I saved" → golden clocks and coins around her (animated) or leaving work while it is still light (real); "I quit in week two" → a pile of abandoned course books. A line nobody can picture is rewritten, not illustrated vaguely.
- **Fast song:** bright and playful, saturated if animated, natural phone colors if real; split screens for the app: the character on top, the real app screen below (the screen from the Brand Kit's screenshots, never drawn by the model).
- **Slow song:** cool, dim light in the pain lines, warm daylight after the turn; the app as a phone in the hand, its screen from the real screenshots if shown at all.
- **No text in keyframes:** captions come in the edit; text in a keyframe melts in the clip.
- **Never ask the image model to leave room for captions** ("keep the middle band free", "empty space for text"): Nano Banana Pro answers with a split frame, two panels with a blank strip between them. Write "one single continuous image, not a split screen, not panels" instead, and place the captions in the edit where the frame allows.

## Clips

- Model by the look, per `lyra-video-ad-generation`, Model choice (real people and 3D: Seedance 2.5 recommended; 2D and flat styles: Seedance 2.0); each clip as long as its line, rounded up to the model's minimum and trimmed in the edit.
- **Sound line in every clip prompt:** "Sound: natural sounds of the scene only; no speech, no singing, no humming, no music, no soundtrack". The song is laid in the edit; any voice or music in a clip would fight it.
- **The character acts the line, she does not mouth it:** no talking, no singing mouth, unless the user chose a singing close-up (not tested yet: say so, price it and get a yes before trying).
- Fast song: one action per clip, quick and readable, camera moves short. Slow song: slow push-ins, small gestures, holds.
