# Voice and speech

## Voice: how the person sounds

Default: **native speech in Seedance 2.5.** The spoken lines go in the video prompt in quotes, the model makes the voice and the lip-sync together. No separate voiceover node.

- **Voice anchor.** Describe the voice once in the character card and repeat it word for word in every clip: gender, age, accent, pace, energy, texture ("woman, early 30s, soft American accent, slightly breathy, relaxed pace"). It must fit the face, the age and the moment.
- **Language and accent explicit** for every market ("speaks in natural European Portuguese, Lisbon accent"). One language per clip. For another market: new clip with the line written in that language (and a persona from that market if the user wants), not dubbing.
- **Delivery through words and action, not adjectives:** a pause written as a comma or an ellipsis, a breath before the key line, a half laugh, looking away then back. Never stage directions in the quoted line.
- **Lines Lyra's own producers put in UGC video prompts** (keep them, they fix common failures): "She starts speaking from the very first second of the video." · "She speaks calmly with natural pauses between sentences. No rushed speech." · "No voiceover narration, no off-screen voice, no dubbed audio. Only her live in-camera speech is heard." (drop the middle part when the format has an off-camera voice, like an interviewer or the person filming) · roughly **three short sentences per 10 s**.
- **Off-camera voice.** Interview, hidden cam and "friend filming" formats have a second voice behind the phone. Give it its own short voice description and tie its line to it ("the person filming asks from behind the camera: '…'"); the on-screen person answers.
- **Same voice across clips.** Native voices can drift between clips. Prevent: one longer clip instead of several where possible (Seedance 2.5 goes to 30 s), same voice anchor, same model. If it drifts anyway, offer: regenerate the weaker clip, merge into one clip, or switch to an ElevenLabs voiceover as audio reference (`../lyra-video-ad-generation/references/audio.md`; the video is fitted to the track).
- **Fallback when exact wording or a fixed brand voice matters** (or the user brings a recording): ElevenLabs VO, then the voiceover as audio reference in Seedance 2.5. Say once what changes: steady voice and exact words, a little less natural acting.

## Speech: what the person says

Write the speech from the pain map and the customer's words. It goes into a user text node "UGC script" (`../lyra-video-ad-generation/references/video-ads.md`), with the lines per clip.

**Default spine (problem first), 15 s:**

| Beat | Time | What the person does | Example (fictional running app Stride) |
|---|---|---|---|
| **Hook: the pain** | 0 to 2.5 s | names the pain in the audience's words, already mid-thought; built with `lyra-video-hooks` (see `hooks-in-ugc.md`) | "Third Monday I've 'started running'." |
| **The old way** | 2.5 to 5 s | what they tried, why it failed, a feeling the viewer knows | "New shoes, a six a.m. alarm, a playlist… nothing." |
| **Discovery** | 5 to 8.5 s | how they found the app, the one feature, what it does for them | "Then I found Stride. Ten minutes, it tells me when to walk." |
| **Result (the proof)** | 8.5 to 11 s | a specific, believable change, shown on the person | "I finished it. Me." |
| **CTA** | 11 to 13 s | in her speech, like a tip to a friend; action + benefit, the offer only from the Brand Kit | "It's free. Try it tomorrow morning." |
| **End card** | 13 to 15 s | the standard end card, 1.5–3 s with sound; or native: she holds the look, the app icon as a small panel | — |

(32 words: about 13 s at a calm pace, the speech ending about 1 s before the clip ends; the end card adds 2 s. The six blocks and their timing: `lyra-ad-standard`.)

**30 s app ad spine** (when the user wants 30 s, or the feature needs showing): hook (0 to 3 s) → pain and context (3 to 8 s) → discovery, the app named (8 to 12 s) → **demonstration**: one feature, one phone moment or real screen (12 to 18 s) → **benefit**, the specific reason it helps (18 to 23 s) → **payoff**, the result in life on the person (23 to 26 s) → CTA (26 to 28 s) → end card (28 to 30 s). A soft CTA can also sit at the demonstration ("I just tapped it and it told me…"). About 65 words; usually one Seedance 2.5 clip of up to 30 s plus a UI insert.

Other spines (storytime, tutorial, honest review and objection first, first try, old way vs app, interview, skit, day in my life, VO over moments) live in the format profiles (`references/formats/*.md`). **App first** (the person names or shows the app by second 2 to 3, then the pain it solved) is a choice for any format: a good A/B against problem first, often more clicks for utility apps; say why in the plan.

**Speech rules:**

- **First person, spoken, simple.** Contractions, short sentences, everyday words, about a 5th grade reading level. Read it aloud: if it sounds like an ad, rewrite.
- **Start on the pain or the key word.** No "So", "Okay", "Hey guys". **When the app is named is a choice of the concept, not a rule:** problem first by default; app first (the app in the first seconds) when the hook is the app itself, the audience already knows the category, the user asks for it, or it is the A/B test. Say in the plan which one and why.
- **One idea per sentence, one short sentence per 3 to 5 s of clip.** Long, multi-clause lines break lip-sync.
- **Word budget:** about 2.5 words per second for a calm talker, 3.0 for energetic, 2.0 for slow and emotional, and the speech ends about 1 s before the clip ends. 15 s ≈ 30 to 35 words. Count them.
- **Numbers and abbreviations as spoken** ("two a.m.", "fifty euros"); spell the app name as it's pronounced if it's unusual, and check it in the result.
- **Natural imperfections, sparingly:** one pause, one self-correction or half laugh per video. Not a stack of "um".
- **Claims only from the Brand Kit or the user.** No invented numbers, durations of use, ratings or results. "Three nights in a row" only if it's a plausible creative scene, never as proof; no health, money or body results the app can't stand behind; no body before/after for health apps.
- **The CTA is a call inside the video, in the speech** (`../lyra-ad-standard/references/cta.md`): action + a benefit that closes the hook's pain, the real offer ("it's free for seven days"), said like a tip; the same words on the CTA text panel.
- **Captions repeat the speech; the on-screen hook text doesn't:** it is a second hook with its own loop (`lyra-ad-standard`).
- **Talking creator rules** (one dominant pain, "and… and she's like…", natural transitions, how the mechanism is revealed): `../lyra-video-hooks/references/stem-hooks.md`.

**Checks for every script:** tied to one pain from the pain map · sounds like this persona, not a copywriter · specific to this app and moment (if it could sell a hundred apps, rewrite) · true · counted and fits the clip minus 1 s · the hook works muted with its on-screen text.
