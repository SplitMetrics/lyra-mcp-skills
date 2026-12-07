# The source, the markets, the glossary, the Localization sheet, writing the copy

## Step 1 additions: the source, the markets, the glossary

1. **The source images.** `get_workflow` on the user's workflow (or `list_uploads` for an uploaded file): which image nodes, which selected result, the concept card and the original prompt (they hold the exact English texts and the layout map). An image from outside Lyra → `create_upload` + `attach_upload`; Claude also looks at it in the chat if the user attaches it, to read every text block.
2. **The text inventory.** For each image, every text block in reading order with its zone, job (hook, headline, subline, label, bubble, counter, CTA, legal), word and character count, and whether it is on the image or inside a screen (UI). Write it into the Localization sheet. Text Claude can't read → ask; never guess.
3. **The markets, not only the languages.** Ask for the market behind each language: `pt` for Brazil or Portugal? `es` for Spain, Mexico or the US? `en` for the UK? `zh-TW` for Taiwan or Hong Kong? A market decides spelling, words, currency, price and the store.
4. **The Brand Kit per market** (`lyra-brand-kit`): localized app name and feature names, approved claims and **forbidden claims per market** (health and finance claims differ by country), the offer and price per market, tone of voice in that language, localized store badges, localized screenshots. Several kits (one per market) → ask which; never mix two kits in one image.
5. **The glossary (do-not-translate and fixed terms).** App name, brand name, feature names as they appear in the localized app, the CTA as it appears in that store ("Get" / "Install" are the store's own words per language), terms the brand already uses in that market. If the app is localized, its own UI strings are the glossary: a feature is called on the ad what it is called in the app.
6. **Who checks.** Is there a native speaker on the user's side for each language? If not, say once that Claude's translation is a strong draft, not a sign-off, and offer back-translations for the user to judge meaning.
7. **Ask only what's needed**, in one message: the languages and markets (with Claude's recommendation if the user asks "which markets"), the screenshots of the localized app if any image shows UI, prices and offers per market if the image shows one, the native reviewers, how many images.

**Defaults (state, don't ask):** every text block localized, nothing left in English unless it is on the glossary · the same ratio as the source, sizes after languages · Route A for images with short text (with the approved words as its instruction when possible), Route B for hero ads and hooks when the node takes no instruction, Route C for images with UI when the app is localized in that market · Nano Banana 2 at 2K for Route A (if the node shows resolution), Nano Banana Pro at 2K for B and C (4K for small text) · count 1 per language · each language in its own Lyra variation, the main variation keeps only the master · the ad copy outside the image (primary text, headline field) localized in the same sheet.

**Recommended first run:** A. Pilot language (`references/build-and-prompts.md` → Run options).

## Step 2 addition: the Localization sheet

The concept the user approves. A user text node "Localization sheet" (a note for the user; it feeds nothing), and the same table in the chat:

**1. Per image: route and why**, one line each: "C1 hero static · B for de, fr, pt-BR (hook line transcreated); A for it, nl, pl (short headline, fast)", "C2 phone shot · C (UI: localized screenshots)".

**2. The copy table**, one row per text block × language:

| Image · block | Job | Source (EN) | Chars | Target (de) | Chars · ratio | Back-translation | Mode | Notes |
|---|---|---|---|---|---|---|---|---|
| C1 · headline | hook | "Day 20. Money's gone." | 21 | "Tag 20. Geld ist weg." | 21 · 100% | "Day 20. Money is gone." | transcreate | fits the top 22% on 2 lines |
| C1 · CTA | CTA | "Try it this week →" | 18 | "Diese Woche testen →" | 20 · 111% | "Test this week" | translate | the line stays on one line; OK |

**3. The glossary** (do not translate / fixed terms) and the **market facts** (price, currency, offer, store wording) per language.

**4. The fit check**: every block with a length ratio over about **120%** is shortened (transcreated tighter), never shrunk to fit; over **140%** → the zone is rethought (two lines, Route C) and said in the plan.

**5. The ad copy outside the image**, per language: primary text (~125 characters before "more" on Instagram), headline field (~27 to 40 characters), CTA button (Meta's own localized buttons).

**6. The plan table** (`lyra-workflow-steps` Step 2) and the credits, in the one approval question (`lyra-workflow-steps` Step 6).

### Writing the copy

- **Write in the language, don't translate the English.** Start from the block's job and the audience's words in that market (store reviews in that language are the best source: customer words). Then check the meaning against the source.
- **The hook stays a hook.** The same feeling, the same mechanism (a question stays a question, a confession stays first person), the same short length. The line checks of `lyra-video-hooks`: one idea, simple, specific, true, natural said aloud.
- **Formal or informal "you".** Decide per market and keep it across every image, card and the ad copy: German du / Sie, French tu / vous, Spanish tú / usted, Portuguese você / tu, Russian ты / вы, Japanese register, Korean speech level. Default: the informal form for consumer apps unless the Brand Kit's tone says otherwise; write the choice in the sheet.
- **Same claims, same strength.** A translation never makes a claim stronger ("helps you sleep" never becomes "cures insomnia"); health, money and result words are checked against that market's approved claims.
- **Numbers, dates, prices, units in the local format:** decimal comma (1,99 €) or point ($1.99), currency symbol position, 24-hour time ("2 Uhr", "2h"), date order, metric units. Prices and offers come from the Brand Kit per market, never converted by Claude.
- **Local punctuation and typography:** French spaces before ! ? : ; and « guillemets » · German „quotes“ · Russian «ёлочки» · Spanish ¿ ¡ · Japanese and Chinese full-width punctuation 。、「」 · no italics or uppercase for CJK · Turkish dotted İ / dotless ı in capitals ("İNDİR", not "INDIR") · German nouns capitalised, ß kept in lower case (or SS in caps) · Greek drops accents in all caps.
- **Line breaks are part of the copy.** Write where the line breaks in the sheet ("2 Uhr nachts. / Kopf ist an."); never break a word, a number from its unit, or a particle from its word (French "!" never alone on a line; Japanese breaks at phrase boundaries).
- **Length guide** (against English, directional): German, Dutch, Finnish, Russian, Ukrainian, Polish, Greek often **+20 to 35%** (German and Finnish long compounds can break a narrow zone) · French, Spanish, Italian, Portuguese, Romanian **+15 to 30%** · Japanese, Chinese, Korean **fewer characters** but each glyph needs more height: keep the same size feel, don't shrink · Arabic, Hebrew, Farsi, Urdu about the same length, **right to left** · Thai no spaces between words (line breaks need a native speaker) · Hindi, Bengali, Marathi, Punjabi, Tamil, Telugu: complex scripts with stacked forms, the riskiest for image models. Short lines grow the most: a 2-word CTA can double.
