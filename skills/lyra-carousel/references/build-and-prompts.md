# Building it in Lyra, run order, prompt rules

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-static-image-generation/references/models.md`.

| If the carousel has | Graph | Models |
|---|---|---|
| **A person across the cards (default story)** | Story Bible (note) · Carousel script → Text Split → Card 1 … N · personas A and B first (two different people, `../lyra-static-image-generation/references/persona.md`; the user picks) connected as reference to every card with the person · card 1 run and approved first, then connected to cards 2 to N as a style reference | nano-banana-pro |
| No person (typographic, product, illustrated) | the same, without the persona; card 1 is the style anchor for the others | nano-banana-pro (Ideogram 3.0 Quality as a test for type-only cards that keep failing) |
| The client's own style references (their ads, photos, design system) | upload them (`list_uploads` first) → connect as a style reference to every card, job stated first; palette and type from them written into the anchors | nano-banana-pro |
| Real app screens (steps, features, proof) | one screenshot upload per screen card, connected only to its card; the screen "exactly as supplied" + key texts in the card; a separate phone-shot node when a screen keeps failing (`../lyra-static-image-generation/references/app-ui.md`) | nano-banana-pro, 4K for screen cards |
| Showcase (independent cards) | the same graph; the visual system (palette, type, grid) as anchors, people and scenes may differ; no style reference from card 1 when the scenes must differ | nano-banana-pro |
| A continuous scene across cards (panorama) | **option 1 (safer):** a repeating band or object at the same height on every card, so the cards line up when swiped · **option 2:** one wide image (21:9) of the whole scene, cut into cards by the user's designer in Figma (Claude can't open Lyra results to cut them) · **option 3 (risky):** each next card with the previous card connected as reference, "continue the scene from the right edge of [Image2]"; check the seams | nano-banana-pro |
| The user's own text (article, script, reviews) | Claude restructures it into a carousel script → Text Split → cards | nano-banana-pro |
| A competitor's carousel as the reference | `lyra-copy-competitor-static` teardown (one JSON per card, card list) → the arc and roles kept, our story and look → this skill's build | nano-banana-pro |
| 9:16 for Stories / TikTok | a separate set at 9:16, **recomposed** card by card (keep top ~14% and bottom ~20% free), never cropped from 4:5 | nano-banana-pro (or `lyra-image-resize` for simple layouts) |
| Many directions / tight budget | drafts of card 1 only on nano-banana-2 at 1K, count 2 to 3 → the user picks the direction → the full set on Pro | nano-banana-2 → nano-banana-pro |
| A video version of the carousel | the approved cards as keyframes, the same script split into scenes → `lyra-video-ad-generation` (people) or `lyra-ui-motion-video` (UI-led) | seedance-2.5 / 2.0 |

**Plan example** (`lyra-workflow-steps` Step 2 table, Pawly, POV time arc, 5 cards):

| # | Node label | Node · model · key settings | Inputs (role) | Stage |
|---|---|---|---|---|
| 1 | Concept card + card list | user text (note) | — | — |
| 2 | Story Bible | user text (note) | — | — |
| 3 | Carousel script (5 cards) | user text | — | — |
| 4 | Text Split · 5 parts | text · text_split · openai/gpt-5-structured | 3 | 1 |
| 5 | Personas A and B: Mia / Dana | image · nano-banana-pro · 4:5 · 2K · two nodes, count 1 each | — | 1 |
| 6 | Screenshot: ear check | upload image | — | 1 |
| 7 | Card 1: hook · 7:40 scratching · 4:5 | image · nano-banana-pro · 4:5 · 2K · count 2 | 4 (part 1), 5 (person) | 2 |
| 8 | Card 2: pain · forum tabs · 4:5 | image · nano-banana-pro · 4:5 · 2K | 4 (part 2), 5, 7 (style) | 3 |
| 9 | Card 3: fix · ear check · 4:5 | image · nano-banana-pro · 4:5 · 4K | 4 (part 3), 5, 7, 6 (screen) | 3 |
| 10 | Card 4: result · evening · 4:5 | image · nano-banana-pro · 4:5 · 2K | 4 (part 4), 5, 7 | 3 |
| 11 | Card 5: CTA · 4:5 | image · nano-banana-pro · 4:5 · 4K | 4 (part 5), 5, 7, 6 | 3 |

Stages for a carousel: **1** = sources (split, persona, uploads) · **2** = card 1, the anchor · **3** = cards 2 to N · **4** = sizes, languages, variants.

**Canvas layout.** Section "Story" (concept card, Story Bible, Carousel script, Text Split) → Section "Sources" (persona, uploads next to the cards they feed) → Section "Cards" with the cards **in one row, left to right in card order**, so the user reads the carousel on the canvas like the feed shows it (sizes and languages each in their own variation). Labels: "Card 3: fix · ear check · 4:5", never "Image 3".

## Run options (carousel)

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option:

| Option | Runs | Results | Credits | Time |
|---|---|---|---|---|
| **A. Anchor first (recommended)** | Text Split + personas A and B + card 1 (count 2) | the parts, 2 personas, 2 hook cards: the user picks the person and the look | {x} | ~1 to 2 min |
| B. Whole set | split → persona → all cards (count 1) | N cards | {x} | ~3 to 5 min |
| C. Drafts of card 1 | card 1 on nano-banana-2, 1K, count 3 | 3 directions for the hook card | {x} | ~30 s |

- Recommend A: the person and the look of card 1 decide the whole set; spending on cards 2 to N before they are right wastes credits.
- After A, the next pick is "cards 2 to N", with its credits, once the user has selected the persona and card 1 in Lyra (the references use the selected result).
- B has no pause to pick: keep count 1 everywhere; the style reference then comes from card 1's only result.

---

## Prompt rules (carousel)

| Node | Write | Avoid |
|---|---|---|
| Concept card (text) | the base concept card for the set + arc, story or showcase, N, the card list, the swipe test, primary text and per-card headlines | prompts meant for the model |
| Story Bible (text, note) | narrator and voice, character card, world and time arc, camera and light, palette (hex), type, layout grid, continuity devices, device | anything only in words that must be identical in images (that's what the persona and style references are for) |
| Carousel script (text → split) | N complete card prompts separated by `---`, anchors word for word in each, one paragraph per card | a title, an intro, notes, `##` headings, `---` inside a card, "same as card 1", references to the chat |
| Text Split | its own model and system prompt; the target count N in its own field, when the node has one | rewriting its rules; the count written inside the script |
| Card (image) | format line "carousel card k of N" → each reference's job → anchors word for word → this card's moment and allowed changes → layout top to bottom with every text in quotes → screen exactly as supplied → "The only text in the image is …" → "Avoid …" | a different palette, type, grid or narrator; "like the previous card"; more than one idea; a CTA button before the last card (unless showcase) |
| Persona (image) | persona rules (`../lyra-static-image-generation/references/persona.md`), in the story's world, no text | a model look, a real person or lookalike |
| Edit of one card | base edit pattern: verb first, keep list, one change | regenerating the whole set for one card's fix |

**The 6 rules that matter most here:** (1) card 1 works alone and opens a loop; (2) one idea per card, the last card closes with one CTA; (3) the Story Bible's anchors word for word in every card, and the persona (and card 1) connected as references; (4) the script is cards only, separated by `---`, each a complete prompt; (5) the same layout grid and type on every card, the arrow and the grid as continuity (no counter: the platform shows dots); (6) every letter and every screen checked with the user, card by card, before anything is built on them.
