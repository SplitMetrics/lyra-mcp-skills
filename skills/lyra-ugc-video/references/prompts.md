# Prompts and de-slop

## Prompt rules

| Node | Write | Avoid |
|---|---|---|
| UGC script (text node) | character card (with voice anchor), pain moment, place, format, spine with the lines per clip, word count per clip, cuts, B-roll, captions marked for post, CTA | ad copy; claims not in the Brand Kit |
| Character image | "UGC phone photo" → the character card word for word → in the place, mid-moment (the expression of the pain) → phone framing ("shot on a 24mm smartphone front camera", selfie at arm's length, off-center, candid) → motivated light → deep depth of field, sharp background → 2 to 3 lived-in details → "natural skin texture, visible pores, subtle asymmetry, flyaway hair, no beauty filter, no makeup airbrushing, casual, unpolished" → exclusions | "flawless", "perfect skin", "Vogue", "editorial", "luxury", "8K", "HDR", studio light, portrait bokeh, minimalist or empty background; text; logos; a visible phone screen without a screenshot |
| Keyframe (second place, two people) | the same card word for word, the new place, who is where, the moment it starts | re-inventing the person; different light logic |
| Video clip with speech | roles first ("[Image1] is Dana: face, hair, jacket, her doorstep at 7 am") → format and camera ("UGC selfie video, phone front camera at arm's length, handheld micro-jitters") → "starts speaking from the very first second" → action before each line → the lines in quotes, tied to the speaker → natural pauses, no rushed speech → voice anchor and language → "only her live in-camera speech" → cuts as "cut to" → room sound and action sounds, then "no music, no background music, no soundtrack, no score" → end state → short "Avoid" line | the full look re-described (the reference carries it; a short identity line is enough); stage directions inside quotes; more than one sentence per 3 to 5 s; on-screen text |
| Dialogue clip | each line after "[Image1] (Dana) says:" or "[Image2] (Leo) says:", the listener's reaction without speaking ("Leo listens, only Dana's mouth moves") | two people talking over each other; lines without a speaker |
| B-roll clip | one concrete action of hands or an object, same anchors, no speech, 4 to 5 s | faces (drift); a second person |

**Pattern: video clip with speech (Seedance 2.5, references).**

> [Image1] is Dana: her face, short curls under a black headband, faded black running jacket, and the front step of her apartment building at 7 am. UGC selfie video, shot on a 24mm phone front camera held at arm's length, handheld micro-jitters, deep focus, flat grey morning light, a parked bike and a recycling bin in the background. She starts speaking from the very first second. Dana sits on the step in brand-new white running shoes, an earbud falls out, she winces, looks straight into the lens, amused at herself, and says: "Third Monday I've 'started running'." She glances at her shoes and says: "New shoes, a six a.m. alarm, a playlist… nothing." Cut to: a little closer, she lifts the phone, and says: "Then I found Stride. Ten minutes, it tells me when to walk." She smiles, still a bit out of breath, and says: "I finished it. Me. It's free. Try it tomorrow morning." Natural pauses between sentences, no rushed speech. Voice: woman, early 30s, soft American accent, slightly breathy, relaxed pace. Only her live in-camera speech is heard, no voiceover. Street room tone, a distant car, birds, no music, no background music, no soundtrack, no score. Ends on her holding eye contact, a small smile. Avoid: background music, text, captions, beauty filter, studio lighting, identity drift, warped hands, visible phone screen.

(Hook H3 from the concept as the first beat: the phone tap is the physical interrupt, the line is the pain. 32 spoken words, about 13 s at a calm pace, in an adaptive clip; check the real length and trim only the silence after the last word. The end card follows in the Video Editor. The app's real screen is shown, if at all, as a UI insert.)

**UGC prompt checklist** (what every image and video prompt specifies, when it matters for the shot): objective (app ad, which beat) · the app's role (hidden phone, phone moment, real screenshot) · person (the character card) · action (one clear action, the phone interaction) · setting (the pain moment, 2 to 3 details) · camera setup (who holds the phone, how it moves) · shot size and framing · light (motivated source) · texture (skin, fabric, room) · mood (the emotion at this beat) · format (9:16, duration in the node settings, not in prose) · constraints (what must not change, the artifacts to avoid).

## De-slop

Base Reference H, plus what breaks UGC in particular:

- **Too polished:** studio light, perfect teeth and skin, beauty filter, cinematic shallow depth of field, color grading, a camera that floats. UGC = phone camera: autoexposure, slight wobble, a little noise in low light, imperfect framing.
- **Overacting:** big hand gestures, constant smile, "excited" eyebrows, nodding on every word. Ask for small, real reactions: a look away, a pause, a half laugh.
- **Lip-sync slop:** mouth out of sync, the wrong person speaking, garbled app name. Prevent: face frontal or three-quarter, mouth visible, short lines, one speaker at a time.
- **Voice slop:** voice too old or too polished for the face, a radio announcer tone, voice changing between clips, rushing to fit the words.
- **Fake proof:** fake star ratings, fake comments on screen, "verified user", a doctor's coat.
- **App fidelity:** the phone looks the same in every shot (model, color, case); the screen matches the user's screenshot exactly or stays hidden; the app icon, logo and store badges are never generated (official files only, found by `../lyra-ad-standard/references/end-card.md`); the thumb really presses the glass and the screen reacts in the right place.
