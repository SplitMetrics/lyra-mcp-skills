# Steps 1 and 2: intake, the fact sheet and questions

## Step 1. Intake

**What the user may send, and what to take from it:**

| Source | Take |
|---|---|
| Brand book, style guide, one-page brand sheet (often an image), deck, PDF, Notion or Docs page | name, slogan, positioning, audience, tone of voice with examples, colors (hex), fonts, logo rules, do's and don'ts, legal lines |
| Product or marketing brief, notes typed in the chat | what the app does, who it's for, pains, features, offer, claims, markets |
| **App Store / Google Play link** | title, subtitle, category, description, feature list, screenshot captions, rating and number of ratings, price and trial, languages; the store promise the ads must match |
| **Reviews** (store, Trustpilot, Reddit, comments, support) | customer words in four kinds: **pain** (before the app), **outcome** (the relief), **objection** (why they hesitated), **discovery** (what surprised them); repeating patterns only |
| Website, landing page | positioning, headline promises, proof (press, partners, numbers), pricing, FAQ (objections) |
| Logo, app icon | the logo files (main, light, dark, white, black), the icon; colors measured from the pixels |
| The client's end card or packshot, app videos | the end card or packshot file and its length; screen recordings of the app (laid in as layers by the video skills) |
| App screenshots | the real UI: feature names as written in the app, key screens, UI colors |
| Past ads, winning creatives, performance notes | what already works (concepts, hooks, formats, segments), the tone actually used |
| Competitors named by the user | what the app does differently; claims every app in the category repeats (to avoid) |
| An existing Lyra kit (`list_brand_kits`) | the current text, colors and logo, to update instead of starting over |

**How to read:**
- Read **every** file fully. Look at every image yourself (logo, screenshots, ads). Files that exist only inside Lyra can't be seen: ask for them in the chat.
- A store link or website: open it if you can browse (web fetch or a browser); read the page, the description and the latest reviews. Can't browse → say so once and work from what was sent.
- **Find the assets before asking for them** (`lyra-ad-standard`): the app icon, store screenshots and preview videos on the App Store and Google Play pages; the logo, press kit and product photos on the official site. Take them by link (`create_upload` from the URL), say where each came from, and let the user confirm or send better files. Never draw, trace or generate a logo, icon or badge.
- **Colors:** take hex from the brand book when it gives them. Otherwise measure from the logo and screenshots (when you have the files and a shell: PIL, the most frequent non-white, non-black colors, then the accent), never guess from memory. Give each a role: primary, accent / CTA, background, text, secondary.
- **Fonts:** only names the brand book or the user gives. Otherwise describe the style (heavy geometric sans, rounded, serif) in the Visual identity section, without a font name.
- Several apps or brands in one pack → one kit per app; ask which first if unclear.
- A brand that exists in several markets with different offers or claims → one kit per market, or a market section in one kit; ask the user which they want (`lyra-image-translation` reads kits per market).

**Real brand or demo brand.** Ask (or read from the request) whether the brand is real or a fictional demo (for a webinar, a template, a test). Real → facts only, hypotheses marked and confirmed. Demo → Claude may invent everything, consistently, and writes "Demo brand: fictional, all details invented" as the first line of the description so no skill treats it as real proof.

## Step 2. Fact sheet and questions

Sort everything into three lists before writing:

- **Facts:** stated in a source; note the source next to each one ("store page", "brand book p. 4", "user").
- **Gaps:** a field of the standard nobody covered.
- **Hypotheses:** what Claude infers to fill a gap (a segment, a pain, an objection, a USP option, a trigger), written in the audience's words and marked **(hypothesis)**.

**Ask once, in one message, only what only the user knows** and what the ads can't do without. Propose hypotheses in the same message so work keeps moving:

1. Real brand or demo?
2. Who the app is for, if the sources disagree or say nothing; which segment matters most.
3. Approved claims and proof (ratings, numbers, awards, press, partners) and **forbidden claims** (health, finance, kids, "#1", "free", guaranteed results, competitors). Health, finance and kids apps: always ask.
4. The offer and CTA (free trial length, price, discount), per market if it differs.
5. Markets and languages.
6. Must include / must exclude (a disclaimer, a word the brand never uses, a mascot rule).
7. Is AI-generated content allowed, and is there a disclosure rule?
8. Missing files: the logo (vector or PNG on transparent), the app icon, 3 to 6 key screenshots (a screen recording of the main flow is welcome too: the video skills lay it in as a layer), the client's own end card or packshot if they have one, product photos if physical, past winning ads.

**Defaults (state, don't ask):** the team standard below · the brand name exactly as on the store page · English (the kit's language follows the brand's main market or the user's choice) · colors from the logo and screenshots with roles · hypotheses marked until confirmed · the starter workflow named "{Brand} · Start".
