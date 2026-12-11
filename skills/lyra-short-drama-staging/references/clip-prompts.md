# Clip prompts, look, voices and music

## The look: style anchors

Pick one style per film and hold it to the last frame. The style is written once as a **style anchor** in the script and repeated word for word in every image and clip prompt.

| Style | Style anchor (write the look, not a studio name) | Best for | Video model | Watch out |
|---|---|---|---|---|
| **3D animation** (default) | "stylized 3D animated feature film look, soft rounded character design, big expressive eyes, subtle subsurface skin, warm global illumination, detailed lived-in sets, gentle depth of field, rich but soft colors" | most apps; wide audiences; dialogue | Seedance 2.5 refs | drift toward photoreal faces; plastic toy look; too dark interiors |
| **2D anime** | "2D anime style, clean thin lineart, cel shading with two-tone shadows, expressive eyes, painted backgrounds, soft light bloom" | Gen Z, learning, dating, games-adjacent, wellness | Seedance 2.0 refs (frames for exact shots) | lip-sync weak in flat 2D: short lines or narrator; line wobble |
| **Storybook watercolor** | "children's picture book illustration, delicate hand-drawn linework, watercolor and colored pencil textures, muted pastel palette, cozy light" | calm, learning, kids and family, wellness | Seedance 2.0 refs | stays static; narrator works best; keep scenes simple |
| **Kawaii doodle** | "ultra-simple Korean kawaii doodle, thick clean black outlines, rounded blob shapes, flat pastel colors, almost no shading, sticker style" | fables with animals or mascots; finance, beauty and habit apps for young audiences | Seedance 2.0 refs | very simple faces: emotion through posture, tears, props; music + narrator |
| **Stop-motion / knitted / clay / felt** | "fully knitted miniature world, visible stitches, tactile yarn, macro photography, shallow depth of field, warm 35mm look, subtle stop-motion feel" (or clay / felt) | emotional and wellness apps, premium feel, delicate topics | Seedance 2.0 (frames or refs) or 2.5 refs | scale errors (a giant phone); the material changes between shots |
| **Realistic: sitcom / real life** | "naturalistic real-life scene, handheld or locked-off camera, available light, real lived-in locations, natural skin texture, unpolished, natural comic timing" | language, utilities, productivity, delivery; audiences that skip polished ads | Seedance 2.5 refs | uncanny faces; overacting; see Realistic drama below |
| **Realistic: vertical mini-series** | "vertical mini-series look, cinematic soft key light, motivated practical lights, shallow but readable depth, faces filling the frame, natural skin texture" | money, career, relationships, dating; audiences that live in drama apps | Seedance 2.5 refs | identity drift; melodrama tipping into parody; AI label |
| **Realistic: confession** | "one person telling their story to an audience, stage or studio light, intimate close-ups, cutaways to the past" | mental health, relationships, money | Seedance 2.5 refs | must stay clearly a dramatization; AI label |
| **Motion comic** (budget) | the chosen 2D style as illustrated panels, camera moves across each image, narrator | tight budget, a story test before a full build | Seedance 2.0 Fast or 2.0 (frames), slow push-ins | feels cheap if the story is weak; for story tests |

**Style rules:**

- **No studio, franchise or artist names** in prompts and never a known character or a lookalike. Describe the look (shapes, lines, shading, light, palette, textures). It keeps the style ours, keeps the models from refusing, and keeps the brand safe.
- **The Brand Kit's palette sets the world.** One dominant color family from the brand, kept in sets and the hero's outfit; the payoff can be a little brighter and warmer than the pain chain (the light change is part of the story).
- **Style drift is the main risk in a long film.** The style anchor goes first in every prompt, the character sheet is a reference in every image and clip, one image model and one video model for the whole film.
- **Choose with the user.** Offer 2 to 3 styles with one line each and a recommendation tied to the audience and category. A strong test set for one story is the same script in an animated and a realistic style.

## Realistic drama

Three flavours, all on Seedance 2.5 with references, all built with the realism rules of `../lyra-ugc-video/references/person.md` (real skin, lived-in places, casting from the audience, never "flawless") but with motivated cinematic light instead of phone-real.

| Flavour | Looks like | Writing | Camera and acting |
|---|---|---|---|
| **Sitcom / real life** (Praktika-like) | an overheard real situation: a plane, a kitchen, an office | situational comedy; a stranger or colleague starts the turn early; the app used inside later scenes | handheld or locked-off, eye level; natural acting with comic timing; real ambience |
| **Vertical mini-series** (ReelShort-like) | a heightened soap: faces fill the frame, reaction close-ups, a big reveal | high-concept first line, a reveal, a reversal; the comeback | close-ups and reaction beats written into the script; rack focus; end each scene on the most surprised face, not on the reveal itself; acting heightened but not parody |
| **Confession** (BetterMe-like) | one person telling an audience what changed their life | the twist in the first line; short past flashes; the app as the moment they understood | a stage, a podcast set or a sofa; close-ups and listeners' reactions; one speaker |

