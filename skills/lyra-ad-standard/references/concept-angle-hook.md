# Concept → angle → hook

Three levels of decisions, from the biggest to the smallest. Decide them in this order, and name each level before moving to the next. Jumping straight to a format and a hook, skipping the levels above, is the most common mistake.

| Level | What it is | Example (Parla, a fictional language app) |
|---|---|---|
| Concept | Who installs the app and why: segment + motivation + awareness level. The test hypothesis comes from it | Someone in their first month abroad is afraid to speak and doesn't know a solution exists |
| Angle | Through which mechanism and format the concept is told: myth buster, before/after, POV, confession, comparison | POV: your first week abroad and you rehearse a coffee order for ten minutes |
| Hook | The concrete first 2–3 seconds: frame + line + text | A girl frozen at the café counter, lips moving silently: "Okay, how do you say 'oat milk'?" |

One concept has several angles; one angle has several hooks. Every Lyra skill uses these words only in these meanings.

**Reason.** Inside a concept's motivation, the concrete reason to care: a pain, a desire, an objection, a moment, a feature. Keeping the wrapper (angle, format, beats, person) and changing only the reason is the multiplier's mode B. In hook work, "two different pains" means two different reasons. A new segment or a new motivation is a new concept.

## A set of concepts for a test

A test answers one question at a time, so one variable changes in a set and the rest is frozen and written on the card.

| What we test | Changes | Frozen |
|---|---|---|
| Who we sell to (New) | segment and motivation | format, length, ending |
| How we tell it (Better) | angle / mechanism | concept, actor, ending |
| What stops the scroll (More) | only the hook; the body stays the same | everything after second 3 |
| Same wrapper, new reason (multiplier, mode B) | the pain / reason | format, beats, line shape, actor |

## The concept card

Model: the "Concept DNA" node from diagnostic run 8. On every card:

- the hypothesis in one line: "we believe [segment] will install [app] because [reason]";
- awareness level, framework, format, execution, hook type, ending type (the variables test results are read by);
- LOCKED: what is frozen; CHANGES: what changes;
- the feature and the proof;
- the ending;
- the name for Ads Manager (below);
- the metric the result is read by: hook rate for hooks, CTR / CPI for concepts.

## Before writing a set

- Look at what already exists in the workspace (`list_workflows`): don't repeat angles without a reason. The recommended option is the strongest one **not yet made**.
- Take pains from reviews and competitors, not from the feature list.
- Name 3–4 segments, not one.

## The same words in Lyra's nodes

Lyra's own nodes use some of these words differently. Read them like this:

| Where | What it means there | In our words |
|---|---|---|
| Ad Brief node, field "Concept angle" (≤100 characters) | the whole idea being tested in one phrase ("UGC before/after with dermatologist endorsement and urgency offer") | the concept and the angle in one phrase, plus proof and offer if they matter |
| Ad Brief, field "Hook mechanism" | question, statistic, before after, social proof, curiosity gap, direct benefit, pain point, FOMO, shock value, trend riding, relatability, authority claim | the hook's mechanism; the same words (Before/After, Social proof, Authority) can also name an angle's mechanism |
| Creative Hypotheses node: `new_angle` | a new argument for the same people | a new reason (same wrapper) or a new angle (another way of telling), whichever the card describes |
| Creative Hypotheses: `new_persona` | new people with their own problem | a new concept |
| Creative Hypotheses: `new_concept` | a new format and story | a new concept or a new angle, by what changes: the people and their reason, or only the telling |
| Creative Hypotheses: `improve` | one weak element of a winner | a hook test or a one-element fix |
| Ad Variation node, single-variable mode | one dimension changes, every other is listed as held constant | one variable per test, as above |

## The name for Ads Manager

One template for every final, so a creative, its hypothesis and its numbers stay linked:

`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`

- **concept:** segment + motivation in CamelCase (`FirstPlantFear`, `StudentsCantSwitchOff`); a new reason in the multiplier's mode B joins it with a hyphen (`StudentsCantSwitchOff-ExamWeek`);
- **angle:** the mechanism, with the speaker if there is one (`POV`, `Confession`, `MythBuster`, `TeacherHomework`);
- **format:** the execution (`UGC`, `Voiceover`, `Cartoon`, `UIMotion`, `Static`, `Carousel`, `Drama3D`); a skill's own extras follow it after a hyphen (`UGC-P1` persona, `Carousel-Card3`, `CopyRemake-R1` reference, `Drama3D-75s-E2` length and episode);
- **hook:** `H1`, `H2`…; `H1` when only one opening exists;
- **ratio:** `9x16`, `4x5`, `1x1`, `16x9`; **lang:** `EN`, `ES`…; **v:** `v1`, `v2`… (a variant, a fix, a cut: `v2-59s`).

Example: `Parla_FirstMonthAbroad_POV_UGC_H2_9x16_EN_v1`. No competitor names in a name. If the Brand Kit or the workspace has its own naming template, it wins. Short codes on the canvas (`C1`, `A2`, `H3`, `R2`) stay as node labels.
