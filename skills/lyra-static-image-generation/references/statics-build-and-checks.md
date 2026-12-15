# Statics: build, prompts, series, mistakes, checks, naming
## Best way to build it
The user's explicit choices override any row. Model choice: `models.md`.

| If the request has | Best approach (graph) | Models | Why |
|---|---|---|---|
| **Nothing specific (default)**: 1–4 static ads | concept card → one Pro node per concept, 4:5, 2K, whole layout and every text in the prompt; logo / screenshot uploads as references | nano-banana-pro | fewest nodes; Pro renders people, text and UI best |
| The same person in several images (carousel, series, video later) | personas A and B first (two different people, `persona.md`; user picks) → the picked one connected as reference to every image with the person | nano-banana-pro | consistency comes from the reference, not from text |
| The app's UI in the ad | screenshot uploads → in the ad prompt, the screen "exactly as supplied" + key texts in quotes; a separate phone-shot node when the screen is the hero or keeps failing | nano-banana-pro | the UI is never redrawn (`app-ui.md`) |
| Carousel | one node per card, same anchors (palette, type, persona, background) word for word; card 1 = hook; the last card is the standard end card (logo or icon, line, "Download", arrow, badge; `lyra-ad-standard`) | nano-banana-pro | one look across cards |
| Many directions / tight budget | drafts on nano-banana-2 at 1K, count 2–3 → the user picks → winners rerun on Pro at 2K | nano-banana-2 → nano-banana-pro | spend on the winners |
| Text-heavy or type-only poster | Pro first; if a block keeps failing, an Ideogram 3.0 Quality test, or a clean zone for the designer | nano-banana-pro · ideogram-v3-quality | exact type |
| Transparent cutout, sticker, element for the designer | GPT Image 2, `background: transparent`, 1:1 / 3:2 / 2:3 | openai/gpt-image-2 | the only listed model with transparency |
| Edit an existing image (swap person, change one element, relight) | the source image connected → Pro, "change only…" prompt | nano-banana-pro | keeps everything else |
| A reference static to adapt (competitor's static, carousel, several statics, a key frame of their video) | `lyra-copy-competitor-static` → built on this skill's rules | nano-banana-pro | keeps the mechanism, not the identity |
| Other ratios of an approved ad | `lyra-image-resize` (Image Resize, Nano Banana 2) for simple layouts; a Pro **recompose** node with the ad connected when the layout or text must move | nano-banana-2 · nano-banana-pro | recompose, don't crop |
| Other languages | Image Translation (Nano Banana 2) for ads without UI; ads with UI → localized screenshots + text written in that language, new Pro node | nano-banana-2 · nano-banana-pro | the UI is never machine-translated |
| An animated version of the winner | the approved image as first frame → `lyra-ui-motion-video` (UI-led) or `lyra-video-ad-generation` | seedance-2.0 / 2.5 | the static becomes a keyframe |

**Lyra image nodes and the tools.** Lyra has image actions `image_generation`, `character_generation`, `product_screen_placement`, `change_element_on_image`, `image_resize`, `image_translation`, `upload_image`. The MCP tools create **Image Generation** (`create_image_generation_node`), **Image Resize** and **Image Translation** nodes; Character Generation, Product Screen Placement and Change Element come only from templates or the user's canvas (then `update_node` their prompt). Without them, an Image Generation node with the right images connected and a prompt written by their rules does the same job (`persona.md`, G, F).

## Prompt rules

| Node | Write | Avoid |
|---|---|---|
| Concept card (text) | hypothesis, visual, layout map with exact texts, style, palette, text count | prompts meant for the model; claims not in the Brand Kit |
| **Static ad** (image) | format and ratio in words ("static app ad, vertical 4:5") → each reference's job ("[Image1] is …") → the scene: subject, action, place, camera, light, materials (Realism) → **layout top to bottom** with every text in quotes, style, color, size → the screen "exactly as supplied" + its key texts, if any → palette (Brand Kit hex) → style line → "The only text in the image is …" → short "Avoid …" | "like the reference"; "8K, masterpiece, hyper-realistic"; extra text; generated logos, badges, UI; two promises |
| Photo (no layout) | the realism formula: scene and action → appearance → location → composition → camera → light → materials → color and finish → mood → targeted exclusions | keyword stacks; contradicting lights; "flawless" |
| Persona | "UGC phone photo" or the chosen style → the character card word for word → in the pain place, mid-moment → looking into the camera (selfie / front POV) unless the scene needs otherwise → framing by shot and ratio → realism line → no text | model-like posing; stereotypes; a real person or lookalike |
| Phone shot / product shot | each input's job → device and how it's held or placed → fidelity line → key texts in quotes → backdrop → soft controlled reflections → screen front-facing, large | phone brand logos; fingers or glare over text; strong tilt |
| Edit | strong verb first ("Replace", "Change", "Remove") → what stays exactly (person, pose, framing, light, phone, text) → the one change, concrete → realism → no new text | re-describing the whole scene; two changes at once |
| Carousel card | the shared anchors word for word → this card's role and layout → its text | a different palette, type or persona per card |
| Illustration | the style described fully (line, fill, texture, palette, character proportions) → the scene → layout and text | naming a living artist as the only style cue; known characters |

**Prompt length:** a photo 60–150 words; a full static ad with layout and texts 100–220 words. Over ~250 words, later details get lost: cut adjectives before cutting layout or text. Non-negotiables (identity, the screen, the exact texts) early.

**The 6 rules that matter most here:** (1) one promise, one focal point; (2) the layout map with zones and exact texts, in the prompt; (3) every text in quotes, and "the only text in the image is…"; (4) logo, icon, badges and UI only from uploads, exactly as supplied; (5) realism through observable photographic signs and one coherent light, on Nano Banana Pro; (6) check every letter and every screen with the user before anything is built on the image.

**Pattern: static ad, photo-real with UI (Nano Banana Pro, 4:5).**

> Static app ad, vertical 4:5, UGC phone-photo style. [Image1] is Mia: her face, curly hair in a loose bun, grey hoodie. [Image2] is the app screen. [Image3] is the app icon. Mia, 21, sits cross-legged on her bed in the evening, holding a modern smartphone toward the camera, screen facing us almost straight on, her thumb at the lower edge away from any text. The phone screen displays [Image2] exactly as supplied: preserve the layout, typography, icons, colors and every word and number; visible on screen: "Today's check-in", "20 sec", "Start". Shot on a 24mm phone camera, deep focus, warm bedside lamp from the right, cool phone light on her face, natural skin texture, visible pores, rumpled grey duvet, a half-eaten instant-noodle cup and two unopened envelopes on the bed. Layout from top to bottom: top 22%, on the dark wall: headline "Day 20. Money's gone." in a heavy white sans-serif, very large, left-aligned · middle: Mia and the phone · bottom 15%: a short bold line "Try it this week →" in lime #C6F432, centered, and the app icon [Image3] small in the bottom right corner, exactly as supplied. The only text in the image is the headline, the CTA line and the phone screen. Avoid: a drawn button, beauty filter, studio lighting, extra text, other logos, warped fingers.

**Pattern: realistic portrait, no layout (Nano Banana Pro).**

> Photorealistic environmental portrait of an adult man in a simple off-white shirt, seated near a window in a lived-in apartment, a candid pause between moments, relaxed shoulders and a natural expression. Eye-level camera, medium close-up, 50mm lens perspective. Soft side daylight with a gentle shadow transition and subtle reflected fill from the room. Realistic skin texture, slight under-eye detail, individual hair strands, natural cotton weave and believable folds. Neutral warm-gray palette, understated documentary feel, authentic photographic tonality. Avoid beauty-filter skin, exaggerated bokeh and artificial symmetry.

**Pattern: edit, one change (Nano Banana Pro).**

> Change only the light. [Image1] is the approved ad: keep the woman, her face, pose, the phone and its screen, the framing, the headline "Day 20. Money's gone." and the CTA line "Try it this week →" exactly. New light: late afternoon daylight through half-closed blinds from the left, soft stripes across the duvet, the lamp off. Natural skin texture. No new text.

## Consistency across a series

- **Anchors** written once in the concept card and repeated word for word in every prompt of the series: persona (age, face, hair, skin, outfit), place (room, time, light direction and color), style (production type, palette hex, grading, lens feel), type (headline font style, color, position), device (generic modern phone, case color).
- **Images over words:** the persona, the product shot and any style sample are connected as references to every image that needs them. State each reference's job; an unassigned reference leaks its light or framing.
- One model for the whole series (Pro); one ratio per set; the same resolution.
- In a carousel or A/B set, change only what the test changes; list what's held constant (Lyra's Ad Variation rule).
- Details: `persona.md`.

