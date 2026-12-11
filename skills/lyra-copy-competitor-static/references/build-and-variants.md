# Building it in Lyra, run order, variants, prompt rules

## Best way to build it

The format of the reference decides the build. The user's explicit choices override any row. Models and prices: `../lyra-static-image-generation/references/models.md`.

| If the reference is | Graph | Models |
|---|---|---|
| **Single static (default)** | Brand Kit assigned → uploads the static needs (logo, icon, screenshots) → one Image Generation node per concept (remake, adaptation), the reference's ratio, 2K (4K for small text, UI or a close face), count 2 → the user checks every letter | nano-banana-pro |
| A person in the pain moment (`person_*`) | persona node first when the person appears in several statics (A and B, two different people, `../lyra-static-image-generation/references/persona.md`; the user picks), the picked one connected as reference; otherwise the person described in the ad prompt | nano-banana-pro |
| The app's UI (`app_screen_demo`, `screenshot_UI`) | our screenshots uploaded → the screen "exactly as supplied" in the prompt + key texts; a separate phone-shot node when the screen is the hero (`../lyra-static-image-generation/references/app-ui.md`, `lyra-ui-motion-video`) | nano-banana-pro |
| A chat, a comment, a social post (`text_message_chat`, `social_post_embed`) | stylised generic bubbles or post frame, our texts in quotes; never a copy of iOS, WhatsApp, Instagram or system UI; a fictional chat never presented as real | nano-banana-pro |
| A review card, a rating, a user count (`review_quote_card`, social proof) | only a real review, rating or number from the Brand Kit, attributed; none → the slot becomes a demo or a result from a real screen | nano-banana-pro |
| A mascot (`character_mascot`) | the kit's own mascot uploaded as reference; no mascot → a persona, an object or an original spot illustration; never a lookalike of theirs | nano-banana-pro |
| Illustration or 3D (`illustration_*`, `AI_art_stylized`) | the same style family, described fully in words, in our palette; Flux 2 or Wan 2.7 Pro only as a second look to compare | nano-banana-pro |
| Type-only or text-heavy (`text_only`, `infographic_data`) | Pro first; a block that keeps failing → Ideogram 3.0 Quality test, or a clean zone for the designer | nano-banana-pro · ideogram-v3-quality |
| A meme format (`meme_template`) | only an original or free format (a lo-fi caption over our own scene); never a copyrighted meme image or a known meme character | nano-banana-pro |
| **Carousel** | one node per card, the shared anchors (palette, type, persona, background, frame) word for word in every prompt; persona or style reference shared; card 1 = hook, last card = CTA | nano-banana-pro |
| Several references | pattern sheet → one concept per picked direction (usually the shared mechanism in mode B, plus a mode A of the strongest) | nano-banana-pro |
| A key frame of a competitor video | the frame analysed (Step 1a) → our static built like a single static, headline and CTA added in clean zones | nano-banana-pro |
| Many directions, tight budget | drafts on nano-banana-2 at 1K, count 2 to 3 → the user picks → winners rerun on Pro (base row) | nano-banana-2 → nano-banana-pro |

**Plan example** (`lyra-workflow-steps` Step 2 table, the Parla example, both modes):

| # | Node label | Node · model · key settings | Inputs (role) | Stage |
|---|---|---|---|---|
| 1 | Ref R1: chat fasting static (analysis only) | upload image | — | — |
| 2 | Reference teardown | user text | — | — |
| 3 | Transfer map (Brand Kit sheet, texts, side by side) | user text | — | — |
| 4 | Concept cards C1 remake, C2 adapt | user text | — | — |
| 5 | Screenshot: drill | upload image | — | 1 |
| 6 | Ad C1: remake · chat speaking drill · 4:5 | image · google/nano-banana-pro · 4:5 · 2K · count 2 | 5 (screen texts) | 2 |
| 7 | Ad C2: adapt · Leo train chat · 4:5 | image · google/nano-banana-pro · 4:5 · 2K · count 2 | — | 2 |
| 8 | C1 · 9:16 + 1:1 (after approval) | image resize · google/nano-banana-2 | 6 | 3 |

Node 1 is connected to nothing; nodes 2 to 4 are notes for the user and feed nothing.

**The reference in the workflow.** The competitor's image is uploaded into Section "Reference" for the record and analysis (and for Path 1), labelled "Ref R1: chat fasting static (analysis only)", and **never connected to an image generation node**. A competitor image as a generation reference leaks their mascot, palette, type and text into ours; the layout comes from our layout map in words (and, if needed, from a neutral wireframe).

