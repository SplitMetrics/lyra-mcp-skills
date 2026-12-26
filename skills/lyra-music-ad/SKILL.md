---
name: lyra-music-ad
description: Song ads for mobile apps in Lyra - the whole ad is a song about the user's pain and the app, every word sung (nothing spoken), with the lyrics as on-screen captions. Two looks - real (a UGC-style person who looks real, filmed on a phone in a real place) or animated (3D, 2D, watercolor, clay, felt). Two tempos - fast (pop-rap or reggaeton, rhymes, a hook with the app's name, a cut on every line, karaoke captions, real app screens) or slow (a ballad, a story sung line by line, calm captions, a soft end card). Writes the lyrics first, generates the song on Lyria 3 Pro, cuts the scenes to the sung lines. Use for "a music ad", "a song ad", "a singing ad", "make a song about my app", "an AI song ad", "a jingle video", "a ballad ad", "a UGC song ad", "a song like this reference". Core video rules come from lyra-video-ad-generation.
---

# lyra-music-ad

A song ad is a short song about the viewer's pain and the app, sung from start to end, over a story where every scene shows the line being sung. The story is either **real** (a person who looks real, UGC style) or **animated**; neither is the default, the user picks. Nothing is spoken: no narrator, no voiceover, no dialogue. The lyrics are also the captions, word for word, so the ad works muted. Open each reference only at the step that names it.

**Other skills, when you need them.** The 8 steps, approval with the price, variations, the five checkpoints: `lyra-workflow-steps`. The base video rules (keyframes, clips, models, prices, de-slop): `lyra-video-ad-generation`. Real look (casting, realism, place, camera): `lyra-ugc-video`. Hook, CTA and end card standard: `lyra-ad-standard`. Assembly, captions, the end card in the edit: `lyra-video-editor`. Canvas: `lyra-workflow-layout`. Brand facts and forbidden claims: `lyra-brand-kit`. After every render: `lyra-result-check`. Copying a song ad the user brings: analyse it as in `lyra-copy-competitor-ad`, then build it here.

**Fixed:** every word is sung, nothing spoken · the captions are the lyrics, word for word · lyrics are claims: only the Brand Kit's features, claims and offers, its forbidden claims respected · one consistent character · the song is one audio track laid in the Video Editor, the clips carry no music or voice of their own · the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Start here

**Load first, before the question card:** the skills `lyra-workflow-steps` and `lyra-video-ad-generation`, with the skill tool, not from memory.

## The two tempos (always a card, with the recommendation first)

| | Fast song | Slow song |
|---|---|---|
| Music | pop-rap, reggaeton, hyperpop; 95–110 BPM, a clear beat | ballad, acoustic pop; 65–80 BPM, piano, guitar, strings, little or no drums |
| Lyrics | short rhyming lines, a hook line with the app's name that repeats ("you need [App]") | a story sung line by line, rhyme optional, the pain told gently, then the turn |
| Scenes | a cut on every line, about 2–3 s, each scene shows the line literally | a cut on every sentence, about 4–5 s, slow push-ins |
| Captions | caps, bold, karaoke: the sung word in a brand color, 2–4 words on screen | sentence case, calm font, the whole phrase, 3–8 words |
| Product | real app screens, often a split screen (character above, UI below), the name sung | the app shown in the hand or barely, the CTA soft ("take the 3-minute quiz") |
| Fits | tools, productivity, money, games, anything with features to list | wellness, relationships, parenting, sleep, anything with an emotional pain |

Recommend by the Brand Kit's tone of voice and the pain; the user picks. Details per tempo: `references/tempos.md`.

## The two looks (always a card, with the recommendation first)

Either look works with either tempo.

| | Real (UGC style) | Animated |
|---|---|---|
| What we see | a person who looks real, in a real home, car, office or street, filmed as if on a phone | a character in one drawn or modeled world: 3D Pixar-like, 2D cartoon, watercolor, clay, felt |
| How a line is shown | an everyday action or a real object: a sigh over an open laptop, unread books on the shelf | literally, impossible things included: golden clocks flying around her |
| Fits | a personal pain, a confession, a brand whose ads show people, a native look in the feed | a playful brand, a mascot, abstract lines (time, money), kids and family apps |
| Watch out | plastic skin, showroom rooms, a glossy "AI girl" | the style drifting between scenes |

