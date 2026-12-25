# Models, prices and settings (Reference A)

Always call `list_node_configs` first: it is the live source of models, durations, resolutions and limits.

**The order of recommendation (one list for every video skill).** The user always picks; suggest from the top:

1. **Seedance 2.5:** real people, UGC, speech, realism, 3D animation.
2. **Seedance 2.0:** 2D illustration, flat cartoon, stylized, UI/UX, moving text, exact start and end frames.
3. **HappyWan:** a strong all-round model at less than half the price of Seedance 2.5; one clip up to 45 s.
4. **Flux 3 Max:** cheaper than Seedance 2.5; smooth motion for mascots and simple actions.
5. **Other options, named but not in the four:** Seedance 2.6 (the newest, up to 4K, the most expensive), MiniMax H3 (the cheapest), Sora 2.

**Not recommended: Kling (every version, Motion Control included), Veo, Gemini Omni, Runway Gen.** Never suggest them, never put them in a quiz, never use them as a fallback. They are used only when the user asks for one by name. A template that comes with one of them is switched to the list above.

## Model choice (a quiz question in every video skill)

Always asked, never skipped, as **two questions** (a card holds at most four options, so model and quality are split):

1. **Model:** Seedance 2.5 · Seedance 2.0 · HappyWan · Flux 3 Max, all four every time, Flux last, the recommended first (Seedance 2.5 for people, UGC, speech, realism and 3D; Seedance 2.0 for 2D, stylized, UI and exact frames). The question's text adds the others with their price: "Also possible: Seedance 2.6, MiniMax H3, Sora 2; write it in your own answer." Each option has this plan's price at 720p **and** at 1080p, the time per clip and one line of pros and cons.
2. **Quality:** "Which quality should the video be?" Standard, 720p (MiniMax 768P), recommended · High, 1080p (MiniMax 2K; Seedance 2.6 also 4K). Give this plan's price at each quality for every model offered, not only the recommended one, so the user can compare.

Both go in the same quiz card set, next to each other. Each option: the price of this plan's clips, the time per clip, one line of pros and cons. From Lyra's node prices and an in-house test (Dec 2026: the same image and prompt, 8 s clips, UGC, a 3D mascot, hands with a product, an app screen):

