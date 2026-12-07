# The source, the placements, the inventory, the Resize sheet

## Step 1 additions: the source, the placements, the inventory

1. **The source images.** `get_workflow` on the user's workflow (or `list_uploads` for an uploaded file): which image nodes, which selected result, the concept card and the original prompt (they hold the exact texts, the layout map and the references used: persona, screenshot, logo uploads). An image from outside Lyra → `create_upload` + `attach_upload`; if the user attaches it in the chat, Claude also looks at it to make the inventory.
2. **The element inventory.** For each image, every element in reading order: what it is (hero person, phone and screen, product, headline, subline, CTA, logo, offer badge, counter, background), its zone and share of the frame (measured in pixels when Claude has the file: top and bottom of each block divided by the height, left and right by the width), its exact text, and its **priority** (1 = the primary element). Write it into the Resize sheet. Text Claude can't read → ask; never guess.
3. **The placements, not only the ratios.** Ask where the ad runs (Meta Feed, Stories, Reels, TikTok, Google App, link ads, banners) and derive the ratios and safe zones from the Placements table. If the user gives ratios, use them and say which safe zone each will follow (one 9:16 for Stories only, or for Reels too?).
4. **The Brand Kit** (`lyra-brand-kit`) only for checks: the logo file, the colors, forbidden claims. A resize adds no text and no claim, so nothing new is written from the kit; the kit is how Claude spots an element that came out wrong.
5. **Ask only what's needed**, in one message: the placements (or ratios), which images, whether 1.91:1 or banners are needed (they need a designer trim), the screenshot and logo files if the image shows them and they aren't in the workflow, the user's designer (for Route D), and the model as a multiple-choice question (`lyra-workflow-steps` Step 1 form): **Nano Banana Pro 2K (recommended)**, the best realism and text, ≈ 23 credits per ratio · **Nano Banana 2.1**, cheaper and faster, faces and small text weaker, Pro kept for images with a person or a screen · your own answer.

**Defaults (state, don't ask):** the full Meta set (the master + 9:16 + 1:1) · every element kept, texts identical · a 9:16 that follows the Reels zones, so it serves Stories and Reels · route per image and ratio by the rules above · Nano Banana Pro at 2K for every route, the Image Resize node included (4K for small text, a readable screen or a close face); Nano Banana 2.1 only for the strips 1:4, 1:8, 4:1, 8:1 · count 1 per ratio · each ratio in its own Lyra variation, the main variation keeps only the master · languages before sizes · the approved source never edited or overwritten.

**Recommended first run:** A. Pilot ratio (`references/build-and-prompts.md` → Run options).

## Step 2 addition: the Resize sheet

The concept the user approves. A user text node "Resize sheet" (a note for the user; it feeds nothing), and the same in the chat:

**1. Per image and ratio: placement, move, route and why**, one line each: "C1 hero static · 9:16 (Stories + Reels) · add height · B (person + phone screen)", "C1 · 1:1 · small step · A", "C1 · 16:9 for 1.91:1 · flip · B, top and bottom 4% clear for the trim".

**2. The element inventory**, one row per element:

| Image · element | Priority | Source zone (share) | Exact text | Notes |
|---|---|---|---|---|
| C1 · Mia + phone with the check-in screen | 1 | middle, 22 → 82% of height | screen: "Today's check-in", "20 sec", "Start" | screen identical to screenshot 2 |
| C1 · headline | 2 | top, 0 → 22% | "Day 20. Money's gone." | heavy white sans, left-aligned, 2 lines |
| C1 · CTA line | 3 | bottom, 85 → 95% | "Try it this week →" | lime #C6F432, bold |
| C1 · app icon | 4 | bottom-right corner | — | icon.png, small |
| C1 · background | — | full frame | — | bedroom in the evening, lamp from the right, grey duvet, noodle cup |

**3. The layout plan per ratio**, zones top to bottom (or left to right) with shares, where each element goes, what is extended, the safe zone it follows:

> C1 · 9:16 (Stories + Reels): extend the bedroom above (dark wall) and below (duvet) · 0 → 14%: dark wall, nothing · 15 → 28%: headline, same size feel, left-aligned · 28 → 64%: Mia and the phone, screen front-facing · 64 → 70%: CTA line, centered · 70 → 72%: app icon small, centered · 72 → 100%: duvet and noodle cup, no key content
> C1 · 1:1: tighten · 5 → 20%: headline · 20 → 80%: Mia and the phone, the room extended a little at the sides · 82 → 93%: CTA line centered · app icon bottom-right inside the 5% margin
> C1 · 16:9 (trimmed to 1.91:1): two columns, top and bottom 4% clear · left 8 → 45% of the width: headline (top), CTA line under it, app icon small at the bottom of the column · right 45 → 95%: Mia and the phone on the right third · the dark wall extended to the left

**4. The fit check:** every text keeps its size feel; a line break may move (written in the sheet: "Day 20. / Money's gone." → one line in 16:9); words never change. A block that can't fit at a readable size in a ratio → re-plan the zone, or ask the user (Extreme strips), never shrink it below readable. Changing the words is not a resize: it's a variant or a translation, and needs the user's yes.

**5. The plan table** (`lyra-workflow-steps` Step 2) and the credits, in the one approval question (`lyra-workflow-steps` Step 6).
