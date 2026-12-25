# The song (Steps 3–4)

## Model

**Lyria 3 Pro** (`google/lyria-3-pro`, music node, `create_audio_music_generation_node`). It sings the lyrics you give it and follows section tags ([Verse], [Chorus], [Bridge], [Outro]) and time ranges. 12 credits a song (Dec 2026). Count 2, so the user picks a take.
Other music models only on the user's yes, and not tested for sung lyrics yet: `elevenlabs/music` (vocals only with `force_instrumental` off), `google/lyria-3` (no structure tags in its settings).

## The prompt

In this order, in English (the lyrics in the song's language):

1. **What it is:** "A short, catchy [genre] song for a mobile app ad."
2. **Music:** genre, BPM, instruments, the mood.
3. **Vocals:** one lead voice (female or male, age feel), the delivery (cheeky, tender), and always: "every word sung clearly and intelligibly, no spoken narration, no spoken words, no backing choir over the words".
4. **The app's name:** "The name '[App]' is sung loud and clear in the hook" (fast) or "sung clearly once in the chorus" (slow).
5. **Mix and ending:** "mixed loud and clean for phone speakers", "ends on a clean final hit" (fast) or "a soft held final note" (slow), "no fade-out".
6. **The lyrics with tags and times:** `[0:00 - 0:08] [Verse - rapped, fast and cheeky]` then the lines, then the next section. Use the approved lyrics exactly.

Example (fast):

```
A short, catchy, upbeat pop-rap song for a mobile app ad. Playful pop-rap with a bouncy reggaeton-lite beat, 100 BPM, punchy kick, snappy claps, bright synth stabs. One young female lead vocalist, confident and cheeky, every word sung or rapped clearly on the beat, no spoken narration, no backing choir over the words. The name "[App]" is sung loud and clear in the hook. Mixed loud and clean for phone speakers. Ends on a clean final hit, no fade-out.

[0:00 - 0:08] [Verse - rapped, fast and cheeky]
...
[0:08 - 0:17] [Chorus - sung, big and bright]
...
```

## Length

Lyria 3 Pro does not hold the requested length: asked for 20–25 s, it has returned 60–70 s full songs. What it adds (seen in tests, Dec 2026):
- **an intro** before the first line (up to ~14 s on a fast song, with ad-libs like "woo", "uh uh uh"); a slow song may start singing at once;
- **verses it wrote itself**, not in the approved lyrics, to fill the length, then the approved chorus again and the last line at the very end.

So: ask for the length anyway (it keeps the structure tighter), tell the user the song will be longer, and cut it. Never use a part with invented lyrics: they are unapproved claims. **The clean cut:** the chorus is sung twice; cut from the end of a line in the first chorus to the same line in the last chorus (the music is the same there, the seam is not heard), so the ad keeps the verse, the chorus and the real ending.

## Checking the take (before any visual)

Listen yourself if a tool lets you hear audio; otherwise ask the user to listen. Check:
- every line sung, in order, as written; no spoken parts;
- the app's name clear;
- a part of the length you need that starts on a line and ends on a phrase end (note its start and end time);
- no long instrumental intro before the first line (or plan to start the cut after it).

A take that fails: the other take, or one rerun with the problem named in the prompt ("start singing at 0:00, no intro"). Report the credits.

## Timings

The scenes are cut to where the lines are really sung:
1. Put the chosen song (the part you use) on a Video Editor (`create_video_composer_node`, the music node connected), render it with no video if needed.
2. `generate_captions` on it, `get_captions` until completed: the word timings come back.
3. Map each approved lyric line to its start and end time (the words may be misheard; match by position and by the words that are right).
4. Mark the lines that are not in the approved lyrics: they are cut out (see Length).
5. Write the scene list with real times, on the timeline of the cut song (source time minus the cut's start, plus the length of the parts before it): this is the cut list for the visuals and the edit.

A Video Editor with only the song on it is enough for `generate_captions`: no video needed (canvas 1080×1920, one audio track, the song clip, duration = the song's).
