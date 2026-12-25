# Audio: voiceover and music (Reference C)

**Voiceover.** Write it yourself (from the script and Brand Kit) into a "VO script" text node, then an audio voiceover node (`elevenlabs/v4`, Lyra's recommended voiceover model; `elevenlabs/v3` also listed; voice from `list_voices`).
- Exact spoken words only: no scene labels, timestamps, "Hook:", "VO:", "[pause]", "(upbeat)", brackets, asterisks, slashes, markdown, separator dashes. Allowed: comma, period, ellipsis, ?, !. Pause = comma or ellipsis.
- One continuous text joining the per-scene lines; rhythm shows the pace; the words carry the tone (never describe it).
- No invented claims. The user's direction wins (tone, length, focus, language, style).
- **Pace (English):** 2.5 words/s conversational (default), 3.0 fast/energetic, 2.0 slow/emotional.
- **Always ~1 s shorter than the video** (15 s video → 14 s VO ≈ 35 words, calm, not rushed). Check the real audio length after generating. Too long → cut words or a faster voice; never regenerate the video for the voiceover.
- **Voice:** filter by language, accent, gender, age, use case; pick by the voice description to fit the audience and tone; play a sample; reuse the same saved voice across a campaign.
- **Languages:** same script, new VO script "Speak in <language>" + its own voiceover node with a voice in that language; run in parallel; match each in the Video Editor; check each language's length (translations run longer).

**The user's words (fixed).** Brand, product and feature names and every word the user wrote (a script, a tagline, an offer name) are never rewritten, shortened, translated or "corrected", in any language; a word in another language stays in that language. Write them as given in every VO script, speech line and caption, and listen for each one in every clip after it runs. A clip that says a word wrong is regenerated alone (it is short: the plan keeps such lines in their own short clip), never the whole video. If the voice keeps getting it wrong: the line as a VO first (`elevenlabs/v4`, the word spelled the way it is said), then that VO in the clip, by the next point.

**Exact audio or a word-perfect script.** When the user gives an audio file to keep as is, or a script that must be said word for word, build the speaking shots on a **Talking Head** node with that audio (`create_talking_head_node`): it keeps the audio. Seedance with the audio connected as a reference still regenerates the speech and changes words, so use it only where small changes are fine, and say so in the plan. Check every word of the render against the script.

**Music.** A song ad, where every word is sung: `lyra-music-ad`. Otherwise write the music brief from the script's mood; music node `elevenlabs/music` by default (Lyria 3 / Lyria 3 Pro if asked).
- Prompt: genre, era, BPM, key/mood shift, instruments, sync points (hit on the hook, lift on the reveal, resolve on the CTA), hook in the first 2 s, fade-out. Example: "Dark-to-hopeful cinematic electronic underscore, 110 BPM, D minor shifting to F major at the CTA; pulsing synth bass, metallic percussion, risers and impacts on the press, resolving into clean uplifting synth chords. Instrumental only, polished modern mix, smooth 1 s fade-out."
- **Anyone speaks in the video → instrumental only, no vocals, no singing, no humming.** Keep `force_instrumental` on.
- **Length = video + ~5 s** (10 s video → 15 s track, `music_length_ms`), trimmed in the Video Editor, because the fade starts early.
- **No artist names** (they can error). Check the script too.

**No music in a clip where someone speaks (fixed rule).** Video models, Seedance above all, add their own background music when the prompt leaves room: some clips get it, some don't, and every clip gets a different track. When a person speaks on camera that music is baked into the voice: it can't be removed or muted without losing the dialogue, and under our score it becomes two tracks playing at once. So:
- **Every clip with speech** (dialogue, a person talking to camera, a line in the clip, an in-clip narrator) gets this sound line: "Sound: dialogue and the natural sounds of the scene only (room tone, steps, a door, a cup on the table); no music, no background music, no soundtrack, no score, no song, no humming". And "background music, soundtrack" in its Avoid line.
- **Clips without speech:** no ban needed. If the generator adds music, that's fine: in the Video Editor the clip's sound can simply be muted and our music laid instead. With a separate voiceover and nobody speaking on camera, write "no speech, no voice".
- **Allowed in a clip with speech:** the voices, the sounds of the action (a door opening, steps, a phone buzz, a kettle, a crash), room tone and ambience. Not allowed: any music, song, humming or jingle under the voice.
- **Our music is its own music node** (instrumental when anyone speaks), on its own track in the Video Editor, under the dialogue.
- **Sound stays on at generation** (the voices and scene sounds are needed), so the prompt is the only guard. After the clips run, check each clip's own sound before laying music (`lyra-result-check` measures it; otherwise ask the user to listen for music inside the clips where someone speaks). Such a clip that came back with music anyway is rerun with the same sound line (its credits in the same message): muting it would mute the voice too.

**Mix in the Video Editor:** `lyra-video-editor` → Audio (voice first, music under speech, trim and fade, which clips are muted).
