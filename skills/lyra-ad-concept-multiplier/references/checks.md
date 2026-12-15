# Truth, naming, checks, after the test

## Truth and brand safety

- **Every angle and reason is real.** A pain or desire from the Brand Kit (or a confirmed hypothesis), answered by a feature the app really has. One the app can't truthfully answer is dropped, however good it sounds. Explore rows are bets, not claims.
- **No new claims.** A new angle or reason never brings a new result, number or promise ("I lost 5 kg thanks to Mealwise"); claims stay at the original's level, from the Brand Kit only. The promise matches the store page and the first session.
- **No fake experts.** An AI person is never a real doctor, coach, advisor or reviewer: no titles, credentials, white-coat proof or professional advice (health, money, law). Authority angles are playful roles, insiders without credentials, parents and friends, or a real expert the brand works with, with consent. Remind the user once to turn on the AI-generated label (`lyra-ugc-video`, Truth and disclosure).
- Sensitive categories: health, sleep, fitness, finance ads promise no cure, weight loss, diagnosis or returns; no body before/after.
- No personal-attribute callouts to the viewer (Meta's personal attributes policy): the person speaks about their own life ("I'm on nights this week"), never "Are you anxious?". Check the current platform rules; this is not legal advice.
- Stakes, warning and fear angles and reasons use real stakes, no fear-mongering; myths and beliefs to break are true.
- No third-party brands: the old-way beat shows generic objects (a coffee cup, an energy drink can without a brand, "a recipe app"), never a competitor, a named product, a logo or readable packaging; no "if ChatGPT is your coach" style callouts of other products unless the brand's team approves. Occasions are generic (exams, a trip, the New Year), never a trademarked event.
- **Brand safety** (Lyra's System Preamble, `../lyra-video-ad-generation/references/brief-and-script.md`): no profanity and no political statements in any new ad (health claims and competitors are covered above). The Brand Kit's **forbidden claims are enforced absolutely**, in every line, caption, visual and VO; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.

---

## Deliverable and naming

1. The notes in the original's Sources Section: "Concept card" (mode A) or "Concept DNA" (mode B), "Angle bank" or "Reason bank", "Multiplier sheet".
2. One variation per angle or reason (titled with its code, the angle or reason, person or situation and language), with its changed images, clips, VO and Video Editor(s); the original untouched as Main, the control.

**Codes on the canvas** follow the tree: concept `C`, angle `A`, reason `R` (mode B), hook `H`: `C1A2H3` in mode A, `C1A1R2` in mode B; add `V{n}` for audience variations, and `ModeA` / `ModeB` when both rounds run. Node label: "Final: C1A2H3 · teacher homework".

**The Ads Manager name** follows the template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`). In mode B the reason goes into the concept part, since the angle stays: control `Mealwise_TooTiredToCook_Confession_UGC_H1_9x16_EN_v1` → `Mealwise_TooTiredToCook-TakeoutCosts_Confession_UGC_H1_9x16_EN_v1`; mode A: `Movely_DeskWorkersNeverStart_TeacherHomework_Skit_H3_9x16_EN_v1`.

---

## Common mistakes (concept multiplier)

| Mistake | Prevention |
|---|---|
| The mode not asked, or asked in abstract words | The plain-words question with the user's app and an exaggerated example of both modes |
| "Concept" or "angle" used in another meaning than the standard's | Concept = who and why, angle = mechanism and format, reason = mode B's pain or desire; say it in one line in the plan |
| Mode A: a new speaker quietly changes who the ad is for | The audience check per angle: same situation and goal, or a new concept by `lyra-ad-concepts` |
| Mode B on a middle or losing ad | Bases are winners or near winners; the rest start mode A or a new concept |
| A round of distance 1 reasons only, read by the platform as the same ad | Distance 2 or 3 when the round must refresh delivery |
| Rows that share a benefit, or all in one register | One benefit per row; spread across emotional, practical, identity, critical |
| No "closest ads" checked, so the row repeats what already ran | Closest ads and what's different in every row |
| A Lyra hypothesis card for a new video built as a variation of an old one | `new_angle`, `new_persona`, `new_concept` are invented videos (base skill); multiply them once they win |
| "Variant A", or "everything else stays" without the list | A strategic label; Changed fields and Held constant listed one by one |
| An angle or reason judged on click rate, install rate or CPM | Cost per result of its goal; click rate alone is clickbait, install rate is the store page, CPM is delivery |
| Mode A: hooks written before the angles are approved | Angles first, hooks after |
| Mode A: 20 videos built in one go, the budget gone | 2 to 3 angles × 3 hooks first; more for the promising angles |
| Mode A: an AI "doctor" with titles giving advice | Playful role, insider, parent or a real expert; no credentials, no advice |
| Mode A: the new person says the old script (that's audience variations) | Each angle has its own argument and script |
| Mode B: the DNA describes the topic, not the mechanism | The element table: mechanism vs content, the "would it work with another pain?" test |
| Mode B: the angle, format, beat order or hook mechanism changed "so the reason fits" | That's mode A or a new concept; pick a reason that fits the wrapper |
| Mode B: the person changed with the reason (two tests in one) | The same person; audience variations later |
| Mode B: the character node rerun, so the face changed | Keep the copied result; pass it as a reference |
| Nobody knows why the original works | Ask for numbers and the user's view; say once that an unproven ad multiplies a guess |
| Angles or reasons invented without reading the Brand Kit, or with no segment and evidence | The sheet: segment, bucket, evidence for every row |
| Only Adapt (safe) or only Explore (bets) | Mostly Adapt, one or two Explore |
| Three angles or reasons that are one reworded | Different mechanisms and speakers (A) or different reasons and situations (B) |
| An angle or reason the app can't truthfully answer, or a borrowed feature | One real feature per ad; no fit → drop it |
| The place chosen because it looks good | The pain moment picks the place |
| "Same scene, but in a library" in the prompt, so the old room stays | Describe the new place in full; the character image is only for identity |
| An old place, person, prop or line left in a node | `get_workflow` on the variation; search every prompt for the old one |
| Timing drifts, or the new VO is longer | Mode B timing contract (±0.5 s per beat, words ±10%); VO ≤ clip − 1 s |
| A new claim arrives with the angle or reason | Claims identical across all new ads, from the Brand Kit only |
| Music, CTA, offer or end card changed "for variety" | The Pocket and the music stay |
| The original edited instead of a variation | Original untouched as Main; `create_variation` per angle or reason |
| A variation copied from another variation | Always copy from the original |
| A competitor or brand named in the old-way beat | Generic objects only |
| "Are you exhausted?" in the hook | First person about their own life; situation callouts only |
| A competitor's ad used as the source | `lyra-copy-competitor-ad` first |

## Quality gates (concept multiplier)

- **Stage 0 (notes; Claude checks before sending):** the mode asked in plain words and picked by the user? Every angle or reason in the sheet with a segment, bucket, evidence and a one-line hypothesis, answered by a real feature? Really different? **Mode A:** concept card by the standard; each angle in one line (mechanism, who, point); each with its own person, place and argument; hooks only after the angles are approved; no fake experts; budget sized (angles × hooks)? **Mode B:** DNA element by element with why it works; situations derived from each angle's pain moment; lock list; beat sheet with the same jobs, order and timing, word counts about ±10%; the same hook kind and mechanism? Both: no new claims, no personal-attribute callouts, no brands?
- **Stage 1 (images):** mode A: each angle's person reads as that angle in one glance, natural, no titles or logos? Mode B: the same person as the original, the new situation reads at thumbnail size, the original's framing kept, no trace of the old place? Both: hands, phone and screen right (the screen identical to the screenshot)? No readable text? As phone-real as the original?
- **Stage 2 (clips):** mode A: each angle's body tells its own argument; the hooks of one angle cut cleanly into its body? Mode B: the beats and timing match the original, the same camera and cut rhythm, the same voice? Both: lines said right, the app name pronounced right, the person stable through the cuts? If [Video1] was used: nothing of the old place or words leaked in?
- **Stage 3 (finals):** mode A: the angles clearly different ways to tell one concept, the same Pocket and length? Mode B, side by side with the original: muted, the same concept; read, a different ad? Both: captions match the new words, the same music, CTA, offer and end card, 9:16, the original's resolution, planned length, named by the template, with its code on the canvas, AI label reminder given?

## After the test

- Launch the control and the new ads the same day, with the same setup and budget.
- Tag every ad with its concept, angle and hook (the codes), so results can be read **per level**: a good hook rate with a poor ROAS is a hook that works on an angle that doesn't convert, not a dead concept. Example: concept "freelancers afraid of tax season" × angle "Authority figure: a financial expert": hook rate ok, CTR decent, ROAS poor → the hook gets people in; this concept and angle pair doesn't convert them.
- Sort every ad into four groups: **Winners · Losers · Needs attention** (fatiguing, clickbait or borderline) · **Requires more data**. With Lyra's analytics, its labels and its pass mark decide: a changed video passes at least 20% below its base's cost per result, a new one 20% below the goal's usual cost (or below the video it started from, when that one is cheaper), read after 30 results in its first 14 days. Without them, judge each ad at 5,000+ impressions and by CPA / ROAS, as in `lyra-video-hooks` (After the test).
- **Judge an angle or reason on the cost per result of its goal**, never on one rate: it shapes the whole ad, not one step. The steps say where it works: opening (hook rate), hold (hold rate), click (CTR). Click rate alone never makes one good: high clicks with dear results is clickbait. Click-to-install depends on the store page, the same for every ad, so it says little about it. CPM is delivery, never its fault. Compare only within one optimisation goal.
- **Mode A learning:** which angle carries the concept → more hooks on it, the winning angle in mode B (new reasons in its wrapper), audience variations of it. **Mode B learning:** which reason sells → add it to the Brand Kit's pain map as proven; a losing reason in a winning wrapper is a clean "no" on that reason; every reason losing against the control → the original may have won for its reason, not its wrapper: go back to it with hooks.
- Expect few winners: about 1 concept in 10 becomes one, and a winner fatigues in about 4 to 8 weeks (Singular benchmark, quoted by the team). A wrapper carries several rounds of reasons; when two rounds in a row stop beating the control, it is tired: time for a new concept.
- Save to the project's creative repository: concept, angle, reason, mode, hook, segment, bucket, evidence, hypothesis, result, so the next round (and the research agent) starts from what was learned.
