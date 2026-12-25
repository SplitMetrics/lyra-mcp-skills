# The edit (Step 6)

Everything here follows `lyra-video-editor`; this file adds the song-ad rules.

## Tracks

1. **Music:** the song, one clip, trimmed to the part chosen in `song.md` (starts on a line, ends on a phrase end, the end card under the last held note or the final hit). Volume about 0.9 (Lyria's masters clip at full); no other music.
2. **Video:** one clip per line, in order, each starting at its line's real start time and ending where the next line starts. A cut lands on the first word of a line, never mid-word. Every clip's own sound muted (volume 0).
3. **Captions:** from the lyrics (below).
4. **End card:** the last 2–3 s, per `lyra-ad-standard`; the song's last phrase plays over it.

## Captions

Timing from the caption track Lyra generates on the song; the words replaced with the approved lyrics, letter by letter. Never leave a misheard word.

| | Fast song | Slow song |
|---|---|---|
| Words on screen | 2–4 | the whole phrase, 3–8 |
| Font | heavy sans, caps, white with a dark outline | calm sans or serif, sentence case, white with a soft shadow |
| Highlight | karaoke: the sung word in a brand color (`activeWordColor`) | none, or a soft fade per phrase |
| Position | middle third, across the seam of a split screen | upper or middle third |

Always inside the safe zone, never over a face, max 2 lines (`lyra-video-editor`, captions).

## Before the render

- The song plays from the first frame (or the chosen start) to the end card with no gap.
- Every line has its scene; no scene runs over two lines unless planned.
- Nothing is spoken anywhere; no clip sound left on.
- Then render (0 credits) and `lyra-result-check`.

## Lessons from the first full build

- **The song ends before the end card.** Lyria fades out a second or two after the last sung word, so an end card longer than that tail is silent. Measure where the sound stops and end the video about 0.5 s after it, or keep the end card short.
- **Transcribed captions mishear sung words** ("quitting" for "quit in", "been" for "bends", an app name split into two words). Keep the word timings from `generate_captions`, but take every word from the approved lyrics, then merge broken pieces back into whole lines.
- **Captions on light scenes need a box.** Thin white captions vanish over light rooms and paper. Give the caption track a brand-colored box (`backgroundColor`) or a heavy style from the start.
- **Keep `absorbedSourceNodeIds` when you rewrite the timeline.** An asset node connected to the Video Editor that is missing from that list is added again as a full-screen layer, and your own sized layer is dropped.
- **Lower the song to about 0.9.** Lyria masters hit 0 dB and clip a little after the editor's mix.
