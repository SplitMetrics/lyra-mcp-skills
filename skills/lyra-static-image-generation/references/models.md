# Image models, settings and price (Reference A)
Always call `list_node_configs` first: it is the live source of image models, ratios, resolutions and actions. **New models will be added**: when a new image model appears, offer it only for what its config and the user's tests show it does well, and keep Nano Banana Pro as the default for realism until the team says otherwise.

**How to offer a model.** Recommend **Nano Banana Pro** for every final, and say plainly: "This is our best model for realistic people, text and UI; it costs more than the drafts, but it gives the best result." Give the cost in the plan (Credit prices below). Always ask which model the user prefers before building.

**Model cards (Lyra, Oct 2026)**
- **★ Nano Banana Pro** (`google/nano-banana-pro`, Google's Gemini 3 Pro Image): **the default for finals and the most realistic frames.** Best in Lyra for photo-real people, skin, hands, rooms, product and phone shots, on-image text, real UI placed from a screenshot, and edits that keep everything else. Resolution 1K / **2K (default)** / 4K; ratios match_input_image, 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9. Takes many reference images (Google's guide: up to 14 in one prompt); keep the set small and give each a job. ~35–50 s per image.
- **Nano Banana 2** (`google/nano-banana-2`, Gemini 3.1 Flash Image): **drafts**, and the default model of Lyra's Image Resize and Image Translation nodes. 1K / 2K / 4K; all Pro ratios plus extreme ones (1:4, 4:1, 1:8, 8:1) for banners and strips. Faster and cheaper; realism and text are checked again on Pro.
- **Nano Banana** (`google/nano-banana`, Gemini 2.5 Flash Image): the original, cheapest and fastest; no resolution setting. Quick tries, simple edits, high volume.
- **GPT Image 2** (`openai/gpt-image-2`): the only listed model with **transparent background** (`background: transparent`): cutouts, stickers, elements for designers. Ratios 1:1, 3:2, 2:3 only. Slow (up to ~90 s).
- **Ideogram 3.0** Quality / Balanced / Turbo (`ideogram-ai/ideogram-v3-*`): typography-led designs and posters; a test option when a text block keeps failing on Pro. Many ratios (1:3 to 3:1) and fixed pixel sizes.
- **Flux 2** Pro / Max / Flex (`black-forest-labs/flux-2-*`): alternatives for photo and stylized looks; Max allows a custom ratio and up to 4 MP. Offer when the user asks or wants a second look to compare.
- **Wan 2.7** / **Wan 2.7 Pro** (`wan-video/wan-2.7-image*`): alternatives; Pro up to 4K (4096×4096) with fixed sizes. Offer when the user asks.

**Task → model:** realistic people, UGC photos, lifestyle, product, phone with real UI, text on the image, edits → Nano Banana Pro · drafts, directions → Nano Banana 2 (or Nano Banana) · resize, translation → Nano Banana 2 (Lyra's default) · transparent cutouts → GPT Image 2 · type-only poster that keeps failing → Ideogram 3.0 Quality test · a second look to compare → Flux 2 Pro / Max.

**Settings in the Image Generation node:** model → aspect ratio (the placement: 4:5 Feed, 9:16 Stories / Reels, 1:1 square; `match_input_image` when editing an image) → resolution (2K; 4K for small text, UI to read, close-up skin) → count (1; 2 for the hero or persona when the user wants a choice) → references connected with their job written in the prompt.

**Cheaper ladder** (one step at a time, show the new price): Pro 4K → Pro 2K → Pro 1K → Nano Banana 2 2K → Nano Banana 2 1K → Nano Banana. Drafts first, finals later: test directions cheaply, rerun only the winners on Pro.

**Credit prices** (Lyra, Oct 2026; credits per run, rounded up; a node's `credits` in `get_workflow` is always the final word):

| Node | Price |
|---|---|
| Nano Banana Pro 2K | 23 per image (1K and 4K not measured yet: read the node) |
| Nano Banana 2 1K | 11 per image |
| GPT Image 2 | 20 per image |
| Ideogram 3.0 Turbo | 5 per image |
| Image Resize (Nano Banana 2, 1K) | 11 per target ratio |
| Image Translation (Nano Banana 2, 1K) | 11 per language |
| Edit / change element | as one generation on that model |
| AI text node · Text Split · user text, uploads, notes | 1 · 0 · 0 |

Count multiplies the price; the ratio doesn't change it. Example: personas A and B 46 + 3 ads on Pro 2K 69 + 9:16 and 1:1 of each by Image Resize 66 ≈ **181 credits**. Models or settings not in the table: build, read the node, then tell the user.

**Reference policy.** A technical maximum is not a target: every extra reference makes the result less predictable. Default references = the user's uploads (logo, screenshots, product photos) and the images you generated (persona, product shot). A style sample only when the user brings one or the series needs one look; then say its job ("[Image3] is a style reference only: copy its palette, light and grain; not its people, objects or text").
