# Building it in Lyra, run order, prompt rules

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-static-image-generation/references/models.md`.

| If the image is | Graph | Models |
|---|---|---|
| **A static with short text (default)** | approved source (selected result) → **Image Translation node** with the languages of that route (codes from the list), the instruction filled from the Localization sheet when the field is reachable → one output per language → check → misses fixed with a Pro text-replace node per language | nano-banana-2 · nano-banana-pro |
| **A hero ad, a hook or pun headline, exact approved words, or a regional variant** | approved source → **one Pro text-replace node per language** (`match_input_image`, 2K), the source connected as [Image1] | nano-banana-pro |
| **An image with app UI** (phone shot, UI card, in-app proof) | localized screenshots uploaded (one per screen per language) → **one Pro rebuild node per language**: the original prompt with the texts in that language and the localized screenshot connected; the original approved image connected as a scene reference with its job stated ("keep the person, light, framing and layout; not its text or screen") → word-by-word screen check | nano-banana-pro |
| No localized app (the UI exists only in English) | the screen stays in English (it is what the user will see after install), or the screen faces away / is replaced by a non-UI visual; say it in the plan; never translate the UI in the image | nano-banana-pro |
| **RTL with a reading order** (chat, arrows, list, before / after) | Pro rebuild with the layout map mirrored in words, the texts in quotes, right-aligned | nano-banana-pro |
| **Carousel** (N cards) | per card the same route; terms, formality and the counter identical across cards; split pipeline: a localized carousel script per language (the anchors identical, only the quoted texts change) → Text Split → cards, the persona and card 1 of the same language as references | nano-banana-2 / nano-banana-pro |
| **End card or text card for a video** | the end card image through Route B or C; the localized store badge file as a layer in the Video Editor; VO and captions by the video skills | nano-banana-pro · video_composer |
| **Store screenshot set** (App Store / Google Play) | the localized app's screenshots + the caption written in that language, one Pro node per slot (`lyra-ui-motion-video`, Store screenshot sets); never Image Translation | nano-banana-pro |
| **Legal line, disclaimer, price table, long copy** | Pro clean-plate edit ("Remove all text, keep everything else exactly") → the user's designer sets the localized text in Figma | nano-banana-pro |
| **Languages × sizes** | languages first at the master ratio, approved, then each language resized or recomposed (`lyra-image-resize`, `../lyra-static-image-generation/references/sizes-and-languages.md`); count languages × ratios and say the total before running | nano-banana-2 · nano-banana-pro |
| **The picture should change for the market too** | `lyra-audience-variations` (mode B, a Lyra variation per market); this skill writes its texts | as that skill |
| **Many languages, tight budget** | Route A for all in one node → only the misses get a Pro node; Pro rebuild only for UI images | nano-banana-2 → nano-banana-pro |

**Plan example** (`lyra-workflow-steps` Step 2 table, fictional budgeting app Coinly, one static, 6 languages, each in its own variation named by the language):

| # | Node label | Node · model · key settings | Inputs (role) | Stage |
|---|---|---|---|---|
| 1 | Localization sheet | user text (note) | — | — |
| 2 | Ad C1: day-20 POV · 4:5 (approved, EN) | image · nano-banana-pro (existing) | — | — |
| 3 | Translate C1 · it / nl / pl (one node in each language's variation) | image translation · google/nano-banana-2 · one language each | 2 | 1 |
| 4 | C1 · de · 4:5 | image · nano-banana-pro · match_input_image · 2K | 2 ([Image1] source) | 1 |
| 5 | C1 · pt-BR · 4:5 | image · nano-banana-pro · match_input_image · 2K | 2 | 1 |
| 6 | C1 · ar · 4:5 (rebuild, RTL) | image · nano-banana-pro · 4:5 · 2K | 2 (scene reference) | 2 |
| 7 | C1 · de · 9:16 + 1:1 (after approval) | image resize · google/nano-banana-2 | 4 | 3 |

Stages for translation: **1** = the pilot language and Route A (fast) · **2** = the other languages and the rebuilds · **3** = sizes.

**Canvas.** **Each language lives in its own Lyra variation** (`create_variation` from the original, `switch_variation` into it, named by the language, e.g. "DE"); the main variation keeps only the master. Inside a language's variation: Section "Languages" to the right of the copied ads, the Localization sheet note first, then one node per source image in that language. An Image Translation node with several languages is split into one node per language, each in its own variation. Labels with the code: "C1 · de · 4:5", "Translate C1 · it, nl, pl", "C2 · ja · 4:5 (rebuild, UI ja)". The approved English images are never edited or overwritten.

## Run options (translation)

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes, per option:

| Option | Runs | Results | Credits | Time |
|---|---|---|---|---|
| **A. Pilot language (recommended)** | the hardest language of the set (the longest, e.g. `de`, or an RTL one), every image | one language, all images: shows whether the route, fit and fonts work | {x} | ~1 min |
| B. Fast pass | Route A for all its languages in one node + the Pro nodes | every language | {x} | ~1 to 2 min |
| C. Everything | all languages → sizes | languages × ratios | {x} total | ~3 to 5 min |

- Recommend A when there are more than two languages or any RTL / CJK / Indic script: a fix found on the pilot is applied to every language before credits go on them.
- C has no pause to check: a wrong word is resized into every format. Only when the user accepts that.
- Route A charges one generation per language even when only one word was wrong; fixes go to Route B for that one language.

## Prompt rules (translation)

| Node | Write | Avoid |
|---|---|---|
| Localization sheet (text) | route per image and why; the copy table (source, job, chars, target, ratio, back-translation, mode, line breaks); glossary; market facts; ad copy outside the image | prompts meant for the model; untraced prices or claims |
| Image Translation node | the language codes from the list only; the source connected without a role; a label with the image and the codes; the instruction (when the field is reachable): the market variant and formality, the exact approved texts per language and block, the glossary, what stays in English | codes not in the list (`pt-BR`, `es-MX`); several sources into one node; "translate the UI"; a long brief (the node only needs the words and the rules) |
| **Text-replace edit (Pro)** | "Change only the text." → "[Image1] is the approved ad: keep the person, face, pose, the phone, the background, the light, the layout, the colors and the button shape exactly." → each block: its zone, the old text and the new text in quotes, the type style for this script, alignment, color, size feel → "The only text in the image is …" → "Avoid: extra text, mixed fonts, missing accents, changed layout." | re-describing the scene; "translate the text" without the words (the model would write its own); two changes at once (text and light) |
| Rebuild (Pro) | the original prompt word for word with only the quoted texts replaced, the type style for the script, the localized screenshot "exactly as supplied" with its key texts in that language, the original image's job stated if connected | a new layout or scene by accident; the English screenshot |
| Clean plate (Pro) | "Remove all text from [Image1]: the headline, the subline and the button label; keep the button shape, every color, the person, the scene and the layout exactly; leave the text areas as clean, empty background." | removing the logo or the button with the text |

**Pattern: instruction for the Image Translation node (Route A, languages de and pt).**

> Use exactly these texts. de (German, informal du): headline "Tag 20. / Geld ist weg." on two lines; CTA line "Diese Woche testen →". pt (Brazilian Portuguese, informal você): headline "Dia 20. / O dinheiro acabou." on two lines; CTA line "Teste esta semana →". Keep "Coinly" and the app icon as they are. Keep the phone screen unchanged. No other text.

**Pattern: text replace, German (Nano Banana Pro, `match_input_image`).**

> Change only the text. [Image1] is the approved app ad: keep Mia, her face, pose and grey hoodie, her bedroom, the phone and its screen, the lamp light, the framing, the colors and the app icon exactly. Top 22%, on the dark wall: replace the headline "Day 20. Money's gone." with "Tag 20. / Geld ist weg." on two lines, in the same heavy white sans-serif, very large, left-aligned. Bottom: replace the CTA line "Try it this week →" with "Diese Woche testen →", in the same lime #C6F432 bold type, centered. The only text in the image is the headline, the CTA line and the phone screen, which stays exactly as it is. Avoid: extra text, English words left over, mixed fonts, missing umlauts, changed layout.

**Pattern: text replace, Arabic headline over a photo (Nano Banana Pro).**

> Change only the text. [Image1] is the approved app ad: keep the woman, her face and pose, the bedroom, the light, the framing and the colors exactly; do not mirror the photo. Top 22%: replace the headline "Day 20. Money's gone." with the Arabic headline "[approved Arabic text from the Localization sheet]", written right to left and right-aligned, in a bold modern Arabic sans-serif, white, very large, the letters correctly joined. Bottom: replace the CTA line with "[approved Arabic CTA]", centered, the arrow pointing left. The only text in the image is the headline and the CTA line. Avoid: reversed letters, disconnected Arabic letters, Latin text, extra text.

(The bracketed parts are filled from the sheet before the node is built: no placeholders in a final prompt, base rule.)

**The 6 rules that matter most here:** (1) words first: the Localization sheet approved before any run; (2) transcreate the hook, translate the labels, keep the glossary; (3) the route per image: A for simple and fast, B for exact words, C for UI and layouts with an order, D for legal and long copy; (4) never translate an interface: localized screenshots or no screen; (5) fit by rewriting, never by shrinking; (6) every letter checked in every language, by a native reader where possible, before sizes or uploads.