Recommend by the brand's own ads and the lyrics, and say why in one line. Details: `references/visuals.md`.

## How to work

1. **Intake** (Step 1 of `lyra-workflow-steps`): Brand Kit read, then the three rounds of `../lyra-workflow-steps/references/quiz.md` (the lyrics are the script; the hook is the first sung line). Added in round 1: tempo · length (suggest what the story and the song need, then ask; over 60 s is fine) · look (real or animated; if animated, the style: 3D Pixar-like, 2D cartoon, watercolor, clay, felt) · language · the voice (female or male, age feel). If the user brings a reference song ad: Creative Analysis node first, but **ask the user whether it is sung or spoken**: the node reads a transcript and frames and can't hear the music, so it takes unrhymed sung lines for a voiceover.
2. **Lyrics first, for approval**: `references/lyrics.md`. The lyrics, line by line, with the planned time of each line and the scene for each line, in one table. Nothing is generated before the user approves the lyrics.
3. **The song**: `references/song.md`. Lyria 3 Pro, the prompt built from the approved lyrics; count 2 so the user can pick; the take is checked (every word sung as written, the app's name clear) before any visual is made.
4. **Line timings from the song**: `references/song.md`, "Timings". The scenes are cut to where each line is really sung, not to the planned times.
5. **Character and keyframes, then clips**: `references/visuals.md`. One character sheet in the chosen look, one keyframe per line or pair of lines, clips with no voice and no music.
6. **The edit**: `references/edit.md`. The song as the only music track, clips cut on the lines, captions from the lyrics, the end card on the song's last phrase.
7. **Check and report**: `lyra-result-check`, then the report per `lyra-workflow-steps`.

## Gotchas

- **Evals after every stage:** images before clips, clips before the edit, then the final render; one line in the chat each time (`lyra-workflow-steps`, checkpoint 4).
- **The canvas is laid out before the song runs, and again after every stage that adds nodes** (`lyra-workflow-layout`, "Song ad" sections): lyrics, song, app, cast, keyframes, clips, Video Editor, each with its color and STEP note. The song runs first and alone, which is when the layout gets forgotten.
- **Lyria 3 Pro does not keep the length you ask for:** asked for 20–25 s, it has made full songs of 60–70 s, with an intro and extra verses it wrote itself. Cut out the intro and every invented line; join the first chorus to the last one on the same line (`references/song.md`, Length).
- **The song comes before the pictures.** Scenes are timed to the real sung lines; clips made before the song end up cut against the music.
- **Clips are silent of voice and music:** the video models add their own music and murmurs when the prompt leaves room. Every clip prompt says "no speech, no singing, no music, natural sounds only", and the clip sound is muted in the edit anyway.
- **Real does not mean talking:** a UGC-style person in a song ad acts the lines and never speaks to the camera, even when she looks into it. Take the casting, realism, place and camera from `lyra-ugc-video`, not its speech and voice rules.
- **No lip-sync by default:** the character acts the line (shows it), she does not mouth it. A singing close-up is a separate choice, asked and priced; not tested yet.
- **Captions are written from the lyrics, not from transcription:** Lyra's captions mishear sung words; use them only for the timing and replace every word with the approved lyric.
- **A sung claim is still a claim:** a timeline, a result or a number in the lyrics needs the Brand Kit's approval like any voiceover.

## Reference files

| File | Read when |
|---|---|
| `references/tempos.md` | Step 1: what makes a fast song ad and a slow song ad work, their structures, with examples of lines |
| `references/lyrics.md` | Step 2: writing the lyrics, the structure by seconds, rhyme and hook rules, the approval table |
| `references/song.md` | Steps 3–4: the Lyria 3 Pro prompt, picking the take, checking it, getting the line timings |
| `references/visuals.md` | Step 5: the character in the real or the animated look, keyframes per line, clip prompts with no voice or music |
| `references/edit.md` | Step 6: the Video Editor build, captions per tempo, the end card, the mix |
