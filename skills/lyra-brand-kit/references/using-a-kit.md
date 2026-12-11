# Using a Brand Kit (rules for every Lyra skill)

Every Lyra skill follows this section before any concept, script, prompt or plan. A skill's own Brand Kit table (what UGC or short drama takes from it) adds to this, never replaces it.

### 1. Find the kit

Source order:
1. The user's words in this chat (always win).
2. A Brand Kit sent in the chat (text, file, link).
3. The kit assigned to the workflow (`get_workflow` → `brand_kit_uuid`), then the workspace's kits (`list_brand_kits`).
4. **One** candidate → confirm in one line: "I'll make it for {kit name}, right?" **Several** → ask which, by name. **None** → offer to set one up with this skill (Steps 1 to 6), or ask for the essentials in one message: app name, what it does, audience, pains, the feature to show, approved claims, forbidden claims, offer, tone, colors (hex), logo, icon, screenshots.
5. Once chosen, `assign_brand_kit` on the workflow if it isn't assigned. **Never mix two kits** in one ad. One kit per market → the market's kit.

### 2. Read it fully, every time

The whole description, not the first lines: the segments, Forbidden Claims and Must Exclude are usually near the end. Also the palette and the logo. A kit read in an earlier session may have changed: read it again at the start of every build.

### 3. Keep an app card for the session

> App card: {App} · {what it does in 8 words} · for {main segment} · pain: {main pain} · may show: {2 to 3 features, real names} · claims: {approved, or "none approved"} · forbidden: {short list, or "none stated"} · offer: {…} · tone: {3 words} · colors: {hex primary / accent} · assets: {logo, icon, N screenshots} · source: Brand Kit "{name}"

### 4. Build the pain map

From Target Audience & Pain Points, per segment:
- **Audience:** who, the situation, the daily moments where the problem shows up.
- **Pains:** in their words; what they tried and why it failed.
- **Desires:** the outcome and the identity they want.
- **Objections:** why they hesitate.
- **Product truth:** the feature that answers each pain, the claims, the offer, proof, tone, must include / exclude, forbidden claims.
- **Motivation layers** (for concepts, and reasons in the multiplier's mode B): what they fear, what frustrates them, what they want.

Pains missing, vague or generic ("stress", "busy life") → write 3 to 5 **pain hypotheses** in the audience's words, ask the user to confirm, and keep working in the same message. With a store link: the review research (pain, outcome, objection, discovery words) sharpens the map. Reuse a pain map already made for this app (the "Pain map" note in the starter workflow, or an earlier round).

### 5. What each part of the kit is for

| Brand Kit part | Used for |
|---|---|
| Category, One-liner | the app card; which category guide a skill uses |
| Positioning (mass, premium, wellness, playful) | the polish level: raw UGC, elevated, stylized; the realism and finish of statics |
| Segments: who, daily life | the persona (age, look, market), the place and moment of the pain, casting for audience variations |
| Pains, customer words | hook lines, the "old way" beat, the speech, headlines, carousel card 1, the pain chain in a story |
| Desires, outcomes | the result beat, the after-state, the payoff, identity triggers |
| Objections | skeptic and honest-review formats, objection-first spines, FAQ cards |
| Psychological Triggers | the angle's mechanism and the hook type |
| USP Options, Slogan | headline and end card lines, the value proposition in the brief |
| Key Features (exact names) | the one feature per ad, the demo beat, what is shown on screen, the turn in a story |
| Proof & Approved Claims | the **only** numbers, ratings, reviews, awards and results an ad may say or show |
| Forbidden Claims | hard rule for every line, caption, visual, VO, card and ad copy |
| Offer & CTA | the CTA line (said or shown before the end card), the offer card; never a price or trial not listed here |
| End card / packshot | the ending of every video ad and a carousel's last card: the client's card first, otherwise ours by the `lyra-ad-standard` template |
| Tone of Voice | word choice, humour, energy of every line and the persona's voice |
| Visual Identity, Color Palette | palette anchors in every prompt, CTA and type colors, the world of a story; UGC uses brand colors only as subtle accents |
| Logo, icon (Main logo, variations, assets) | end cards and statics, exactly as supplied, never redrawn |
| Screenshots (assets) | every phone screen and UI insert, identical word for word |
| Mascot | only when the kit has one; never invented |
| Markets & Languages | the persona's market, the spoken language and accent, which kit or section per market for translation |
| Must Include / Must Exclude | hard rules in every plan and prompt |
| Core Product Narrative | the arc of the ad and the place of the app and the proof in it |

### 6. Truth and brand safety

- **Claims only from the kit or the user:** no invented numbers, ratings, reviews, durations of use, results, prices, offers, awards or press. AI-generated people are never presented as real customers or real experts; testimonials only from real reviews.
- **Forbidden claims are enforced absolutely**, in every line, caption, visual, VO and ad copy, including words that only become a forbidden claim in translation. If the user asks for one: say once that it is on the kit's forbidden list and leave it out, unless the user confirms the kit is outdated (then offer to update the kit).
- Brand safety (Lyra's System Preamble): no profanity, no political statements, no unsubstantiated health claims, no competitor disparagement.
- A demo brand's invented facts stay inside its own ads and are never used as proof for a real brand.

### 7. Conflicts and gaps

- **The user's words win over the kit;** name the conflict in one line ("The kit says calm and ironic; you asked for loud and hype: going with yours").
- **Sources disagree** (the app's UI is blue, the kit's main color is violet) → say it and ask which wins; default: kit colors for backgrounds, type and CTA, the screens exactly as they are.
- **A gap** is filled by asking or by a marked hypothesis, never from a competitor's ad and never from imagination. No approved claim → no claim. No real review → no review card. No screenshots → look on the store pages first, then ask (a screen recording works too); still nothing → no readable screen. No logo or icon → the store page and the official site first, then ask; never generated. No mascot → a person, an object or an original illustration.

### 8. Feed learnings back

After a test, what was learned belongs in the kit: a winning pain, segment, hook type or angle; a losing one; new customer words; a corrected fact. Offer the update in one line ("Add 'exam-week brain' as a proven pain for Students?"), and on a yes update the kit (Step 5 route) and the "Pain map" note. Never change a kit silently, never remove a forbidden claim without the user.
