# The carousel brief, design sources, the concept

## Step 1 additions: the carousel brief

**Ask first, build later.** Before any concept, Claude asks the client everything only they can give, in one message, and waits for the answers. Nothing about the look is decided before this. Ask for:
1. **The app:** name, store link, what it does, who it's for (or the Brand Kit, which covers it).
2. **The Brand Kit:** which kit (or `list_brand_kits` and confirm the one in the workspace), or the brand basics if there is none: colors (hex), fonts, tone, logo, icon.
3. **App screenshots:** the screens the carousel may show, current version, full resolution (screenshots; a frame of the user's screen recording works too).
4. **Style and design references:** images the client wants it to look like: their own past ads, brand photos, a mood board, a design system, a carousel they like. And in words: what style they want (photo, illustration, typographic, UGC, premium), and what they don't want.
5. **The story or the idea**, if they have one (or their text to turn into cards).
6. **Where it runs:** Meta Feed · Stories · TikTok photo mode; the language.

If the client answers only part of it, ask once more only for what's still missing; never re-ask what they said.

### Design sources: where the look and the colors come from

The look of the carousel (palette, type, style, graphic elements) is taken from what the client gives, in this order:

| Order | Source | What we take from it |
|---|---|---|
| 1 | **The client's words in this chat** | any explicit choice (a color, a style, "no illustrations") wins over everything below |
| 2 | **Reference images the client sent** (their own ads, brand photos, mood board, design system) | style, palette, type feel, composition, graphic elements, polish level |
| 3 | **The app's screenshots** | the app's real palette, type style, corner radius, icon and button style, so the cards match the app people will open |
| 4 | **The Brand Kit** | hex colors, fonts, tone, logo, icon; also fills everything the images don't show |
| 5 | **Nothing sent** | Claude proposes **2 to 3 style and palette options** that fit the audience and the category, one recommended; the client picks; never decided silently |

**How to read the images.**
- Claude looks at every reference and screenshot itself (attached in the chat or staged from a connected folder). Files that exist only inside Lyra can't be seen by Claude: ask the client to also send them in the chat, or work from the Brand Kit for that part.
- **Colors as hex from the pixels**, not by eye: a short script (downscale, k-means with 3 to 5 clusters, sort by pixel count, drop near duplicates), 2 to 4 colors with their role (background, text, accent, CTA).
- **Type:** describe the style (heavy geometric sans, rounded, serif, handwritten), weight, case; the font name only from the Brand Kit.
- **Style:** name it in the base skill's words (phone-real, lifestyle, typographic, flat vector, 3D…) and write what makes it that style.
- Write the result into the Story Bible (palette, type, style, layout grid) with its source next to each line ("orange #F28C28, source: Brand Kit; card background #FFF8EE, source: screenshot 2").

**Conflicts.** The images and the Brand Kit disagree (the app's UI is blue, the kit's main color is violet) → say it in one line and ask which wins. Default if the client doesn't care: brand colors from the kit for backgrounds, type and CTA; the screens exactly as they are.

**Whose images can feed generation.** The client's own images (their ads, their photos, their design system) may be connected to the card nodes as a **style reference with its job stated** ("[Image4] is a style reference only: copy its palette, light, type feel and grain; not its people, objects or text"). A competitor's or a third-party image is **analysis only**: never connected to generation (see `lyra-copy-competitor-static`). Unknown source → treat it as third-party and ask.

**Defaults (state, don't ask; only what the client didn't answer):** a **story carousel** · **5 cards** (3 when the idea is simple) · **4:5** (1080×1350) for Meta Feed, the same ratio on every card; **9:16** (1080×1920) for Stories and TikTok photo mode; 1:1 only when asked · English · style and palette from the design sources above (phone-real photo only when nothing points elsewhere and the client picked it from the options) · **Nano Banana Pro**, 2K (4K for a card with a readable screen or small text) · count 1 per card (2 for card 1 and the persona) · one persona connected to every card with the person · card 1 approved first, then connected as a style reference to the other cards · split driven when a Text Split node is available, direct otherwise · progress no "1/5" counter on the image (the platform shows dots), an arrow on cards 1 to N−1, CTA only on the last card.

**Recommended first run:** A. Anchor first (`references/build-and-prompts.md` → Run options).

## Step 2 addition: the carousel concept

Part of the concept the user approves, readable in a minute:
1. **Concept card** (base format) for the whole set: hypothesis in one line (why this story should work for this audience), the arc, story or showcase, N, ratio, style, palette.
2. **Story Bible** in short: narrator and voice, character card, world and time arc, camera and light, palette, type, layout grid, continuity devices.
3. **Card list**, one line per card: # · role · moment (what we see) · on-image text in quotes (with its word count) · screen, if any · what changes from the previous card.
   > 1 · hook · 7:40 am, Biscuit scratching his ear, Mia watching · "7:40. He's scratching again." (4) · — · —
   > 2 · pain · 8:15 am, forum on the phone at the table · "Forum tab number nine." (4) · — · phone up, later time
   > 3 · fix · photographs his ear, turns the phone to us · "So I took one photo." (5) · ear check screen · the screen appears
   > 4 · result · evening, Biscuit asleep on her feet · "Not an emergency. Just a plan." (6) · — · evening light, smile
   > 5 · end card · the evening scene with the ear check, blurred under a green panel · icon, "Know when to worry.", "Download", arrow, App Store badge (4 + 1) · no drawn button
4. **The swipe test**, one line: what makes people go from card 1 to card 2 (the open loop), and how the last card closes it.
5. **The plan table** (`lyra-workflow-steps` Step 2) and the model question.

The full carousel script is written after approval, at build time (Step 4), from this card list. Card 1 gets the most care: it is the hook, the thumbnail and the only card many people see.

**Text budget per card:** card 1 headline ≤ 8 words (it's a hook: one idea, the audience's words); middle cards ≤ 12 words in total; the last card the end card: a line of up to 6 words that closes the hook's pain, plus "Download"; at most 2 text blocks per card besides the arrow. The ad's primary text (outside the image, ~125 characters before "more") and the per-card headline field (≤ ~40 characters) are written too, in the concept, and handed to the media buyer.