| Model | 720p, credits per second | 1080p, credits per second | Time per 8 s clip | Strong at | Weak at |
|---|---|---|---|---|---|
| **Seedance 2.5** (recommended for people) | 39.3 | 96.7 | 3.3–4.6 min | the most natural people and speech; recomposes the shot | small text on screens drifts; can cut between shots on its own |
| **Seedance 2.0** (recommended for hands with a product, app screens, 2D) | 22.7 | 56.2 | 3–4.3 min | one continuous shot from an exact first frame; the cleanest small UI text; physics of hands and liquids | speech can end early with a silent tail; 15 s at most |
| **HappyWan** | 15 | 30 | about 2–3 min (Lyra's estimate) | the price; one clip up to 45 s; images, video and audio as references | frames are ignored when references are connected |
| **Flux 3 Max** | 25.5 | 43.5 | 7.3–8.9 min | cheaper than Seedance 2.5 and 2.6, and than Seedance 2.0 at 1080p; smooth motion for mascots and simple actions | the slowest; quiet mono sound; jumps and odd grips in hand actions |
| Seedance 2.6 | 43 | 105.8 | about 2–4 min (Lyra's estimate) | the newest Seedance; 4K; clips up to 30 s | the highest price |
| MiniMax H3 | 12 (768P) | 19.5 (2K) | 4.6–5.1 min | the cheapest; very expressive people and mascots | sound comes very loud (peaks near 0 dB, lower it in the edit); garbles small text |
| Sora 2 | 15 (no quality setting) | – | about 3 min (Lyra's estimate) | cheap short shots | 4, 8 or 12 s only; no references, no last frame |

Prices read from the nodes on 25 Dec 2026. They change: the node's `credits` is the final word, so read it before giving the plan's price.

Example option: "Seedance 2.5, 720p (recommended) · ≈ 590 credits at 720p, ≈ 1 450 at 1080p (15 s) · ~4 min a clip · the most natural face and speech". Write the numbers for this plan, never the table. Another model only on the user's choice, written in the plan. Say the price plainly: "This is the more expensive option, but it gives the best quality for this video." Give the cost in the plan (Credit prices below).

**Cheaper** (one step at a time, show the new price): 720p instead of 1080p → HappyWan, or Flux 3 Max or MiniMax H3 → shorter clips or fewer takes → drafts on **Seedance 2.0 Fast** or **Mini**, then only the winner rerun on 2.5 or 2.0. For people talking, say that faces and speech lose quality on the draft models and let the user decide.

**Task → model:** real people, UGC, dialogue, product or nature realism, 3D animation (feature-film style) → Seedance 2.5 · 2D illustration, flat cartoon, UI/UX, moving text, exact first + last frame → Seedance 2.0 · a movement repeated exactly from a video (the user's own footage, never a competitor's) → Seedance 2.5 with the character image and the motion video as references (the copy is close, not exact: say it in the plan) · drafts → Seedance 2.0 Fast / Mini.

**Model cards (Lyra, Oct 2026)**
- **Seedance 2.5** (flagship, real people): 4–30 s or `adaptive` (fits length to the dialogue/script); up to 30 s in one clip. **References only: never first/last frame (the fields exist but error out).** Technical max 30 images / 10 videos / 10 audio, never pushed (see reference policy). Refs are named [Image1], [Image2]… in the prompt. Default 720p (our default too; 1080p only on the user's choice). Angle and details can shift.
- **Seedance 2.0** (illustration, UI/UX): 4–15 s, `-1` = intelligent duration. Image as **frame** (start/end; picture kept exactly) or **reference** (looser), never both in one node. Rule: image with UI or any text → frame; no text and exactness not important → reference; unsure → ask. Technical max (per list_node_configs) 9 image / 3 video / 3 audio refs, never pushed. Default 720p (ours too; 1080p on the user's choice). Fast and Mini: cheaper, max 720p, drafts.
- **HappyWan:** 2–45 s or `adaptive`; 480p, 720p, 1080p. References are named Image 1, Video 1, Audio 1 in the prompt. First and last frames are ignored as soon as any reference is connected: use one or the other. The seconds of reference videos are billed too.
- **Seedance 2.6:** 4–30 s or `adaptive`; 720p, 1080p, 4K; references ([Image1], [Video1], [Audio1]) or first/last frame, never both.
- **Flux 3 Max:** 5–20 s; images as keyframes along the clip. **MiniMax H3:** 4–15 s. **Sora 2:** 4, 8 or 12 s, a first frame only, no references.
- **Images:** Nano Banana Pro for finals (text, UI, people, realism, sharp), Nano Banana 2 for drafts.

**Settings in the Video Generation node:** model → seconds (or adaptive) → aspect ratio 9:16 (confirm) → quality **720p by default** (offer 1080p in the quiz: sharper faces and details, ≈ 2.5× the price on Seedance, 2× on HappyWan) → sound **on** → how images connect (frame or reference, by model).

**Reference policy.** Limits are a technical maximum, not a target: many extras make the model unpredictable. Never tell the user how many references a model takes or suggest adding many. Default references = the images you generated (character, keyframe, product, UI). Write the montage yourself in the script; a video reference only when the user asks or the brief requires copying an edit (it works only as an editing reference). An audio reference only when the user brings a track (the video is fitted to it).

**Longer than a model allows (e.g. 1 minute).** Say honestly no model makes a minute in one clip (45 s HappyWan, 30 s Seedance 2.5 and 2.6, 15 s Seedance 2.0). Offer: (A) two 30 s videos from the same idea and image, joined in the Video Editor; or (B) the full 60 s script split into two 30 s parts (check each part's length), the same reference(s) or a few style references for both, two videos in one style, joined in the Video Editor. Same model, character, style anchor, voice and music in both halves. Always tell the user first that this is possible and how.

**Credit prices** (Lyra, Oct 2026; credits per run, rounded up; a node's `credits` in `get_workflow` is always the final word):

| Node | Price |
|---|---|
| Video models | the table in Model choice; `adaptive` counts as the model's longest clip |
| Seedance 2.0 Fast, 2.0 Mini | read the node |
| Nano Banana Pro 2K / Nano Banana 2 1K | 23 / 11 per image |
| GPT Image 2 / Ideogram 3.0 Turbo | 20 / 5 per image |
| Music (ElevenLabs) | 1.25 per second of the track |
| Voiceover · AI text node | ≈ 2 · 1 |
| Video Editor, uploads, notes | 0 |

Count multiplies the price; ratio, sound on or off and frames vs references don't change it. Example (default build): character 23 + phone shot 23 + 15 s Seedance 2.5 720p 590 + 20 s music 25 + VO 2 ≈ **660 credits** (at 1080p the clip is ≈ 1 450, total ≈ 1 525). Models or settings not in the table: build, read the node, then tell the user.

**Text nodes.** Claude writes brief, script, voiceover script and music brief itself into user text nodes (the AI text nodes can't be created with the tools). Exception: **Creative Analysis** (`pattern_import`): when the user brings a reference video and the node is available, use Upload Video → Creative Analysis and write the script from its output.

**Video Editor and captions → `lyra-video-editor`.** The Video Editor is the `video_composer` node (0 credits). Assembly (order, trims, layers), the mix (VO, music volume, trim, fade-out, clip sound), the end card, on-screen text, captions (ask first; size 80, 75% of the height, word check), speed, freeze frame, effects, transitions, safe zones, export, the pre-render check, the render and the 59 / 30 / 15 s cutdowns all live in `lyra-video-editor`; follow it for stage 3.