## Common mistakes (this skill)
| Mistake | Prevention |
|---|---|
| Two promises or two heroes in one static | One promise, one focal point; the second idea is a second ad |
| Layout left to the model | Layout map with zones, shares and exact texts in the prompt |
| Text garbled, extra words, fake signs | Quotes, few words, "the only text is…"; check every letter; clean zone after two fails |
| Generated logo, icon, store badge or rating | Uploads only, exactly as supplied; real numbers or none |
| UI redrawn or "improved" | Screenshot connected, fidelity line, key texts in quotes, word-by-word check (`app-ui.md`) |
| Plastic skin, glossy everything, stock look | Realism section; phone-real for native ads; no "flawless, 8K, masterpiece" |
| Portrait bokeh on a "phone photo" | Phone-real = deep focus, sharp background |
| Light that doesn't match (face lit from the left, shadows to the left) | One named source; shadows and reflections follow it |
| Text over a face, hands or the screen | Clean zones in the layout map; contrast band if needed |
| A crop for another ratio cuts the headline | Recompose for the new ratio; check safe zones |
| Image Translation on an ad with UI | Localized screenshots + text written in that language |
| Persona changes between carousel cards | Persona node connected as reference to every card; same anchors |
| Draft model's result judged as final realism | Realism and text judged only on Pro |
| "Like the reference" in a prompt | Describe the layout and style in words; references only with a stated job |
| Transparent background asked on Pro | GPT Image 2 with `background: transparent` |