**Layout.** Section "Reference" (uploaded reference, Creative Analysis node if any, "Reference teardown", "Pattern sheet", "Transfer map" notes; nothing here feeds generation) → then the base layout: Sources (concept cards, uploads) → Persona / product → Ads → Sizes and languages. Labels: "Ad C1: remake · chat speaking drill · 4:5", "Ad C2: adapt · Leo train chat · 4:5", "Card 2: drill screen · 4:5".

## Run options (copy)

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option. The analysis comes first and on its own: **Path 2** costs no credits · **Path 1** costs what the Creative Analysis node shows next to Run (say it before running). Then: **A. Finals first (recommended):** every concept on Nano Banana Pro, count 2 · **B. Drafts first:** Nano Banana 2, 1K, count 2 to 3, winners rerun on Pro · **C. Everything:** ads → sizes → languages (count 1, no pause to pick). Remake and adaptation together: the same options, both concepts.

---

## After the copy: variants

The user asked for variants right away, so when the first results are approved, offer 2 to 4 next steps in one message, each with what it changes, what stays, which skill builds it and its credits. Change **one variable per variant** and list what is held constant (Lyra's Ad Variation rule), so each variant is a clean test:

| Variant | What changes | How it's built |
|---|---|---|
| **Headline** | the headline (another wording on the same pain: question → statement → a stat from the kit) | an edit node on the approved static: "Change only the headline to '…'; keep everything else exactly"; or a new node with the same prompt and only the headline replaced |
| **Persona or world** | the person, their wardrobe, the room, a prop, the time of day, for another segment from the kit | the edit patterns of the base skill (Reference F: person swap, world swap), the layers and the one-story test of `lyra-audience-variations` |
| **Subject or production level** | mascot ↔ persona ↔ real screen; vector ↔ phone-real photo | a new node (a new concept), same layout map |
| **Remake ↔ adaptation** | the other mode on the same teardown | a new node |
| **Sizes** | 9:16, 1:1, 4:5 | `lyra-image-resize`: Image Resize for simple layouts, a Pro recompose node when text or the hero must move (recompose, don't crop) |
| **Languages** | the texts in another language | `lyra-image-translation`: Image Translation for statics without UI; with UI → the localized app's screenshots + texts written in that language, a new Pro node |
| **New angle or reason** | another way to tell the same concept, or another reason to care in the same layout | `lyra-ad-concept-multiplier` |
| **Animated version** | the static becomes the first frame of a short video | `lyra-ui-motion-video` (UI-led) or `lyra-video-ad-generation` |

**Sizes and languages always go in their own Lyra variation**, one per size or language (`create_variation` copied from the original); the main variation keeps only the master. Other variants of an approved static live in the same workflow (one node per variant, next to the original, labelled with its code) or, for a whole new version of the canvas, in a Lyra variation (the original stays Main as the control). Never overwrite the approved static.

---

## Prompt rules (copy static)

| Node | Write | Avoid |
|---|---|---|
| Reference teardown (text) | layer 1: one JSON object by Reference L (per card for a carousel); layer 2: the production breakdown with the measured layout map; facts only, gaps marked "not readable" / "not visible" | guesses; enum values not in the schema; paraphrased claims; long praise of the ad |
| Pattern sheet (text) | shared fields across references, what varies, which runs longest, the mechanism in one line | elements stitched from several competitors |
| Transfer map (text) | Brand Kit sheet; one row per zone and element: reference → ours → keep / translate / drop → why; the new texts with word counts; the side by side | their lines copied in as "ours"; their claims, numbers or offer |
| Concept card (text) | as the base skill, plus mode, reference code and Brand Kit | prompts meant for the model |
| Static ad (image) | the base static ad prompt, with the layout from our map, zone shares and every text in quotes; inputs with stated jobs; "The only text in the image is …" | "like the reference"; their name, mascot, lines, palette, typeface; a competitor image connected; generated logos, badges, UI |
| Carousel card (image) | the shared anchors word for word → this card's role and zones → its text | a different palette, type or persona per card |
| Edit for a variant (image) | verb first, keep list, one change (`../lyra-static-image-generation/references/edits.md`) | two changes at once; re-describing the whole static |
| Layout wireframe (upload) | grey boxes at the measured shares, neutral labels, its job stated first in the prompt | any color, shape or text from the competitor's image |

Every prompt is self-contained (base rule): describe the static itself, never "like the reference".
