---
name: lyra-brand-kit
description: Brand Kit skill for Lyra - builds a mobile app's Brand Kit from whatever the user sends (brand book, deck, PDF, notes, website, App Store / Google Play link, logo, screenshots, past ads, reviews), writes it in the team's Brand Kit standard, fills it into Lyra, creates the first workflow with the kit assigned and the brand assets on the canvas, and holds the rules every Lyra skill follows to read and use a Brand Kit (app card, pain map, field-by-field use, claims, conflicts, updates). Use for "here's our brand kit", "fill the brand kit", "set up my brand in Lyra", "create a brand kit from our website / store page / deck", "onboard this app", "update the brand kit", "what's in our brand kit", "find the pains in the brand kit", or before any ad when no kit exists yet. All other lyra skills read the Brand Kit by this file.
---

# lyra-brand-kit

Foundation skill with two jobs. **Set up a brand:** the user sends whatever they have about the app; Claude turns it into a complete Brand Kit in the team's standard, fills it into Lyra, creates the first workflow, assigns the kit and puts the brand's assets on the canvas. **Use a brand:** every Lyra skill builds on the Brand Kit, and this skill is the one place that says how a kit is found, read, turned into an app card and a pain map, used field by field, and kept true. Open each reference only at the step that names it.

**Why it matters.** Generic ads come from missing product context. Lyra's nodes read the assigned kit, and every skill takes its person, pain, words, feature, claims, offer, tone, look and ending from it.

**Other skills, when you need them.** What every ad must have (hook, CTA, end card) and where assets come from: `lyra-ad-standard`. The steps of a build: `lyra-workflow-steps`. Canvas: `lyra-workflow-layout`, before the first `run_node`, also for the starter workflow.

**Fixed:** truth (nothing in the kit the sources don't support; no invented claims, numbers, reviews, prices or awards) · the user's confirmation before the kit is filled · logo, icon and badges only from official files, never generated · Lyra's limits. Everything else is a default: say why in one line when you do otherwise.

## The 6 steps (setup)

1. **Intake:** collect and read everything the user sent; research the store page and site if there's a link; **find the assets before asking for them** (icon, screenshots and preview videos on the store pages; logo, press kit and photos on the official site). → `references/intake-and-facts.md`
2. **Fact sheet:** sort what was found into facts, gaps and hypotheses; ask once for what only the user knows. → `references/intake-and-facts.md`
3. **Write the kit** in the Brand Kit standard (the exact headings, including **End card / packshot**), facts only, hypotheses marked. → `references/kit-standard.md`
4. **Approve:** the user sees the kit and the open questions, and says yes or corrects.
5. **Fill it into Lyra** (route by what this session can do) and check it with `list_brand_kits`.
6. **Starter workflow:** create it, assign the kit, upload the assets (logo, icon, screenshots, screen recordings, end card), add the Brand Kit notes, offer the first ads. → steps 4 to 6: `references/approve-fill-starter.md`

Steps 1 to 6 spend no credits: the starter workflow generates nothing.

## Using a kit (every skill)

Find the kit, read it fully every time (Forbidden Claims and Must Exclude sit near the end), keep an app card for the session, build the pain map, use each field for its job, keep truth, handle conflicts and gaps, feed learnings back: `references/using-a-kit.md`. In short: **the user's words win over the kit**, said in one line · **no approved claim → no claim**, no real review → no review card · **gaps are filled by asking or a marked hypothesis**, never from a competitor's ad · missing screens, logo or icon → the store pages and the official site first, then ask · the client's end card first, otherwise ours by the standard template.

## Reference files

| File | Read when |
|---|---|
| `references/intake-and-facts.md` | Steps 1 and 2: what to take from each source, finding assets, colors and fonts, real or demo brand, the fact sheet and the one question |
| `references/kit-standard.md` | Step 3: the Brand Description headings and writing rules, palette and asset fields |
| `references/approve-fill-starter.md` | Steps 4 to 6: approval, the fill routes and the check, the starter workflow, the report, updating a kit |
| `references/using-a-kit.md` | any skill using a kit: finding it, reading it, the app card, the pain map, field by field, truth, conflicts, feedback |
| `references/checks.md` | common mistakes and quality gates |
