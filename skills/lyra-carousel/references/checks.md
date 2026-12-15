# Truth, naming, platform notes, mistakes, quality gates, after the test

## Truth and brand safety

The base skill's Truth and disclosure applies to every card. In addition:
- **Steps and features only as the app really works.** A step-by-step carousel shows the real order of the real screens; never a step the app doesn't have, never a screen redrawn.
- **The story is a creative scene.** Mia is an AI persona, never presented as a real user; a photo dump or a chat story never claims to be a real person's post or conversation.
- **Results and time claims** ("not an emergency, just a plan", "fluent in 30 days") only when they are an honest, ordinary description of the scene and don't read as a promised result, or when the Brand Kit approves the claim. When in doubt, move the line to a feeling ("finally calm") rather than a result.
- **Comparisons** (problem / solution stack, old way vs app) never name, show or mock a competitor; no competitor UI.
- The Brand Kit's **forbidden claims are enforced absolutely** on every card, in the primary text and in the per-card headlines.
- Remind the user once, in the final report, about the platform's AI label for photoreal synthetic people.

## Deliverable and naming

1. Section "Story": concept card with the card list, Story Bible, Carousel script, Text Split.
2. Sources: persona, uploads. Cards in one row, in order. Sizes and languages.
3. The ad copy for the media buyer: primary text, per-card headlines, the CTA button, "order locked" (story) or "auto-order allowed" (showcase).

Names by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`), with the arc and card after the format: `Pawly_WorriedDogOwners_POV_Carousel-Story-Card3_H1_4x5_EN_v1`. The whole set shares the name except `Card{n}`, so the media buyer uploads it as one carousel.

## Meta and TikTok setup notes (for the media buyer)

- Meta: 2 to 10 cards, all one ratio; 4:5 (1080×1350) or 1:1 (1080×1080) for Feed, 9:16 (1080×1920) for Stories with ~250 px clear at the top and bottom. Primary text truncates around 125 characters on Instagram, ~80 on Facebook; card headline ~40 characters; description ~18 to 30 characters (Facebook only). Keep key text inside the central 80%.
- **Story carousels: turn off "automatically show the best performing cards first"**, so the order stays. Showcase carousels can keep it on.
- The same CTA button on every card; vary the per-card headline so each card gives a reason.
- TikTok photo mode: up to 35 slides, 5 to 7 is the usual sweet spot, 9:16.
- Specs change: check Meta's and TikTok's current guides before export.

---

## Common mistakes (carousel)

| Mistake | Prevention |
|---|---|
| Card 1 tells the whole story, nobody swipes | Card 1 teases (question, steps, before, pain); the payoff comes later |
| Card 1 is a logo or a branded header | A real hook in the audience's words, with the `lyra-video-hooks` line checks |
| Two ideas on one card | One idea per card; the second idea is the next card |
| New information or a second offer on the last card | The last card closes the loop and asks for one action |
| Face, outfit or room changes between cards | Persona connected to every card; anchors word for word; card 1 as style reference |
| Palette, type or layout grid drift | The same anchor lines in every card; diff before building |
| Story Bible or a title placed in the script, the split shifts every card by one | Script = cards only; the Bible lives in its own note |
| `##` headings in the script, "Card 1" printed on the image | No headings; each card starts with its format line; "the only text is…" |
| A `---` inside a card, or a missing one | Count dividers = N − 1; one paragraph per card |
| Raw user text fed straight into the split | Restructure it into card prompts with anchors and layout first |
| Claims the split routing works before it was checked | Prompts also in each card node until the first build confirms it |
| A drawn CTA button on the cards, or a "1/5" counter that repeats the platform's dots | An arrow on cards 1 to N−1, no counter; the last card is the standard end card, no drawn button (Meta shows its own) |
| 4:5 cards cropped to 9:16 | Recompose each card for 9:16 |
| Steps or screens the app doesn't have | Real screens only, in the real order |
| Concept written before asking for the kit, screenshots and style | Ask first (Step 1), one message, wait for the answers |
| Colors guessed by eye or picked by Claude while the client sent images | Design sources in order; hex measured from the pixels; source written next to each color |
| A style chosen silently when nothing was sent | 2 to 3 options, the client picks |
| A competitor's or unknown image connected as a style reference | Only the client's own images feed generation; others are analysis only |
| Auto card ordering left on for a story | Tell the media buyer: order locked |
| Ten cards "because Meta allows it" | 3 to 5 for installs; every card must earn the next swipe |

## Quality gates (carousel)

Claude can't see the results, so after each stage it sends the stage checklist and asks the user what works and what doesn't.
- **Stage 0 (concept and script, Claude checks before sending and before building):** the client was asked for the Brand Kit, screenshots, style references and the story before the concept? Palette, type and style traced to a design source (client's images, screenshots, kit, or an option the client picked), hex measured from pixels? Only the client's own images connected as style references? Arc named, story or showcase decided, N justified? Card 1 standalone, teasing, ≤ 8 words, passes the hook line checks? One idea per card? The last card closes the loop, one CTA, no new info? Text budgets kept? Every claim, number, offer and screen traced to the Brand Kit or the user? Script: cards only, target N set on the split node if it has the field, N − 1 dividers, no headings, anchors identical (diff), each card a complete prompt ending with "The only text in the image is …"?
- **Stage 1 (split, persona, uploads):** the split returned exactly N parts? Each part starts with its format line "carousel card k of N" and is complete (nothing cut, nothing merged)? Persona: a real-looking person in the story's world? Screens identical to the screenshots?
- **Stage 2 (card 1):** stops the scroll at phone size? Makes you want card 2? Every letter right? The look is the one the whole set should have?
- **Stage 3 (cards 2 to N), seen side by side in one row:** same person, outfit, room (except the planned changes)? Same palette, type, grid and arrow on every card, no "1/5" counter? The story reads when swiping, one idea per card, the time arc visible? Every letter, number and screen right? The last card's CTA clear and inside the safe zone? Looks like one carousel at thumbnail size?
- **Stage 4 (sizes, languages, variants):** 9:16 recomposed, nothing cut; texts re-checked in every language; variants change only the intended card or layer; names with codes; AI label reminder given.

## After the test

Read the carousel by the goal's cost per result (trial, payer), not CTR alone, and by its card-level drop off when the platform shows it: a big drop after card 1 → the hook card; after card 2 → the proof is weak; people swipe to the end but don't install → the last card or the offer. Refresh by **replacing the weakest card** (often every 10 to 14 days), not the whole set. Then offer 2 to 4 next steps, each with what changes, what stays and its credits:
- **Hook card test:** 2 to 3 new card 1s, cards 2 to N held constant (only the first part of the script changes; rerun split and card 1).
- **Audience version:** the same story for another segment from the kit (`lyra-audience-variations`: persona, wardrobe, world; the one-story test).
- **New reason or angle:** the same arc with another reason to care, or the same concept told another way (`lyra-ad-concept-multiplier`).
- **Languages and sizes:** `lyra-image-translation` and `lyra-image-resize` per card (Image Translation only on cards without UI; cards with UI get the localized screenshots and texts written in that language).
- **Video version:** the cards as keyframes, the script split into scenes (`lyra-video-ad-generation`, `lyra-ui-motion-video`).

**Sizes and languages always go in their own Lyra variation**, one per size or language; the main variation keeps only the master. Other variants live next to the original in the same workflow (one row per version) or in a Lyra variation (`create_variation`, the original stays Main as the control). Save the arc, the card list and the result to the project, so the next carousel starts from what the team learned.
