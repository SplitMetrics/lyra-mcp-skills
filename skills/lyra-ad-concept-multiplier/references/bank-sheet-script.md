# The source, the bank, the sheet and the script

## Step 1 additions: the source, the mode, the bank

1. **The source.**
   - **A Lyra workflow** (built with our skills, or the user's own): `list_variations` and `get_workflow` on the original. Read every prompt: the script note, the character, scene images and keyframes, phone shots, clips (camera, cuts, sound line, voice anchor, avoid line), VO, music, and the Video Editor's composition (the beat timings from `startMs` and `durationMs`).
   - **A finished video, the user's own ad** (a file or a public direct link): `create_upload` → `attach_upload`. Analyse it as in `lyra-copy-competitor-ad` Path 2 (frames every 3 s and at each cut, transcript with timestamps) and write its layer 2 production breakdown; layer 1 (Reference K there) is optional but names the mechanism in the team's terms. It is the user's footage, so a still of the person can be the identity reference.
   - **A concept card or a brief only** (mode A) → no source ad needed; angle 1 is built with the matching skill (base, UGC, UI), the next angles as variations of it.
   - **A competitor's ad** → `lyra-copy-competitor-ad`.
   Check `list_uploads` first.
2. **The proof.** Ask in the same message: is it a validated winner? Its numbers, if known (hook rate, hold rate, CTR, cost per trial, how long it ran)? What does the user think won? If the account has Lyra's analytics, use its labels as they are: **winner** or **near winner** (close to the best) can be a mode B base; **middle** or **loser** is not a base to patch but a starting point for mode A or a new concept; **early read**, **under-tested** or **not judged** prove nothing yet. Mode B on an unproven ad multiplies a guess: say it once and offer mode A, hooks first or a smaller round. Compare only ads of the same optimisation goal (installs with installs, purchases with purchases).
3. **The mode** (the question above, plain words, with a recommendation). Nothing in Steps 4 to 6 is written for both modes unless the user wants both rounds.
4. **Brand Kit and the pain map** (`lyra-brand-kit`; the pain map by `lyra-brand-kit`; several kits → ask which; never mix two). Read: audience and segments, pains in their words (fears, frustrations, desires per segment), objections, features, approved claims and proof, forbidden claims, offer, tone, must include / must exclude. Mark the original's angle and reason. No pains in the kit → 3 to 5 pain hypotheses to confirm, and keep moving in the same message.
5. **The bank** (user text node "Angle bank" in mode A, "Reason bank" in mode B), in the team's sheet format, one row per angle or reason:

   | ID | Concept | Angle (mode A) or reason (mode B), one line | Segment | Benefit · register | Bucket | Evidence | Closest ads · what's different | Flag for review | Mode A: mechanism · who · audience check · hooks planned | Mode B: situation · distance · hook line (words) |
   |---|---|---|---|---|---|---|---|---|---|---|

   - **ID:** mode A `C01-A1`, `C01-A2`… (the concept number and the angle number; A1 is the original's angle) · mode B `C01-A1-R1`, `C01-A1-R2`… (the angle stays, R is the reason; R1 is the original's).
   - **Benefit:** the one benefit of the app this row sells, a different one for every row until each is used ("simple checkout" is one benefit, however it is filmed). **Register:** emotional (how it makes them feel), practical (what it does for them), identity (who it makes them) or critical (what is wrong with what they do now); a round spreads across registers.
   - **Bucket:** **Adapt** (backed by evidence: the Brand Kit, reviews, research, past results) or **Explore** (no direct evidence yet, a bet).
   - **Evidence:** the source in a few words ("KB: day-14 drop-off", "Research 2026-10-18: r/loseit 'fed up of tracking'", "reviews: 'my roommate noticed'"); with Lyra's analytics, how many of the account's ads already back it ("3 ads, one a winner") and Lyra's tag verdict if there is one (ads with it get results for less, in the same goal).
   - **Closest ads · what's different:** up to 3 ads the account already ran that are most like this row, and what makes this one different. Nothing → drop the row. A similar ad that lost → say what is different this time.
   - **Flag for review:** what a person must check (a claim, a stat to cite, a sensitive topic, a real review needed).
   - Never repeat an angle or reason already proposed or already run for this account (check the project's creative repository and earlier banks), in any wording.

   Mode A, examples:
   > C01-A2 · desk workers who should move · Authority figure: a teacher gives movement as homework · students and parents · Explore · no direct evidence · flag: playful role, no claims · who: a teacher in a classroom skit · 5 hooks
   > C01-A3 · desk workers who should move · Myth-busting: a trainer shares what clients get wrong · goal-driven gym-goers · Adapt · KB: gym-goer pains · flag: none · who: a trainer, insider, no titles · 5 hooks

   Mode B, examples:
   > C01-A1-R2 · tired people who order takeout every night · Takeout eats half the pay · office workers 25 to 35 · Adapt · KB: "spending" in reviews · situation: the office kitchen at lunch, a sad sandwich, a banking app on the table · distance 2 · hook: "I tried every way to stop paying for takeout." (9)
   > C01-A1-R3 · tired people who order takeout every night · Meal apps are for people who already cook · people who tried recipe apps · Adapt · reviews: "finally not just recipes" · situation: the same sofa at 9 pm · distance 1 · hook: "I tried every recipe app made for real cooks." (9)
   > C01-A1-R4 · tired people who order takeout every night · The roommate notices she cooks now · people in shared flats · Explore · no direct evidence · situation: a shared kitchen at 8 pm, the roommate in the doorway with a delivery bag of her own · distance 3

   In mode B the angle (A1, a storytime confession) is the original's and stays in every row.

   8 to 12 rows. Recommend: mode A, 3 to 4 angles (2 to 3 for a first round); mode B, 3 reasons (2 to 4). One line why; at least one Adapt close to the original (safer) and one Explore further away (more learning).
6. **Intake quiz** (`lyra-workflow-steps` Step 1 format: one message, multiple choice, options from the Brand Kit, the recommended option first): the mode · which angles or reasons (with your recommendation) · how many (and in mode A, hooks per angle) · in mode B, the same person (default yes) · screenshots of any new feature · language · anything the brand doesn't want to say or show.

**Defaults (state, don't ask):** mode B for a validated winner, mode A for a concept card or an early concept · mode A: 2 to 3 angles × 2 hooks for a first round · mode B: 3 reasons + the original as control, distance 2, the same person · **one variation per angle or reason**, copied from the original, which stays Main and untouched · the same length, ratio, platform and models as the original · same music, CTA, offer and end card · real people: Seedance 2.5, references only, the original's resolution (720p by default), sound on · Nano Banana Pro for every image, 9:16, 2K.

**Recommended first run:** A. Images (mode A: each angle's person and scene; mode B: each reason's new situation). Images are cheap, and they show whether each one reads in one glance.

---

## Step 2 addition: the multiplier sheet

Before building, a user text node "Multiplier sheet", part of the concept the user approves.

**Mode A:**
1. **The concept card** (`mode-a-angles.md`) and the **lock list**: the Pocket (CTA, offer, end card), the brand look and palette, the length and ratio, the format family if the user wants one.
2. **One angle card per angle:** the angle in one line (mechanism, who, the point) · the person (character card, `lyra-ugc-video`) · the place and moment · the argument in one line (what this angle says that the others don't) · the spine with times (hook → the point → the app → CTA, by the base skill or the format's skill) · the feature it shows · the 3 to 5 hook ideas (one line each, approved before writing them out).
3. **The tree** (concept → angles → hooks) with codes, as above.
4. **Hypotheses:** one line per angle.

**Mode B:**
1. **Lock list:** what stays identical in every new ad, from the DNA: the angle, format, beat jobs and timing (about ±0.5 s per beat), hook mechanism, camera setup and moves, cut rhythm, the person, look and palette, audio role, voice anchor, music, CTA, offer, end card, length.
2. **Situation card** per reason: the reason · the moment (time, day) · the place with 2 to 3 lived-in details · the light source · props · the person's state and outfit · the feature and its screen. Name the place, props and actions concretely, the way Lyra's tag mapper reads them: a **scene** ("living room", "street"), **objects** with an attribute ("wooden box", "pink nail polish"), **actions** ("scanning a coin with a phone"). Mood words ("serene", "cosy") are not tags and count for nothing; they belong in the prompt's light and tone, not in the card's list of what changed.
3. **Beat sheet, side by side:**

   | Beat | Time | Job (locked) | Mechanism (locked) | R1 (control) | R2 takeout costs | R3 objection |
   |---|---|---|---|---|---|---|
   | Hook | 0 to 2.5 s | stop, name the pain | a physical drop + "I tried every…" | drops onto the sofa next to a delivery bag: "I tried every meal prep hack on TikTok." (8) | drops her head onto the office kitchen table: "I tried every way to stop paying for takeout." (9) | drops onto the sofa, phone up: "I tried every recipe app made for real cooks." (9) |
   | Old way | 2.5 to 6 s | the viewer's own failed tries | three tries, fast cuts, closer each time | prep boxes, a cookbook, frozen veg | a banking app at 50% spent, a coupon, a cheaper delivery app | a 40-step recipe, a list of spices she doesn't have, a video at 2x speed |
   | App | 6 to 10 s | the last try | screen turned toward her, one line | "This one plans dinner from what's in my fridge." | same | "This one starts from what I already have. Two minutes." |
   | Result | 10 to 13 s | result on the person | B-roll, a real plate | eating a real dinner at the table, phone face down | a lunch box from last night's dinner on the office table | the pan on the stove, the recipe app closed |
   | CTA | 13 to 15 s | soft tip | back to the selfie, smile | "It's free. Try it tonight." | same | same |

   Word counts per line within about ±10% of the original (never past ±20%, Lyra's Ad Variation limit); the same level of claims.
4. **Hypotheses:** one line per reason.

**Both modes, per angle or reason: Changed fields, Held constant, and a brief in Lyra's format.**
- **Label** each by its strategic idea ("Takeout costs", "Teacher's homework"), never "Variant A".
- **Changed fields:** every dimension that changes, from → to, concretely (Person: Nina, 28 → Ana, 34, a nurse · Place: the sofa at 9 pm → the office kitchen at lunch · Hook line: "…" → "…").
- **Held constant:** every dimension that does not change, listed one by one, not "everything else". In mode B this is the lock list; in mode A at least the Pocket, the brand look and the length.
- **Brief** (a user text node "Brief: C1A2" or "Brief: C1A1R2"), in the exact format of Lyra's Ad Brief node, so it reads like every other brief in the workspace: `aspect_ratio` (9:16, 16:9 or 1:1) · `elements_to_include` (the production blocks: voiceover, music, brand video asset… only what this ad needs) · then three sections with their labels written exactly: **Concept Hypothesis** (Statement · Concept angle, up to 100 characters: the concept and the angle in one phrase · Format type) · **Creative Direction** (Concept summary, 200 · Hook mechanism · Hook suggested text, 80 · Value proposition, 150 · Proof point, only a real one · Tone · Offer text · CTA text, 30) · **Visual Direction** (Format · Layout Description, 200 · Image Style · Color Palette Primary · Duration seconds · Must include elements · Must exclude elements). A field with nothing real for it is left out, never "N/A".

---

## Writing the new script

**Both modes:**
- **One angle or reason, one feature, one result** per ad. The CTA and offer stay identical (the Pocket); a specific CTA only when the offer is part of the angle or reason, named in the plan.
- **Hooks** follow `lyra-video-hooks` (the spoken line about 6 to 12 words, key word first; the on-screen text a second hook by `lyra-ad-standard`, marked for post).
- **Captions** are written to the new words, marked for post (Video Editor only, never in a prompt).
- Base pace about 2.5 words per second; speech ends about 1 s before the clip ends.

**Mode A:** each angle gets its own script on the concept's spine, in its speaker's voice, with its own argument. Within an angle, all hooks share one body; the body is written once and the hooks are cut onto it (hooks skill, mode A). Across angles, keep the length and the Pocket the same so the angles compare fairly.

**Mode B:**
- Beat by beat, from the beat sheet. Each line keeps its **job** and, where the shape is part of the mechanism ("I tried every…", "POV: …", a list of three), its **shape**; the words are new, built from the Brand Kit and customer words.
- **Timing contract:** the same beats in the same order, each within about ±0.5 s of the original, the same total length.
- **A beat that doesn't fit the reason** (an outcome reason has no "three failed tries"): give the beat new content with the same job and the same length (three moments of the tired morning before, three alarms snoozed), or drop that reason. Never break the timing contract or the beat order to force a reason in: that is mode A or a new concept.
