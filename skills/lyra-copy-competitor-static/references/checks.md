# Truth, naming, mistakes, checks

## Truth, rights and brand safety

- The competitor's static is a reference for analysis. Their image, illustration, photo, mascot, text and logo are never part of our ad, and never a generation reference.
- No competitor name, logo or product in our ad, and no comparison with them by name. A comparative ad that names a competitor is a legal question for the user's team, not a default; this is not legal advice.
- Their claims, numbers, ratings, reviews, user counts and awards are theirs. Ours come only from the Brand Kit or the user. Review cards and ratings only real and attributed; personalised data only as the app really produces it.
- No lookalike of their person, no copy of their mascot or characters, no copyrighted meme images or known meme characters, no copies of iOS, WhatsApp, Instagram or system UI (stylised bubbles and cards only).
- Formats and layouts are free to use; a specific illustration, photo or trade dress isn't. When in doubt, move further from the reference (mode B).
- AI people are creative scenes, never real customers (base Truth and disclosure); remind the user once, in the final report, about the platform's AI label for photoreal synthetic people.
- **Brand safety** (Lyra's System Preamble): no profanity, no political statements, no unsubstantiated health claims, no digs at the competitor even without its name. The Brand Kit's **forbidden claims are enforced absolutely**, in every headline, bubble, row, card and CTA, even when the reference makes that claim; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated. No body before/after for health or weight-loss apps, even if the reference has one.

---

## Deliverable and naming

1. Section "Reference": the uploaded reference(s) (analysis only), "Reference teardown" (one per reference), "Pattern sheet" (several references), "Transfer map" with the Brand Kit sheet, the new texts and the side by side.
2. A "Concept card" per concept.
3. All planned uploads, persona or product shots, the new statics (remake and/or adaptation), carousel cards, and the variants the user picked.

Name every final by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`), with the visual subject, mode and reference after the format: `Parla_LearnersCantSpeak_ChatPOV_Static-Chat-CopyRemake-R1_H1_4x5_EN_v1`. Carousels add `-Card{n}` after the format; variants count up `v` and say what changed (`v2-Headline`, `v3-Persona`). Several references: `R1+R2` when the concept comes from the pattern. The competitor's name stays out of the code; `R1` points to the teardown note.

---

## Common mistakes (copy static)

| Mistake | Prevention |
|---|---|
| Prompt written before the reference is understood | Teardown first, then the Brand Kit, then the questions, then the map, then the prompt |
| Brand Kit skipped "because it's a close remake" | Step 1b in both modes; every name, pain, feature, claim, offer and color from the kit |
| Several kits, one picked silently or two mixed | Ask which kit; one kit per ad |
| Gaps in the kit filled from the competitor's static | Pain hypotheses, no screen, no claim, no review card |
| Modes asked as an abstract choice | Both modes and 2 to 3 variations told with the kit's real name, audience, pain and offer |
| Layout described by impression ("text at the top") | Measured zone shares in the layout map, copied into the prompt |
| Small text guessed | Crop and enlarge, or ask for a sharper original; "not readable" |
| Enums invented, claims paraphrased, ad copy overriding the image | Reference L exactly; the image first; ad copy only for gaps |
| A carousel analysed as one image | One JSON per card + the card list |
| Elements stitched from several competitors | Pattern sheet; the shared mechanism executed once in our look |
| The competitor's image connected to the generation node | Analysis only; layout in words, a neutral wireframe if needed |
| "Like the reference" or their name in a prompt | Self-contained prompt from our layout map |
| Their headline lightly reworded | Same job, new words; rewrite test on every block |
| Their mascot redrawn, their palette and typeface kept | Our mascot, persona or object; brand palette; look test at thumbnail size |
| Their stats row, rating or review reused with our name | Real data from the kit only; otherwise the slot becomes a real screen or a result |
| Fake chat presented as a real conversation, iOS or WhatsApp look copied | Stylised generic bubbles; fictional, never claimed as real |
| Copyrighted meme image or known meme character | Original format only |
| Static from a video with no headline or CTA | Add the video's on-screen hook text and the kit's CTA line in clean zones |
| Remake drifts (zones moved, three extra lines) | Zone shares ±5%, block count and word counts kept; wireframe if it keeps drifting |
| Adaptation loses the hook mechanism | Keep the bet, the hook mechanism and the reading order |
| Text not checked letter by letter | Base rule: every word with the user; a failing block → clean zone for the designer |
| Variants changing several things at once | One variable per variant, held-constant list |
| Competitor's name in the node label or the final's code | Teardown note only; `R{n}` in the code |
| Page link from Ad Library retried as a file | Ask for the image or a screenshot |

## Quality gates (copy static)

- **Stage 0 (teardown, Brand Kit, map, texts, prompt; Claude checks before sending):** the Brand Kit chosen and confirmed? Its sheet filled, gaps marked? Mode, variation and CTA picked by the user, told in the kit's terms? Layer 1 a valid JSON object by Reference L (exact names and enums, all required fields, `visual_summary` first, claims in the claim format, per card for carousels)? Layer 2 filled, the layout map measured? The bet in one line? Every zone mapped (keep, translate, drop), every "Ours" cell with its kit source? Pain and feature real for our app? Their claims dropped? Every block passes the rewrite test? Word counts fit (remake ±20%, adaptation the base budget)? Don't copy list written? The prompt self-contained, built from our map, no competitor image connected?
- **Stage 1 (sources: persona, product, phone shot):** the base Stage 1 checks; our persona clearly not their person; the screen identical to our screenshot word by word.
- **Stage 2 (the statics), side by side with the reference at phone size:** the same mechanism lands in half a second (remake: the same reading order and zones; adaptation: the same bet)? Every letter and number identical to the transfer map, nothing extra? Our palette, our subject, our type; nothing that still says "competitor" (a phrase, a mascot, a color, an illustration style)? Clear in one look what **our** app does? CTA from the kit? Trace check: every word, number, color and asset traced to the kit or the user, nothing from the forbidden list? Ratio and safe zones right? Plus the base Stage 2 checks (light, hands, logo, realism or style).
- **Stage 3 (variants, sizes, languages):** only the intended variable changed? Nothing cropped, headline and CTA in the safe zones, texts re-checked in every language, named with codes? AI label reminder given?

## After the test

A static that wins for a competitor is a hypothesis for us, not a promise: judge ours by our own KPIs (cost per result for the goal: trial, payer; CTR alone proves nothing; enough conversions before calling a winner). Say what won: the mechanism (the copy works → more on this bet: headline variants, personas, sizes, languages, an animated version) or not (the mechanism doesn't transfer to our audience → note it, try the other mode or another reference). Statics fatigue fast at scale (often 7 to 14 days): plan the next round. Save the teardown, the transfer map and the result to the project's creative repository, so the next copy starts from what the team already learned.
