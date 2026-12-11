# Truth, delivery and checks

## Truth and disclosure

- An AI person is a creative performance, never a real customer. No fake testimonials, reviews, ratings, "verified" badges or durations of use as proof. Real reviews can be quoted as proof only as text (caption, card), attributed as reviews, never put in an AI person's mouth as if they wrote it.
- No real people, creators, celebrities or lookalikes; no cloned voices of real people.
- No credentials the persona doesn't have (doctor, financial advisor, therapist); no health, money or body results beyond the Brand Kit's approved claims.
- Platforms label AI content: Meta and TikTok expect a visible AI label on photorealistic synthetic people, and auto-detect content credentials. In the US the FTC treats an undisclosed synthetic endorsement as a deceptive testimonial and expects both "ad" and "AI" disclosure. Tell the user once, in the final report, to turn on the AI-generated label when they set up the campaign. Not legal advice; they check current platform rules.
- **Brand safety** (Lyra's System Preamble, `../lyra-video-ad-generation/references/brief-and-script.md`): no profanity, no political statements, no unsubstantiated health claims, no competitor disparagement. The Brand Kit's **forbidden claims are enforced absolutely**, in every spoken line, caption, visual and VO; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.

## Deliverable and naming

1. A "UGC script" text node: pain moment, character card, place, format, speech per clip, cuts, captions marked for post.
2. Character image(s), clip(s), B-roll and UI inserts as planned.
3. One finished video per persona (or per format, or per ending in an ending A/B), each in its own Video Editor.

Name every final by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`), with the persona after the format: `Stride_NeverStartsRunning_Storytime_UGC-P1_H3_9x16_EN_v1` (`H1` when only one opening exists). Node label: "Final: P1 Dana · C1H3 storytime running".

## Common mistakes

| Mistake | Prevention |
|---|---|
| A second, stray phone in the frame ("phone propped against a mug" while the phone is also the camera) | When the phone is the camera, the prompt never mentions another phone; describe where the camera stands, not a phone in the scene |
| "No visible screen" ignored by the model | Say what is there instead: "the phone's screen faces away from the camera", or hands and framing that hide it |
| One 30 s clip for the whole ad, so any defect means regenerating everything | 2 to 3 clips of 5 to 10 s for 15 to 30 s ads, unless one long take is needed for the same voice and face |
| Persona invented without reading the Brand Kit's audience | Pain map and pain moment first; casting from the audience |
| UGC opens on someone just starting to talk, no hook | Hook from `lyra-video-hooks` by default (`hooks-in-ugc.md`) |
| Hook played by a different person or voice than the body | Same character card and voice anchor in the hook |
| Second line repeats the hook instead of moving on | The speech continues the hook |
| Portrait blur, gimbal moves, graded "cinematic" phone video | Phone optics: 24mm, deep focus, micro-jitters |
| Nobody holds the camera (a floating, smooth "film" camera) | A camera setup in every prompt: handheld, walking, car mount, propped, tripod, mirror, someone else films |
| Phone held in hand while driving | Phone in a mount, or the car is parked |
| Model-perfect person, studio light, editorial look | Realism rules; phone-real light and framing |
| Setting chosen because it looks nice, not where the pain happens | The pain moment picks the place |
| Speech written as ad copy | Spoken words, read aloud; the app named where the concept planned it |
| Fake testimonial ("I've used it for 3 months", 5 stars) | Creative scene only; proof only from real reviews, as text |
| Too many words, rushed voice, broken lip-sync | Word budget, one short sentence per 3 to 5 s, clip minus 1 s |
| Voice doesn't fit the face or changes between clips | Voice anchor word for word; one longer clip; fallback VO as audio reference |
| The wrong person speaks in a dialogue | Lines tied to [ImageN]; listener still; one clip per line if needed |
| Another video model than Seedance 2.5 for UGC, sound off | Seedance 2.5, sound on (720p by default, 1080p on the user's choice) |
| First / last frame on Seedance 2.5 | References only |
| Invented app screen in the person's hand | Screen hidden, or the user's screenshot as UI insert |
| Captions added without asking, or forgotten after a yes | Ask in the approval message; if yes, captions for all speech in the Video Editor |
| Seedance adds its own background music under the live voice | No-music sound line in every clip + "background music" in Avoid; our music only in the Video Editor; rerun a clip that still has music |
| Music under a talking head drowning the voice | No music by default for talking formats; otherwise about 0.05 to 0.1 under live speech |
| Template run as it came (Kling, "flawless", text in prompts) | Adapt by `templates.md` |
| Two personas differ in script or place too | Only the persona changes in an A/B |
| AI label not mentioned | One line in the final report |
| CTA only on the end card, or no CTA in her speech | The CTA in the speech before the ending, plus the text panel |
| UGC ending on the person by default, no app at all | The standard end card, or native only by the quiz, with the icon panel in the last 2 s |
| On-screen text on frame 1 repeats the spoken line | A second hook with its own loop |

## Quality gates

- **Stage 0 (script, Claude checks before sending):** tied to one pain? Hook built with the hook skill (or a stated reason why not), and it passes its line checks? Persona, place, voice and speech tell one idea? Words counted, fit the clip minus 1 s? Spoken, simple, specific, true? No fake proof?
- **Stage 1 (character images):** looks like a real person from this audience, not a model? Phone-real, not editorial? Place matches the pain moment? Expression fits? Hands and phone natural, screen hidden or right?
- **Stage 2 (clips):** lip-sync matches the words? The app name pronounced right? Voice fits the face and stays the same across clips? Not rushed, natural pauses? Small real gestures, no overacting? Same face and outfit through the cuts? Camera feels like a phone, and it moves as the setup allows (handheld jitters, walking bob, static when propped)?
- **Stage 3 (final), app ad check:** is it clear in one watch what the app does for this person? Does the app fit the scene naturally, not glued on? Does the promise match the store page and the real first session? Is the CTA an install or trial step with the real offer?
- **Stage 3 (final):** pain recognisable in 1.5 to 3 s? Spine in order, the CTA spoken before the ending, the same words on its text panel? The ending as picked (end card 1.5–3 s with sound, or native with the icon panel)? Captions (if the user said yes) on all speech, size 80, at 75% of the height, not over the face? Music (if any) under the voice? 9:16, planned resolution (720p by default), planned length? Named by the template? AI label reminder given?

## After the test

Read the test as in `lyra-video-hooks` (After the test): hook rate, hold rate, then the numbers that matter for apps: installs per 1,000 impressions, cost per trial, trial to paid, day-7 retention. UGC formats differ downstream: skits and method-first videos often get fewer but better clicks, so judge by trials and payers, not CTR alone. The persona, the pain and the format are each a hypothesis: say which one won. Then offer: a new persona on the winning script, the winning persona in a new format, new hooks on the winner (`lyra-video-hooks`, mode A), other sizes or languages.
