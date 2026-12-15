# How to think about image translation, the four routes, the Image Translation node

## How to think about image translation

**Four things change, in this order of importance:**

| Layer | What it means | Who decides |
|---|---|---|
| **1. Words** | the headline, subline, CTA, labels, bubbles, counters, written natively for the market (not word for word) | Claude writes, the user (ideally a native speaker) approves |
| **2. Fit** | the new text fits its zone at the same size feel: length, line breaks, script, direction (RTL), font support | Claude plans in the sheet, checks after the run |
| **3. Market facts** | price, currency, offer, store name, date and number format, legal lines, the app's name in that market | the Brand Kit per market, or the user |
| **4. The picture** | the person, the place, gestures, objects that don't fit the market | not this skill: `lyra-audience-variations`, if the user wants it |

**Translate, transcreate or rewrite.** Decide per text block and write it in the sheet:
- **Translate** (meaning kept closely): labels, feature names, counters, plain CTAs, anything that must match the app or store wording.
- **Transcreate** (same job, same feeling, new words): headlines, hooks, puns, rhymes, idioms, questions in the customer's voice. "Day 20. Money's gone." becomes what a broke student in Lisbon would actually think, not a dictionary sentence.
- **Keep** (never translated): the app name, the brand name, trademarked feature names (unless the Brand Kit has a localized name), the logo, store badges (the official localized badge file instead).

**Final test for every language:** would a native speaker in that market read it as an ad made for them, not a translated one? Does every word fit, read at phone size and say only what the Brand Kit allows there?

---

## The build: four routes

Every image × language goes one of four ways. The **route is picked per image** in the plan (Best way to build it), and the user sees why.

| Route | What it is | Control over words | Best for | Weak at |
|---|---|---|---|---|
| **A. Image Translation node** | Lyra's own node (action `image_translation`, model **Nano Banana 2**): the source image connected, a list of language codes, one output per language; it translates only the ad's communication text (hook, headline, value line, CTA, offer, captions) and keeps logos, brand and product names, environment text and UI text as they are (its system prompt, below) | **medium**: it adapts the meaning by itself; a user instruction can steer it (the approved words, the glossary) when the node's instruction field is reachable | statics with short text, many languages at once, fast and cheap first pass; also images with UI when the app has no localized version (the UI stays as is) | exact hooks and puns without an instruction, pt-BR vs pt-PT, long text, small text, complex scripts, layout that needs to move |
| **B. Text-replace edit (Pro)** | a Nano Banana Pro Image Generation node with the approved source connected, `match_input_image`, prompt: "Change only the text…" with every new line in quotes | **full**: the exact approved words | headlines and hooks, every language not in the node's list, regional variants, any image where Route A got a word wrong, the hero ads | very long text (more than ~3 blocks), images where the layout must change |
| **C. Rebuild** | a new Pro node from the original concept card: the same layout map and prompt, the texts in the new language, **localized screenshots** connected | full, plus layout | images with **app UI**, RTL layouts that should be mirrored, text that no longer fits and needs a new layout, carousel sets in the split pipeline | costs a full generation; the scene can shift (connect the original as a reference with its job stated) |
| **D. Clean plate + designer** | the image with the text zones left empty (a Pro edit: "Remove all text…"), the localized text set by the user's designer in Figma | exact, pixel-perfect type and fonts | legal lines, disclaimers, price tables, long copy, scripts the model keeps breaking (small Thai, Devanagari, Arabic), pixel-exact brand fonts | needs a designer; outside Lyra |

**How to choose (defaults):**
- **1 to 3 short text blocks, language in the node's list** → A with an instruction carrying the approved words and the glossary (when the instruction field is reachable), or A as a fast first pass; fix the misses with B.
- **The headline is a hook, a pun or a customer-voice line; the hero ad of the campaign; the user approved exact words and the node takes no instruction** → B.
- **The image shows the app's screen** (a phone, a UI card, a store screenshot) **and the app is localized in that market** → C with the localized app's screenshots, so the ad shows what the viewer will see after install. **The app is not localized** → A is fine: the node keeps UI text unchanged by default. Never instruct the node to translate the UI (it would rewrite the interface "realistically", which breaks UI fidelity).
- **A language or variant the node doesn't list** (pt-BR vs pt-PT, es-MX vs es-ES, fr-CA, Catalan, Croatian…): regional variants of a listed language (pt-BR, es-MX, fr-CA) → A with the variant named in the instruction, when the field is reachable, otherwise B; languages not in the list at all (Catalan, Croatian, Slovak, Bulgarian, Serbian, Kazakh…) → B (or C).
- **RTL** (`ar`, `he`, `fa`, `ur`) → B for a simple headline over a scene; C when the layout has a reading order (chat bubbles, arrows, a list, a CTA corner) that should mirror.
- **Text that must be pixel-exact or legally reviewed** → D.
- **Two failed tries on one block** → D for that block (base rule: clean zone for the designer).