## Quality gates
After each intermediate stage Claude sends the stage checklist (the final images are checked by `lyra-result-check`) and asks the user what they like and what they don't (`de-slop.md` has the full slop list):
- **Stage 0 (concept, Claude checks before sending):** one promise and one focal point per ad? Layout map with zones and every text word for word? Text short (headline ≤ 8 words, ≤ 3 blocks)? Claims, numbers, offer traced to the Brand Kit? Real screens only, logo from the upload? Style and model stated with why? Safe zones for the ratio?
- **Stage 1 (persona, product, phone shot):** looks like a real person photographed (skin, hair, hands)? Place lived-in? Screen identical to the screenshot, word by word? Style right?
- **Stage 2 (ads):** at phone size (shrink it or look from a distance), does it read in half a second: what it is, for whom, what to do? Every letter and number right, nothing extra? Light, shadows and reflections coherent? Hands, fingers, phone natural? Logo exact and small? Text clear of faces and the screen, inside the safe zone? One CTA? On brand?
- **Stage 3 (sizes, languages, variants):** nothing cropped, headline and CTA inside safe zones, text re-checked in every language, the intended difference visible between variants, files named.
Pass = the user is happy with every point that applies. Fix only what fails, within the agreed budget, with its credits.

## Truth and disclosure
- No invented claims, numbers, ratings, awards, pricing, user counts, reviews or results. A claim may appear only if it is in the inputs (Brand Kit or the user): "clinically tested" in the kit can be used; not in the kit, it can't. Testimonial cards only with real reviews from the Brand Kit, attributed as reviews.
- **Brand safety** (Lyra's System Preamble): nothing that could damage the advertiser's reputation; no profanity, no political statements, no unsubstantiated health claims, no competitor disparagement (an old way vs app comparison never names or mocks a competitor). The Brand Kit's **forbidden claims are enforced absolutely**: they never appear in a headline, a subline, a chat bubble or a visual; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.
- An AI person is a creative scene, never a real customer, a verified user or a real expert; no credentials the persona doesn't have (white coat, "Dr."). No body before/after for health or weight-loss apps.
- No real people, celebrities, creators or lookalikes; no known characters, mascots or memes the user doesn't own; no third-party logos or brand marks on clothes, phones, cars or shelves; no copies of iOS, WhatsApp, Instagram or system UI (stylised bubbles and cards only).
- Platforms label AI content: tell the user once, in the final report, to turn on the AI label where the platform asks for it for photorealistic synthetic people. Not legal advice; they check current platform rules.

## Deliverable and naming
1. A "Concept card" text node per concept (or one for the set).
2. Uploads, persona / product / phone shots, the ads, sizes and languages, each labelled.
3. Names by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`): `Coinly_StudentsBrokeBy20th_PainPOV_Static_H1_4x5_EN_v1`; a carousel card `…_Carousel-Card3_H1_4x5_EN_v1`.

## After the test
Statics fatigue fast at scale (often 7–14 days): plan refreshes. Read a test by the goal's cost per result (trial, payer), not CTR alone; give it enough conversions before calling a winner. Then offer: variants of the winner one variable at a time (the headline, the visual hook, the person, the proof), other sizes (recomposed), languages, an audience version (`lyra-audience-variations`), new angles (`lyra-ad-concept-multiplier`), or an animated version of the winner (the image as first frame).
