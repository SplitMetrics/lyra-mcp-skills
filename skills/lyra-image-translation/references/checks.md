# Truth, naming, setup notes, mistakes, quality gates, after the test

## Truth, markets and brand safety

- The base skill's Truth and disclosure applies in every language. A translation adds no claim, number or offer and never strengthens one.
- **Claims and offers per market.** A claim approved in the US may not be allowed in Germany or Brazil (health, finance, "free", "#1"); a price or trial length can differ by market. Only what the market's Brand Kit or the user approves; no price conversion by Claude.
- The Brand Kit's **forbidden claims are enforced absolutely** in every language, including in words that only become a forbidden claim in translation.
- **Brand safety** (Lyra's System Preamble): no profanity, no political or religious statements, no unsubstantiated health claims, no competitor disparagement; slang and idioms checked for second meanings in that market (a native reader catches what Claude may not).
- **Store wording and badges:** the localized official badge files ("Laden im App Store", "Disponible sur Google Play"), never generated, never translated by a model.
- Local ad rules differ (alcohol, gambling, health, finance, children, and in some countries required language versions or disclaimers): name them once when the category is sensitive; not legal advice, the user's team checks.
- Remind the user once, in the final report, about the platform's AI label for photoreal synthetic people (every language version carries it).

## Deliverable and naming

1. A "Localization sheet" note: routes, the copy table with back-translations, glossary, market facts, the ad copy outside the image.
2. **Each language in its own Lyra variation** (`create_variation` copied from the original, named by the language); the main variation keeps only the master, untouched. One image per source × language (× ratio, when sizes are made).
3. For the media buyer: which images form one multi-language ad, the default language, the primary text and headline per language.

Names: the source's Ads Manager name (`lyra-ad-standard`) with only the language field changed (the market joined to it when it matters): `Coinly_StudentsBrokeBy20th_PainPOV_Static_H1_4x5_DE_v1`, `…_H1_4x5_PTBR_v1`, `…_H1_4x5_AR_v1`; carousels `…_Carousel-Card3_H1_4x5_JA_v1`; a resized language changes the ratio too: `…_H1_9x16_DE_v1`. Node labels: "C1 · de · 4:5".

## Meta and TikTok setup notes (for the media buyer)

- **Meta multi-language ads** (language customization): one ad with a default language and versions per language (image, primary text, headline, description, CTA); Meta shows each person the version that matches their language. All versions should share the format, the ratio set and the message; only the language changes. Ads Manager can also auto-translate the **text fields**, never the text **on the image**: that is this skill's job. Check the current setup in Meta's guide (it changes).
- Separate ad sets per country are still common when prices, offers or claims differ by market.
- TikTok: one ad per language, targeted by language or country.
- Test the translated winner against a native-made concept in the bigger markets: a translated winner is a hypothesis there, not a proven ad.

---

## Common mistakes (translation)

| Mistake | Prevention |
|---|---|
| Image Translation run before the words were agreed | Localization sheet first; Route A only where wording is flexible |
| The hook translated word for word, flat and long | Transcreate the hook: same job, same feeling, native words, line checks |
| The app name or feature name translated | Glossary: do-not-translate list; check Route A outputs for it |
| The node instructed to translate the UI, or an English screen left in an ad for a market where the app is localized | Never instruct UI translation; localized app → Route C with localized screenshots; not localized → the node keeps the UI unchanged by default |
| A brand slogan expected to be translated, but the node kept it | The node keeps identity slogans by default; say it explicitly in the instruction if the Brand Kit has a localized slogan |
| `pt` used for Brazil and Portugal alike, `es` for Spain and Mexico | Market per language; regional variants by Route B with exact words |
| Code not in the list sent to the node | Codes from `list_node_configs` only; others by Route B |
| Text shrunk to fit | Rewrite tighter; over ~140% re-plan the zone (Route C) |
| A longer headline grows over the face or the phone | Clean zones of the layout map hold in every language |
| Formal and informal "you" mixed across images or cards | One choice per market, written in the sheet |
| Price converted or offer copied from the US kit | Market facts from the Brand Kit per market |
| Missing accents, mixed fonts, wrong quote marks, "INDIR" in Turkish | Typography rules per language; check every letter |
| Arabic letters disconnected or reversed, bubbles not mirrored | RTL rules; native check; Route C when the layout has an order |
| One wrong word fixed by rerunning the whole translation node | Route B for that language only |
| Sizes made before the language was checked | Languages first, approved, then sizes |
| Translations left stale after the source was regenerated | Rerun them; say it in the report |
| The English image overwritten | Every language is a new node; the source untouched |
| Claude's translation presented as final for a language it can't fully judge | Back-translation in the sheet; native reviewer named or offered |
| Store badge redrawn in the new language | Official localized badge files only |

## Quality gates (translation)

Claude can't open Lyra result links, so after each stage it sends the checklist and asks the user (or the native reviewer) what works and what doesn't. If the user downloads the results and sends them in the chat, Claude can also read every text block itself and compare it with the sheet, letter by letter.
- **Stage 0 (Localization sheet, Claude checks before sending):** every text block of every image inventoried? Market per language decided? Route per image with the reason? Hooks transcreated, labels translated, glossary kept? Back-translation for every line? Length ratios checked, nothing over ~120% without a rewrite? Formality, number, date, currency and punctuation per market? Claims, prices and offers traced to the market's Brand Kit, forbidden claims absent? Codes from the node's list for Route A? UI images on Route C with localized screenshots (or the screen plan)?
- **Stage 1 (pilot language):** every word identical to the sheet, nothing English left (except the glossary)? Accents and special letters right? One font style, the same size feel? Text inside its clean zone, nothing over a face, the phone or the product? Layout, colors and scene unchanged? RTL: right to left, letters joined, order mirrored where planned?
- **Stage 2 (all languages):** the same checks per language; brand and app names untouched; the screens identical to the localized screenshots; the carousel's terms and counters identical across cards; a native reader's yes where available?
- **Stage 3 (sizes and delivery):** nothing cropped, texts re-checked in each ratio; names with language codes; the multi-language set listed for the media buyer; the ad copy per language handed over; AI label reminder given?

Pass = every point that applies holds for every language. Fix only the failing language and block, with its credits.

## After the test

Read each language by its own market's numbers (cost per install, trial, payer; enough results per market before calling it), not against the English average: markets have different CPMs and conversion. A language that underperforms is a hypothesis: the words (try a second transcreation of the hook), the market (the picture may need a local version: `lyra-audience-variations`), or the offer. Save the Localization sheet and the glossary to the project: the next ad in that market starts from the approved terms, formality and tone.