---

## Lyra facts: the Image Translation node (Oct 2026)

From `list_node_configs` and the MCP tools; re-check at the start of every build.

- **Action** `image_translation` on the image node type; **preferred model `google/nano-banana-2`** (Nano Banana 2 params: resolution 1K / 2K / 4K, default 1K; aspect ratio incl. `match_input_image`). Whether the translation node shows these settings is checked after creating it (`get_workflow`); when it does, set **2K** (4K for small text) and **`match_input_image`**, so the output keeps the source's size.
- **Tool:** `create_image_translation_node` (workflow_uuid, `languages`, `model_name`, label). Then `connect_nodes` source → translation node **without a role**. One output per language. It generates nothing until `run_node`.
- **Language codes** (exact, case-sensitive; only these): `ar` Arabic · `be` Belarusian · `bn` Bengali · `zh-CN` Chinese (Simplified) · `zh-TW` Chinese (Traditional) · `cs` Czech · `da` Danish · `nl` Dutch · `en` English · `tl` Filipino (Tagalog) · `fi` Finnish · `fr` French · `de` German · `el` Greek · `he` Hebrew · `hi` Hindi · `hu` Hungarian · `id` Indonesian · `it` Italian · `ja` Japanese · `ko` Korean · `ms` Malay · `mr` Marathi · `no` Norwegian · `fa` Persian (Farsi) · `pl` Polish · `pt` Portuguese · `pa` Punjabi · `ro` Romanian · `ru` Russian · `es` Spanish · `sw` Swahili · `sv` Swedish · `ta` Tamil · `te` Telugu · `th` Thai · `tr` Turkish · `uk` Ukrainian · `ur` Urdu · `vi` Vietnamese.
- **No regional variants**: one `pt`, one `es`, one `fr`, one `en`. Brazil vs Portugal, Mexico vs Spain, Canada vs France, US vs UK spelling → Route B with the exact words.
- **The source must have a result.** If the image node made several, the user selects one in Lyra first; the translation uses the selected result. If the source is regenerated later, the translations are stale: rerun them.
- **What the node does: its system prompt** (Lyra's `image_translation` system prompt), in short:
  - **Translates only communication text:** hooks, headlines, value propositions, CTA, offer text, captions and short messaging overlays.
  - **Never translates brand elements:** logos, brand names, product names and identity slogans, unless explicitly instructed.
  - **Ignores non-communication text:** environment text (street signs, packaging, decor), decorative text.
  - **UI:** keeps app or product UI text unchanged **unless the user instruction explicitly asks** to translate it (then it keeps layout and hierarchy). Our rule: never ask; localized screenshots instead (Route C).
  - **Preserves the visual:** no change to layout, composition or design; keeps text length visually balanced (no overflow, no awkward wrapping); adapts phrasing for meaning, native sound and the original tone rather than word for word.
- **Consequences for the skill.** The node is a decent transcreator on its own, and it takes **user instructions** ("unless explicitly instructed"). So the approved words, the glossary, the market variant ("Brazilian Portuguese, informal você") and "translate the slogan too" can be given to it as an instruction. The MCP create tool has no instruction field: after `create_image_translation_node`, `get_workflow` and check whether the node has a prompt field that `update_node` can fill. Write in the project notes what the first build shows, so the next build skips the check. No field reachable → Route A runs on the node's own judgment, and exact words go through Route B.
- **One instruction for several languages.** The node runs all its languages from one instruction, so an instruction with exact words per language is written as a short list ("de: headline '…', button '…' · fr: …"). If the outputs mix the languages up, split the languages into one node each.
- **Price** shows on the node next to Run, one generation per language; read it and say it before running (`lyra-workflow-steps` Step 6).
