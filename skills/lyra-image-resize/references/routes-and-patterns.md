# The four routes and the layout patterns by move

## The build: four routes

Every image × ratio goes one of four ways. The **route is picked per image and per ratio** in the plan (Best way to build it), and the user sees why.

| Route | What it is | Control over layout | Best for | Weak at |
|---|---|---|---|---|
| **A. Image Resize node** | Lyra's own node (action `image_resize`), set to **Nano Banana Pro** (Lyra's preset for the node is Nano Banana 2.1: use it only for the strips Pro does not have): the source connected, a list of ratios, one output per ratio; it follows the 8 rules above by itself | **medium**: it plans the layout itself; the instruction (when reachable) gives it the plan per ratio | small steps and "add height" moves on simple layouts with calm backgrounds and text far from the edges; many ratios at once; extreme strips on Nano Banana 2.1 (the only route with 4:1, 8:1, 1:4, 1:8) | orientation flips with several text blocks; a phone screen that must stay word-for-word exact; precise placement |
| **B. Pro recompose** | a Nano Banana Pro Image Generation node, the approved source connected as [Image1], the **target ratio set in the node**, prompt "Recompose [Image1] for …" with the keep list, the layout plan and every text in quotes; the screenshot and logo uploads connected again when they're on the image | **full**: zone by zone | orientation flips, ads with a person (Pro realism holds), a phone with the real screen, the hero ad of the campaign, anything Route A got wrong | extreme strips (Pro has no 4:1 / 8:1); a layout so different that a rebuild is cleaner |
| **C. Rebuild from the concept card** | a new Pro node at the new ratio from the **original prompt** with only the layout part rewritten for that ratio; the same references connected (persona, screenshot, logo) + the approved image as a style reference with its job stated | full, plus a fresh composition | the source was built in this workflow (its prompt and references exist); a layout that changes completely (a 9:16 stack to 16:9 with three text blocks); carousel sets; when Routes A and B drift twice | costs a full generation; the scene is regenerated, so it is a close sibling of the source, not the same pixels (check against the source) |
| **D. Extension or crop for the designer** | either a **plain crop** outside Lyra (pixel-exact assets), or a Pro **canvas extension** ("Extend the canvas … keep the original image unchanged in the center") with the text then set by the user's designer in Figma | exact | pixel-exact assets (legal-approved, logo lockups); exact pixel sizes Lyra doesn't list (1.91:1 trim, 300×250, 320×50, store screenshots); text the model keeps changing; extreme strips that can't hold every element | needs a designer or a crop tool; outside Lyra |

**How to choose (defaults):**
- **Small step or add height, simple layout, no person in close-up, no readable screen** → A (with the instruction when reachable). Misses fixed with B for that ratio.
- **Orientation flip** (tall ↔ wide) **with two or more text blocks** → B. With one text block and a calm background → A first, B if it crowds the product or drops an element.
- **A realistic person, a face or hands large in the frame** → B (the recompose prompt holds the face, hands and pose exactly; the node plans the layout itself and may move or crop them).
- **A phone with the app's screen, or any UI** → B with the screenshot connected again as [Image2] "exactly as supplied" + its key texts, 4K when the screen must be read. Route A only when the screen is small and non-essential, and then checked word by word.
- **The logo on the image** → in B and C the logo upload is connected again as its own reference ("place the logo from [ImageN] exactly as supplied"); in A, check it; if it warps, B or a clean corner for the designer.
- **The source was made in this workflow and the new layout is a different arrangement** → C.
- **Extreme strip** (4:1, 8:1, 1:4, 1:8) → A, after the user has decided what goes into it (Extreme strips below); still crowded → D.
- **Pixel-exact asset, or a size Lyra doesn't list** → D (plain crop, or the nearest listed ratio + designer trim).
- **Two failed tries on one ratio** → change the route (A → B → C → D), never rerun unchanged.

---

## Layout patterns by move

The node's rule 2, made concrete. The Resize sheet writes one of these per ratio, with the shares of the frame.

**Small step (4:5 → 1:1, height −20%).** Keep the zone order; tighten the gaps; the hero shrinks a little or the background extends a little at the sides; the headline keeps its size feel (line breaks may change). 1:1 is center-weighted: the hero centered or on a gentle third, margins even on all sides.

**Add height (4:5 or 1:1 → 9:16).** Extend the background above and below (the same wall, sky, room, gradient). The headline moves into the top clean zone **just below** the top 14–15%; the hero sits in the middle; the CTA above the bottom 20% (above ~30–35% for Reels); the logo inside the safe zone, never in a UI band. The extra height goes to the hero and the background, not to bigger text.

**Remove height (9:16 → 4:5 or 1:1).** The elements come closer together; the extended areas of a 9:16 (sky, floor) are the first to go; nothing primary is cut. The CTA and the logo, often low in a 9:16, move up into the frame.

**Tall → wide (9:16 / 4:5 → 16:9 or 1.91:1).** Rebuild as two columns: the hero on one third (usually the right for left-to-right languages), the text column on the other side (headline on top, subline under it, CTA under the headline, logo small at the bottom of the column). Extend the background sideways. Keep the top and bottom ~4% free when the 16:9 will be trimmed to 1.91:1. The hero never shrinks to a thumbnail to make room: if it doesn't fit, the text gets fewer lines, not a smaller hero.

**Wide → tall (16:9 / 1.91:1 → 4:5 or 9:16).** Stack: headline on top, hero in the middle with more vertical space, CTA below; text that sat beside the product moves above or below it. Extend the background above and below.

**Extreme strips (4:1, 8:1 banners; 1:4, 1:8 skyscrapers).** One row (or one column): the hero (often cropped to its key part: a face, the phone, the product), the headline, the CTA, the logo. Rule 1 says nothing is dropped, but a 728×90 can't always carry a person, a phone, a three-line headline, a subline, a badge and a CTA. If the inventory doesn't fit at a readable size, **ask the user** which element may go (a user decision, never Claude's), or send the strip to the designer (Route D). Never shrink text below what reads at the banner's real size.

**People in any ratio.** Never cut through a face, hands, the phone or the product; head room above the person; a person moves as a whole (no stretching of the body to fill height). Adding height shows more of the body or the room, never a zoomed face.

**A phone with the screen.** The screen stays front-facing and large enough to read in every ratio (half the frame height or more when the screen is the proof); in a wide ratio the phone moves to a third, it doesn't shrink.

**RTL images** (Arabic, Hebrew, Farsi, Urdu, made by `lyra-image-translation`): the text column goes to the right in wide ratios, the hero to the left; never mirror the photo.

**Carousels.** Every card of a set in the same ratio, resized with the same plan (the same grid, the same zone shares), so the cards still line up; continuity elements (a band, a line crossing the card edge) checked across the edges; counter and arrow inside the new safe zones on every card.