**Craft rules for realistic AI drama** (practitioner tips):

- 1 to 2 short sentences per shot; on a longer line, cut away from the mouth to a listener or a detail.
- One camera axis per dialogue exchange: reverse angles make backgrounds drift; a new location is safer than a new angle.
- Frame above the hands when you can; hands are the most visible AI tell.
- Layer room tone and ambience under every line; silence exposes AI voices.
- Same signature wardrobe through the film; a change of outfit only with a new character image.
- **Fiction frame:** the characters never claim to be real customers. Confession-style lines ("I used this app and…") are a dramatization: say so (`../lyra-short-drama/references/truth-and-safety.md`). The AI label goes on; for the EU, a small in-frame "AI-generated" note is the safe default for realistic people (the BetterMe ad does this).

## Dialogue, voices, music and text in the build

Three modes; pick in the plan, by style and by what the user prefers. **No mode ever generates text in the clip:** every clip prompt says "no subtitles, no captions, no on-screen text"; captions, chapter markers and title cards are added in the Video Editor.

| Mode | How | Best for | Watch out |
|---|---|---|---|
| **A. Dialogue in the clip** (default for 3D and realistic) | the lines in quotes in the clip prompt, each tied to its speaker by [ImageN]; Seedance makes voice and lip-sync | the series feel; 3D, realistic | wrong speaker; voices drift between clips; the model adds its own subtitles |
| **B. Narrator** | an ElevenLabs voiceover (the hero's diary voice "I used to…" or a third-person storyteller) over clips with ambience and action sound only | 2D, kawaii, storybook, stop-motion; exact wording; cheap localization | less "series" feel; VO must match the cuts |
| **C. Mixed** | dialogue in the key scenes (witness lines, the handover, the ask), the hero's inner voice over the montage (the pain chain fast-cut, the "Day 14" payoff) | longer films; montage-heavy stories; confessions | two voice sources must sound like the same person: the inner voice uses the hero's voice anchor |

The lines themselves are written in the story (`../lyra-short-drama/references/lines.md`); here they go in word for word.

**Voice consistency across clips (mode A).** Same voice anchor, same model, one speaker per line. If a voice drifts, offer: regenerate the clip; or **voice lock**: record each character's lines as a voiceover node (the ElevenLabs model `list_node_configs` lists first; one saved voice per character), then give Seedance 2.5 that audio as reference for lip-sync (up to 30 s of audio per clip). In a two-speaker clip, [Audio1] is one character's lines and [Audio2] the other's, each tied to its speaker in the prompt; if the wrong mouth moves, one clip per speaker. Exact words and the same voices in every clip, a little less natural acting (`../lyra-video-ad-generation/references/audio.md`).

**Music.** By the beat sheet's cues: one score for the whole film (`elevenlabs/music`, instrumental, length = film + ~5 s) with its arc (tension in the pain → silence or a real sound at the drop → a lift after the app → bright at the win → a short button on the end card). Or two tracks (before / after) crossfaded at the time jump. Under dialogue about 0.1 to 0.2 track volume; up to ~0.3 under a narrator; louder in the title cards only if the music track is split there (otherwise keep one level). The times in the music brief are approximate; align by trimming in the editor. Clip prompts: "Sound: dialogue and natural ambience only, no music, no score."

**Captions.** Asked first in the approval message (base rule). If yes: all speech, added in the Video Editor, by the base rule (`lyra-video-editor` → Captions): size 80, at 75% of the height (y = 1440 on 1080×1920), never over a face, high-contrast, one place. Series look: white with a dark outline or shadow; karaoke style (the editor's active-word highlight in a brand color, used in Lyra's own story templates) also works well in this format. The user checks the words and the app name.

**Time cards and chapter markers.** Clock times ("7:15"), practice cards ("Day 1", "A few weeks later"; never a countdown over the recovery when timelines are restricted), places ("Monday"): text added in the Video Editor over the first second of each scene; a full title card is a plain black or brand-color 9:16 image (uploaded, or a plain Nano Banana Pro image without text) held 1 to 1.5 s with the text added in the editor. Text and captions are added in the editor's interface: in the final report, list for the user exactly which captions, chapter markers and title cards to add and where.

## Prompt rules

| Node | Write | Avoid |
|---|---|---|
| Story and build sheet (text nodes) | the beat sheet from `lyra-short-drama` and the build sheet (`staging-docs.md`): takes with their cards, seams, lines with speakers and word counts, cards and captions marked for post, music cues, end card, cutdowns, ad copy | ad copy inside the film's lines; claims not in the Brand Kit; a single block of prose without timings |
| Character sheet | style anchor → the card word for word → full body, front three-quarter, neutral pose, plain soft background → "single character, one image, no text" | studio or artist names; text; several poses in one image (unless a turnaround is wanted) |
| Location keyframe | "Use the exact characters and style from the reference images" → the scene: who, where, doing what, the emotion at the start of the scene → the set with 2 to 3 story details (the puddle, the coffee stain) → light and time of day → framing for 9:16 → "single illustration, one scene, no comic panels, no speech bubbles, no text" (for realistic: "single photograph, one scene, no text") | re-describing the faces (the reference holds them); comic panels; captions |
| Phone image | the hero holding the phone toward the camera in the style, the screen showing the logo or screenshot from the reference "exactly as in the reference, every letter" | an invented UI; a placeholder app name |
| Take (Seedance 2.5, references) | style anchor first → roles: "[Image1] is Mia… [Image2] is the kitchen at night" → the opening frame (camera position, what's in frame, where each object stands) → the shots with "cut to", a named close-up for every carrying face, the other person's action → the action before each line → each line in quotes after its speaker, the listener silent → acting through actions (she freezes, he blinks slowly) → camera per shot → "Sound: dialogue and natural ambience only (the scene's own sounds: a door, steps, cups); no music, no background music, no soundtrack, no score" → the held frame (one action, a still second) → "No subtitles, no captions, no on-screen text" → short Avoid line | stage directions inside quotes; more than one line per 3 s; music in the clip; the full look re-described |
| Clip (Seedance 2.0, 2D) | style anchor → roles → one simple action per shot, expressive poses → slow camera moves → sound line (no speech in mode B) → end state → no text | complex choreography; long dialogue in flat 2D |
| Narrator VO | the exact words only, one continuous text, sized to the film minus ~1 s, the hero's voice or a storyteller | labels, brackets, "(sad)", scene names |
| Music brief | genre, tempo, instruments, the arc with times (comic tension 0 to 28 s → soft 28 to 33 s → warm lift 33 s → bright 44 s → resolve on the end card), instrumental only, length = film + 5 s | artist or film names; vocals |

**Pattern: clip with dialogue (Seedance 2.5, references, 3D animation).**

> Style: stylized 3D animated feature film look, soft rounded character design, big expressive eyes, warm global illumination, detailed lived-in sets. [Image1] is Mia: dark curly hair in a low ponytail, small gold hoops, sage-green overshirt, white tee. [Image2] is Dana, her boss: sharp grey bob, black blazer, red reading glasses. [Image3] is the glass meeting room at 10:30, morning light, a client presentation on the screen. Shot 1, medium shot: Mia is asleep upright at the table, her cheek sliding slowly down her hand. Dana stops mid-sentence, lowers her glasses and says flatly: "Are we… boring you?" Cut to: close-up, Mia jolts awake, a sticky note stuck to her cheek, eyes wide. She says: "No! No. I was… visualising." Cut to: Dana's slow blink, she says nothing. Dialogue and natural office ambience only, no music, no background music, no soundtrack, no score. Each line spoken by its speaker only, the listener silent. Ends on Mia peeling the sticky note off, mortified. No subtitles, no captions, no on-screen text. Avoid: photoreal faces, identity drift, outfit change, extra fingers, flicker.

(9 spoken words in a ~9 s take, ending on a held frame for the seam to the next take; this take is also the pilot.)

**Pattern: location keyframe from the character sheets.**

> Use the exact characters, faces, outfits and style from the reference images. Stylized 3D animated feature film look, soft rounded character design, warm global illumination. New scene: a small kitchen at 23:55, Mia sits on the floor against the fridge, still in her overshirt, hair down, with a mug, the phone's light on her face, tired and teary; a sink of dishes, a half-eaten cereal bowl, her work badge on the counter. Cool blue night light from the window, a warm stove lamp. Vertical 9:16, Mia in the lower middle third. Single illustration, one scene, no comic panels, no speech bubbles, no text.

**Pattern: realistic sitcom clip (Seedance 2.5, references).**

> Naturalistic real-life scene, handheld camera at eye level, available daylight, natural skin texture, unpolished. [Image1] is Rafael: early 30s, short dark hair, light stubble, rust-colored t-shirt, a backpack. [Image2] is the barista: late 40s, grey beard, rolled-up sleeves, a canvas apron. [Image3] is a small café abroad, a counter with pastries, a queue behind Rafael, morning light from the street. Rafael tries to order, the barista answers fast in the local language, Rafael freezes and points at a pastry. Cut to: the woman behind him in the queue, hiding a smile. Cut to: the barista slides the coffee over and says kindly, slowly: "Next time, you order in full sentences, okay?" Rafael laughs at himself: "Deal." Dialogue and café ambience only, cups and street noise, no music, no background music, no soundtrack, no score. Each line spoken by its speaker only. Ends on Rafael stepping outside and taking out his phone. No subtitles, no captions, no on-screen text. Avoid: identity drift, plastic skin, warped hands, people turning to camera.

(The cold open and first pain beat of a fictional language app's comeback story; in a real build the app, the lines and the market come from the user's Brand Kit.)

**Take prompt checklist:** style anchor · who is who ([ImageN]) · where and when · the opening frame as a camera position · one action per shot · named close-ups · the other person's action · the line and its speaker · camera per shot, one unusual angle · light (the pain cooler, the win warmer) · sound line · the held frame · no text.
