# Truth, naming, setup notes, mistakes, quality gates, after the test

## Truth and brand safety

- The base skill's Truth and disclosure applies to every ratio. A resize **adds nothing**: no claim, number, badge, rating, offer or line that the source didn't carry, and never a "filler" text in the new space.
- The logo, the app icon, store badges and the UI come only from official files (the Brand Kit, or found on the store pages and the official site and confirmed), exactly as supplied; a badge is best added as a layer by the designer in a new ratio.
- **No improvement** means no retouch either: a person's skin, body or face is not smoothed, slimmed or "beautified" in any ratio.
- The Brand Kit's **forbidden claims are enforced absolutely**: if a model invented text in the extended area, it is removed, whatever it says.
- Remind the user once, in the final report, about the platform's AI label for photoreal synthetic people (every size carries it).

## Deliverable and naming

1. A "Resize sheet" note: routes per ratio, the inventory with priorities, the layout plans, the fit check.
2. **Each ratio in its own Lyra variation** (`create_variation` copied from the original, named by the ratio); the main variation keeps only the master, untouched. One image per source × ratio (× language).
3. For the media buyer: which images form one ad with an asset per placement, which ratio goes to which placement, which ones the designer trims (1.91:1, banners).

Names: the source's Ads Manager name (`lyra-ad-standard`) with only the ratio changed: `Coinly_StudentsBrokeBy20th_PainPOV_Static_H1_9x16_EN_v1`, `…_H1_1x1_EN_v1`; a 16:9 built for a link ad, after the trim: `…_H1_1.91x1_EN_v1`; banners by pixels: `…_H1_728x90_EN_v1`; another language changes only the language field (`…_H1_9x16_DE_v1`, as in `lyra-image-translation`). Node labels: "C1 · 9:16 · Stories + Reels".

## Meta and Google setup notes (for the media buyer)

- **Meta placement asset customization:** one ad with an image per placement group: 4:5 (or 1:1) for Feed, 9:16 for Stories and Reels, 1.91:1 for link placements. All versions share the message; only the frame changes. Check the current Ads Manager setup (it changes).
- **Meta's automatic creative enhancements** (cropping, image expansion and similar Advantage+ creative options) can re-crop or extend the images again: when the user delivers recomposed sizes per placement, check those options and turn off the ones that would change them.
- **Google App campaigns** assemble and may crop assets: give 1:1, 4:5 and 1.91:1, keep text short and central.
- TikTok: 9:16 only for In-Feed; check the safe zone against TikTok's overlay file.

---

## Common mistakes (resize)

| Mistake | Prevention |
|---|---|
| A crop or a centered copy instead of a recomposition | Layout plan per ratio; Route A or B, never a plain crop unless pixel-exact |
| Resize run before the layout per ratio was agreed | Resize sheet first; pilot ratio |
| An element dropped (logo, badge, CTA) in the new ratio | Inventory checklist in every check; nothing dropped without the user's yes |
| Text rewritten, shortened or restyled to fit | Words identical; only line breaks may move; re-plan the zone |
| Text shrunk until it's unreadable | Keep the size feel; fewer lines or a re-planned zone, never tiny text |
| Headline or CTA under the Stories / Reels / TikTok UI | Placement safe zones; Reels: CTA above the bottom ~30–35% |
| The hero shrunk to make room for text | Primary element gets the space first |
| A face, hands or the phone cut at the edge | People rules: never cut through them; breathing room |
| The extended area shows a new place, a second person, duplicated objects, a seam | "Continue the same background seamlessly"; check the edges; Route B |
| Colors, light or grading shifted; skin retouched; the image "improved" | Rule 8 in every prompt; check side by side with the source |
| The phone screen redrawn in the resize | Route B with the screenshot connected again, key texts in quotes, word-by-word check |
| The logo warped or redrawn | Logo upload connected again (B, C); a clean corner for the designer if it fails |
| `1.91:1` sent to the node | Only listed ratios; 16:9 with the trim margin, trimmed at export |
| A banner with everything shrunk to fit | Strip plan with the user's decision on what goes in; designer for the exact pixels |
| A Nano Banana 2.1 resize judged as the final realism of a person | Every ratio Pro lists runs on Pro; people and screens that the node moved: Pro recompose (Route B) |
| Sizes made before the language was checked | Languages first, approved, then sizes |
| Sizes left stale after the source was regenerated | Rerun them; say it in the report |
| One failed ratio fixed by rerunning the whole resize node | Route B for that ratio only |
| The approved image overwritten | Every ratio is a new node; the source untouched |
| Carousel cards resized with different plans | One plan for the whole set; check the cards side by side |

## Quality gates (resize)

Claude can't open Lyra result links, so after each stage it sends the checklist and asks the user what works and what doesn't. If the user downloads the results and sends them in the chat, Claude can also look at each one, compare it with the source element by element, and draw the placement's safe zones over it with a short script (PIL: semi-transparent bands at the zone percentages) to show what falls under the platform UI.
- **Stage 0 (Resize sheet, Claude checks before sending):** every element of every image in the inventory, with its priority and exact text? Placement and safe zone per ratio? Move and route per ratio, with the reason? Only listed ratios for Lyra, unlisted sizes with a trim plan? The primary element given the space first in every plan? No text changed? Extreme strips decided with the user? Screens and logo connected again in B and C?
- **Stage 1 (pilot ratio):** every element of the inventory present, nothing dropped, nothing added? Every word identical to the source, nothing new in the extended area? The same palette, light, grading, type style? The extension seamless (no seams, repeated patterns, duplicated objects, a second person)? The primary element still the most prominent? Headline, hero and CTA inside the placement's safe zone? Breathing room at every edge, nothing cut? Person natural, not retouched? Screen identical to the screenshot word by word? Logo exact?
- **Stage 2 (all ratios):** the same checks per ratio; the set side by side at thumbnail size reads as one ad; carousel cards line up?
- **Stage 3 (trims and delivery):** 1.91:1 and banners trimmed to exact pixels without cutting key content; export sizes per placement; names with ratios; the placement map handed to the media buyer; AI label reminder given?

Pass = every point that applies holds for every ratio. Fix only the failing ratio, with its credits.

## After the test

Read each placement by its own numbers (cost per result for the goal: install, trial, payer; enough results before calling it). A size that underperforms is a hypothesis: the frame (the hero too small in 9:16, the CTA too low), or the format itself (a recomposed 4:5 is not a native Stories ad; a winning static may need a 9:16-first concept, a UGC video or a carousel there). Save the Resize sheet's plans to the project: the next ad with the same layout resizes from the approved plans.
