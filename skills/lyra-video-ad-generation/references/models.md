# Models, prices and settings (Reference A)

Always call `list_node_configs` first: it is the live source of models, durations, resolutions and limits.

**Seedance by default, the model is the user's choice.** The recommended model is Seedance: **Seedance 2.5** for real people, UGC, speech, realism and 3D animation; **Seedance 2.0** for 2D illustration, flat cartoon, stylized, UI/UX, moving text and exact start / end frames. Every video quiz asks the model and the quality (Model choice, below); the other options are Flux 3 Max and MiniMax H3 with their trade-offs. Kling, Veo, Sora, Runway and the rest are never offered or used without the user's explicit yes, even when cheaper or when a template uses them (switch the template's model to Seedance).

## Model choice (a quiz question in every video skill)

Always asked, never skipped, as **two questions** (a card holds at most four options, so model and quality are split):

1. **Model:** Seedance 2.5 · Seedance 2.0 · Flux 3 Max · MiniMax H3, all four every time, the recommended first (Seedance 2.5 for people, UGC, speech, realism and 3D; Seedance 2.0 for 2D, stylized, UI and exact frames). Each with this plan's price at standard quality, the time per clip and one line of pros and cons.
2. **Quality:** Standard, 720p (MiniMax 768P), recommended · High, 1080p (MiniMax 2K), with the recommended model's price for this plan at each ("720p ≈ 580 · 1080p ≈ 1 250").

Both go in the same quiz card set, next to each other. Each option: the price of this plan's clips, the time per clip, one line of pros and cons. From Lyra's node prices and an in-house test (Dec 2026: the same image and prompt, 8 s clips, UGC, a 3D mascot, hands with a product, an app screen):

| Option | Price per second | Time per 8 s clip | Strong at | Weak at |
|---|---|---|---|---|
| **Seedance 2.5, 720p** (recommended for people) | 32.4 | 3.3–4.6 min | the most natural people and speech; recomposes the shot | small text on screens drifts; can cut between shots on its own |
| Seedance 2.0, 720p (recommended for hands with a product, app screens, 2D) | 27 | 3–4.3 min | one continuous shot from an exact first frame; the cleanest small UI text; physics of hands and liquids | speech can end early with a silent tail |
| MiniMax H3, 2K | 19.5 (12 at 768P) | 4.6–5.1 min | the cheapest; very expressive people and mascots; 2K | sound comes very loud (peaks near 0 dB, lower it in the edit); garbles small text |
| Flux 3 Max, 720p | 25.5 | 7.3–8.9 min | smooth motion for mascots and simple actions; images as keyframes at set times | the slowest; quiet mono sound; jumps and odd grips in hand actions |
| 1080p (any Seedance) | 2.4× the 720p price | a bit longer | sharper faces and details | the price |

Example option: "Seedance 2.5, 720p (recommended) · ≈ 490 credits · ~4 min a clip · the most natural face and speech". Write the numbers for this plan, never the table. **The one exception: Kling 3.0 Motion Control**, only when a movement must be repeated exactly from a video (a dance, a gesture, a walk), said in the plan. Another model only on the user's choice, written in the plan. Say the price plainly: "This is the more expensive option, but it gives the best quality for this video." Give the cost in the plan (Credit prices below).

**Cheaper, still Seedance** (one step at a time, show the new price): 720p instead of 1080p → shorter clips or fewer takes → drafts on **Seedance 2.0 Fast** or **Mini**, then only the winner rerun on 2.5 or 2.0. For people talking, say that faces and speech lose quality on the draft models and let the user decide.

**Task → model:** real people, UGC, dialogue, product or nature realism, 3D animation (feature-film style) → Seedance 2.5 · 2D illustration, flat cartoon, UI/UX, moving text, exact first + last frame → Seedance 2.0 · a movement repeated exactly from a video (the user's own footage, never a competitor's) → **Kling 3.0 Motion Control** (Pro; Standard cheaper), the only non-Seedance model; speech parts stay on Seedance 2.5 · drafts → Seedance 2.0 Fast / Mini.

**Model cards (Lyra, Oct 2026)**
- **Seedance 2.5** (flagship, real people): 4–30 s or `adaptive` (fits length to the dialogue/script); the only Lyra model up to 30 s. **References only: never first/last frame (the fields exist but error out).** Technical max 30 images / 10 videos / 10 audio, never pushed (see reference policy). Refs are named [Image1], [Image2]… in the prompt. Default 720p (our default too; 1080p only on the user's choice). Angle and details can shift.
- **Seedance 2.0** (illustration, UI/UX): 4–15 s, `-1` = intelligent duration. Image as **frame** (start/end; picture kept exactly) or **reference** (looser), never both in one node. Rule: image with UI or any text → frame; no text and exactness not important → reference; unsure → ask. Technical max (per list_node_configs) 9 image / 3 video / 3 audio refs, never pushed. Default 720p (ours too; 1080p on the user's choice). Fast and Mini: cheaper, max 720p, drafts.
- **Kling 3.0 Motion Control Pro / Standard** (only for an exact movement): character image + the motion video, 3–30 s (`character_orientation: video` up to 30 s, `image` up to 10 s). Motion videos with clear hands, head and body; avoid complex angles and blocked limbs.
- **Images:** Nano Banana Pro for finals (text, UI, people, realism, sharp), Nano Banana 2 for drafts.

**Settings in the Video Generation node:** model → seconds (or adaptive) → aspect ratio 9:16 (confirm) → quality **720p by default** (offer 1080p in the quiz: sharper faces and details, ≈ 2.4× the price) → sound **on** → how images connect (frame or reference, by model).

**Reference policy.** Limits are a technical maximum, not a target: many extras make the model unpredictable. Never tell the user how many references a model takes or suggest adding many. Default references = the images you generated (character, keyframe, product, UI). Write the montage yourself in the script; a video reference only when the user asks or the brief requires copying an edit (it works only as an editing reference). An audio reference only when the user brings a track (the video is fitted to it).

**Longer than a model allows (e.g. 1 minute).** Say honestly no model makes it in one clip (30 s Seedance 2.5, 15 s Seedance 2.0). Offer: (A) two 30 s videos from the same idea and image, joined in the Video Editor; or (B) the full 60 s script split into two 30 s parts (check each part's length), the same reference(s) or a few style references for both, two videos in one style, joined in the Video Editor. Same model, character, style anchor, voice and music in both halves. Always tell the user first that this is possible and how.

**Credit prices** (Lyra, Oct 2026; credits per run, rounded up; a node's `credits` in `get_workflow` is always the final word):

| Node | Price |
|---|---|
| Seedance 2.5 | 720p: 32.4 per second · 1080p: 76.5 per second · `adaptive` counts as 30 s (Dec 2026) |
| Seedance 2.0 | 720p: 27 per second · 1080p: 67.5 per second |
| Seedance 2.0 Fast | 720p: 22.5 per second |
| Kling 3.0 Motion Control (exact movement only) | ≈ 54 per second |
| Nano Banana Pro 2K / Nano Banana 2 1K | 23 / 11 per image |
| GPT Image 2 / Ideogram 3.0 Turbo | 20 / 5 per image |
| Music (ElevenLabs) | 1.25 per second of the track |
| Voiceover · AI text node | ≈ 2 · 1 |
| Video Editor, uploads, notes | 0 |

Count multiplies the price; ratio, sound on or off and frames vs references don't change it. Example (default build): character 23 + phone shot 23 + 15 s Seedance 2.5 720p 428 + 20 s music 25 + VO 2 ≈ **500 credits** (at 1080p the clip is 1 013, total ≈ 1 090). Models or settings not in the table: build, read the node, then tell the user.

**Text nodes.** Claude writes brief, script, voiceover script and music brief itself into user text nodes (the AI text nodes can't be created with the tools). Exception: **Creative Analysis** (`pattern_import`): when the user brings a reference video and the node is available, use Upload Video → Creative Analysis and write the script from its output.

**Video Editor and captions → `lyra-video-editor`.** The Video Editor is the `video_composer` node (0 credits). Assembly (order, trims, layers), the mix (VO, music volume, trim, fade-out, clip sound), the end card, on-screen text, captions (ask first; size 80, 75% of the height, word check), speed, freeze frame, effects, transitions, safe zones, export, the pre-render check, the render and the 59 / 30 / 15 s cutdowns all live in `lyra-video-editor`; follow it for stage 3.
