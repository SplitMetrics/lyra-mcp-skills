# Transfer map, new texts, concept card and prompt

## Step 2 addition: transfer map, new texts, new prompt

### The transfer map

Before writing a line, map each part of the reference to the user's app, for the mode and variation picked. The "Ours" column comes **only** from the Brand Kit sheet and the user's words. One row per zone and per element: **reference → ours · keep / translate / drop · why**. It goes into the "Transfer map" text node.

| Element | Reference | Ours (from the Brand Kit) | Kit source | Action |
|---|---|---|---|---|
| Bet | dieters who failed will try because a warm answer removes self-blame | learners who can't speak yet will try because a warm answer says it's not their fault | audience, pains (segment 1) | translate |
| Zone 1 (0 → 22%): chat | "Why does nothing work for me?" / "Because you never gave your body a break." | "Why can't I just speak already?" / "Because you never practise out loud." | pains, customer words; tone | translate (same job: self-blame question, warm reframe) |
| Zone 2 (22 → 55%): mascot | raccoon with a tea cup | small original illustration: a paper plane carrying a speech bubble, in Parla's palette | none needed (original element in kit palette) | translate (their mascot never kept) |
| Zone 3 (55 → 70%): headline | "here's your FASTING START" | "here's your 5-MINUTE SPEAKING DRILL" | feature: speaking drill; screenshot 2 | translate (shape kept: lowercase lead + caps plan name) |
| Zone 4 (70 → 80%): stats row | Height, Weight, Goal (personalised numbers) | "Today's drill · 5 min · Out loud" (the real texts of the drill screenshot) | screenshot 2 (drill screen) | translate (no personal numbers: Parla doesn't ask for them) |
| Zone 5 (80 → 86%): tagline | "Same foods. Different timing. Different results." | "Same phone. Same commute. Five minutes out loud." | tone of voice | translate (rhythm kept, no claim) |
| Zone 6 (86 → 100%): CTA | green button "CALCULATE YOUR PLAN" | CTA line "Start today →" in coral #FF7A59, small Parla icon bottom right, no drawn button (Meta feed) | offer and CTA; logo; colors | translate |
| Claim | fasting results | none approved → no result claim | approved claims: none | drop |
| Palette | #F5D7D1 pink, #2ECC71 green, #1A1A1A | #0E3B43 teal, #FF7A59 coral, #FFF6EC cream | colors | translate |
| Style | flat vector, pastel, warm | flat vector, the same polish level, Parla's palette, rounded type | positioning (mass, friendly) | keep level, change look |

**Rules for the map:**
- Every zone of the reference has a row. A zone we drop is written as dropped, with the reason.
- Every "Ours" cell names its **kit source** (a Brand Kit field, an uploaded asset, or "user, in chat"). A cell without a source is either confirmed with the user or left out.
- Their pain becomes the **closest real pain** in the user's pain map, in the audience's words. None is close → the mechanism doesn't transfer: say so, offer mode B or another reference.
- Their feature becomes **one real feature** of the user's app. Never borrow a feature the app doesn't have.
- **Personalisation, data rows, results, ratings:** only what the app really does and really shows. A stats row is kept only if the app really builds something from those inputs, filled with an example that is clearly an example or with the texts of a real screenshot; never a number that reads as a claim.
- Their claims are dropped by default; a claim comes back only if the Brand Kit has its own approved one.
- Their person becomes a persona from the user's audience (`../lyra-static-image-generation/references/persona.md`, `lyra-ugc-video` casting), different in look from theirs. Their mascot becomes the kit's own mascot, an original spot illustration, a persona or an object.
- Their palette and look become the brand's palette at the same polish level.

### The new texts

Written by Claude, from the transfer map, into the "Transfer map" note under the map:
- **Word budget per block.** Remake: each block within about ±20% of the reference's word count, the same number of blocks. Adaptation: the base skill's budget (headline 2 to 8 words, subline ≤ 10, CTA 1 to 4, up to 3 blocks), unless the format needs rows (chat, list, stats).
- **Same job, new words.** Each block keeps its job and may keep its shape; the words come from the Brand Kit and customer words. Run the rewrite test on every block.
- **The headline is the hook.** Write it with the line checks of `lyra-video-hooks` (one idea, simple, specific to this app and moment, true). The picture and the headline say one idea together (base Concept and layout).
- **Another language:** the texts written in that language by Claude, not translated word for word; check length against the zone (translations run longer).
- **Side by side**, part of the concept the user approves:

| Zone | Reference (what it does) | Ours (what it shows and says) | Words ref / ours | Kept | Changed |
|---|---|---|---|---|---|

### The concept card

As in the base skill (Concept and layout), one per concept, written from the transfer map: hypothesis in one line · visual · **layout map top to bottom with each zone's share and every text in quotes** · style · palette · text total. Plus: mode (A or B), reference code (R1), Brand Kit used. The concept the user approves has: the Brand Kit, the mode and variation, the transfer map in short, the side by side, the concept card, the plan table and the model question (`lyra-workflow-steps` Step 2).

### Writing the new prompt

The prompt is built **from our layout map, never from their image**. The model never sees the competitor's static.

**Field → prompt part:**

| From the teardown | Goes into the prompt as |
|---|---|
| `composition` + layer 2 layout map | "Layout from top to bottom:" each zone with its share of the frame, what is in it and its exact new text in quotes |
| `visual_production` | the style line: phone-real or camera-real photo (base Realism), or the illustration style described fully (line, fill, texture, palette, proportions), or the collage, infographic or type-only look |
| `visual_subject` | the hero: our persona (character card), our product shot, our real screen, our stylised chat, our result card |
| `hook_type`, `hook_text` | the headline's job and shape, with our text in quotes |
| `copy_structure`, `text_to_visual_ratio` | the number of text blocks, their hierarchy, the share of the frame for text |
| `cta_type`, `cta_source` | the CTA: our text in quotes, its position and color (brand hex); a drawn button only off Meta feed or on request; the small official icon or logo connected as an input |
| `color_palette` | replaced by the Brand Kit hex codes |
| `has_human_face` | a persona with a face or no face, as in the reference (remake), or by choice (adaptation) |
| `format: carousel` | one node per card, shared anchors word for word |

**Prompt order** (base Prompt rules, static ad): format and ratio in words → each connected input's job ("[Image1] is the app logo", "[Image2] is the app screen") → the scene or the illustrated world → **the layout from top to bottom**, zone by zone, with shares and every text in quotes, type style, color, size feel → the screen "exactly as supplied" + its key texts, if any → palette (hex) → style line → "The only text in the image is …" → a short "Avoid …" line. 100 to 220 words; non-negotiables early.

**Never in a copy prompt:** "like the reference", "in the style of [competitor]", their app name, their mascot's description, their slogan, their exact lines, their hex codes, their typeface name.

**Pattern: close remake, vector chat layout (Nano Banana Pro, 4:5).**

> Static app ad, vertical 4:5, flat vector illustration style with soft shapes and gentle grain. [Image1] is the app screen: its texts are used only as labels below. [Image2] is the app icon. Background: cream #FFF6EC. Layout from top to bottom: top 22%: two stylised rounded chat bubbles, generic, not any real messenger: on the right a grey bubble with dark text "Why can't I just speak already?", on the left a teal #0E3B43 bubble with white text "Because you never practise out loud." · 22 to 55%: centered, a small original illustration of a paper plane carrying a speech bubble, teal and coral, rounded shapes · 55 to 70%: headline in two lines, centered: "here's your" in a light rounded sans, then "5-MINUTE SPEAKING DRILL" in a heavy rounded sans, teal, very large · 70 to 80%: one row of three small rounded pills with dark text: "Today's drill", "5 min", "Out loud" · 80 to 86%: small centered line "Same phone. Same commute. Five minutes out loud." · bottom 14%: a short bold line in coral #FF7A59 "Start today →", centered; in the bottom right corner the app icon [Image2], small, exactly as supplied. Generous margins, about 5% on every side. The only text in the image is the two bubbles, the headline, the three pills, the small line and the CTA line. Avoid: a drawn button, extra text, other logos, real messenger UI, gradients, clutter.

**Pattern: free adaptation, phone-real photo (Nano Banana Pro, 4:5).**

> Static app ad, vertical 4:5, UGC phone-photo style. [Image1] is the app icon. Leo, 24, olive skin, short dark curls, a two-day stubble, navy bomber jacket, stands in a crowded morning train holding the rail, white earbuds in, mouthing a word to himself, looking past the camera. Shot on a 24mm phone camera, deep focus, flat grey daylight from the windows, natural skin texture, visible pores, slight tiredness, other commuters soft at the edges. Layout from top to bottom: top 25%, over the window: two stylised rounded chat bubbles, generic, not any real messenger: right, a white bubble "Why can't I just speak already?"; left, a coral #FF7A59 bubble with white text "Because you never practise out loud." · middle: Leo · bottom 15%: a short bold line "Try it today →" in white over the dark lower edge of the frame, centered, and the app icon [Image1] small in the bottom right corner, exactly as supplied. The only text in the image is the two bubbles and the CTA line. Avoid: a drawn button, beauty filter, studio lighting, extra text, other logos, real app interfaces.

### Optional: a layout wireframe for a close remake

When a remake's layout keeps drifting (zones in the wrong place, wrong proportions), give the model the layout as an image without any of the competitor's identity: Claude draws a **neutral wireframe** in its environment (grey boxes for the zones at the measured shares, a white background, labels like "HEADLINE", "CHAT", "BUTTON", no colors, no text from the reference, no shapes from their image), uploads it (`create_upload` + `attach_upload`) and connects it with its job stated first: "[Image3] is a layout wireframe only: place the zones where its grey boxes are; do not copy its grey color, its labels or any text from it." Check the result for label leaks ("HEADLINE" printed in the image) and drop the wireframe if it leaks.
