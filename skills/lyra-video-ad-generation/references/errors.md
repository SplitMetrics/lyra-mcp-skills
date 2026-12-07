# Errors (Reference G)

| Problem | Fix |
|---|---|
| Seedance 2.5 errors with an image | It was a frame → reconnect as reference |
| Seedance rejects inputs | Frames and references mixed → pick one |
| Video ignores the script or image | Connect both to the video node |
| Video stays on the old image | Keyframe regenerated → reconnect it |
| Duration rejected | Use a listed value (model first, then seconds) |
| User wants 1080p | Set `resolution: 1080p` (Seedance 2.5 / 2.0); 2.0 Fast / Mini can't do 1080p |
| Music node error | Artist name → describe genre, tempo, mood |
| Vocals under the voice | Instrumental only, force_instrumental on |
| Music fades early | Generate ~5 s longer, trim |
| Voiceover too long | Shorten to (video − 1 s) or faster voice |
| Clip audio clashes | Clip without speech: mute/lower in Video Editor |
| Music inside a clip with speech | Can't be removed: rerun the clip with the no-music sound line (`audio.md`) |
| Clips in wrong order | Disconnect and reconnect in playback order |
| UI garbled | Phone image + UI insert (`app-ui.md`), or the user's screen recording as a layer |
| Face drifts | `consistency.md` → "When it breaks" |
| Text appears in video | Remove it from the prompt; text goes on in the Video Editor |
| Longer than the model allows | Two halves or split script (`models.md`) |
| Another video model asked for (Kling, Veo, Sora…) | Our skills build on Seedance only (Kling 3.0 Motion Control only to repeat a movement exactly); say so once and build on Seedance 2.5 or 2.0. Another model only if the user insists on it, written in the plan as their choice |
| Two failed tries | Rewrite the scene in the script; if the image confuses the model, use it as a reference instead of a frame (where allowed); never rerun unchanged |
