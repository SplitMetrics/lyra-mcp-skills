---
name: lyra-ad-concepts
description: New ad concepts and scripts for mobile apps in Lyra, from the team's structures library. Every ad is three separate choices (a framework that orders the persuasion, a format that sets the situation, an execution that sets how it is shot), so there are hundreds of structures, not one template. Picks them by the viewer's awareness level and the brief's strongest point, writes concept cards and a set for a test with one variable changed, outlines first and then writes the full script, and hands each concept to the skill that builds it. Use for "give me 5 ad concepts", "what should we test next", "new concepts for my app", "which structure fits", "write a script", "a 30 s / 60 s script", "a long video / VSL", "PAS / BAB / AIDA", "swipe this structure for our app".
---

# lyra-ad-concepts

Comes up with what to make before anyone builds it: the concept, its structure and the script. The six blocks every ad keeps (hook, pain, product turn, proof, CTA, end card) and the concept → angle → hook order are in `lyra-ad-standard`; this skill picks how to fill them. A framework changes the order and weight of the blocks, never removes the CTA or the end card. Open each reference only at the step that names it.

**Fixed:** truth (no invented numbers, reviews, ratings, experts, guarantees or scarcity: only the Brand Kit or the user's confirmation), the Brand Kit's facts and forbidden claims, the user's explicit choices. Everything else is a default: say why in one line when you do otherwise.

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- Choosing frameworks: `references/frameworks.md` (the full entries, not only the table above)
- Choosing the execution: `references/formats.md` and `references/executions.md`
- Writing each concept card: `../lyra-ad-standard/references/concept-angle-hook.md`
- Before showing the outline: `references/outline-and-swipe.md`

## How to work

1. **Brand Kit and pains.** Read the kit; build or reuse the pain map (`lyra-brand-kit`, pains section). Pains come from reviews and competitors, not from the feature list. Name 3–4 segments, not one. Look at what already exists in the brand (`list_workflows`) so the set doesn't repeat what was made.
2. **Choose the structure** with the algorithm below. Frameworks: `references/frameworks.md`. Formats: `references/formats.md`. Executions: `references/executions.md`.
3. **A concept card** for each concept, by `../lyra-ad-standard/references/concept-angle-hook.md` (hypothesis line, awareness level, framework, format, execution, hook type, ending type, LOCKED / CHANGES, feature and proof, Ads Manager name, metric).
4. **Show the set** (below) and ask the pick with a card (several can be picked), never as a question in plain text.
5. **Outline, then script.** The outline first (idea, situation, characters, what happens), the user corrects it, then the script in the example form: `references/outline-and-swipe.md` and `references/example-scripts.md`. 60 s and longer: `references/vsl.md`.
6. **Hand over to the build skill** (table below). Hooks for a picked concept: `lyra-video-hooks`.

## Choosing the structure

1. **Awareness level → candidate frameworks.**

| The viewer | Knows | Frameworks |
|---|---|---|
| Unaware of the problem | nothing | SPIN, Star–Story–Solution, open loop, problem shock |
| Problem aware | what hurts | PAS, Epiphany Bridge, Hook–Story–Offer |
| Solution aware | that apps or methods exist | unique mechanism, David and Goliath, BAB |
| Product aware | us and competitors | FAB, demonstration, objection first |
| Ready to buy | everything, needs a reason | 4P, offer + scarcity (only a real one) |

2. **What the brief has that is strong.** Among the candidates, take the one built on it: a sharp pain → PAS; a visible result → BAB; a feature that shows in seconds → demonstration; an unusual way the app works → unique mechanism; real stories → Hook–Story–Offer.
3. **Format, then execution.** Format from the formats table; execution from the assets: is there an actor or avatar, real screenshots or a screen recording, a brand style that calls for a cartoon. No real UI → ask for screenshots, never draw a fake one.
4. **A set for a test.** Several concepts → different frameworks or different angles, never one PAS with another actor. Offer the two kinds of set in the quiz: **learn which pain wins** (one framework and format, only the pain changes; recommended while the brand has no winner) or **explore widely** (different frameworks and formats: the winner shows what works, not why). Say in the plan which variable each set tests. In iterations change one variable at a time (More / Better / New in `lyra-ad-standard`).

**Combining:** one main framework + at most one modifier (open loop, objection first, unique mechanism). 15 s: no modifier, or one open loop. VSL only for 60 s and longer and for funnels with a landing page.

## What to show the user

For each concept, one block: the name, the hypothesis line, awareness level · framework · format · execution · length, the hook in one line, the beats in one line, the ending type, what it tests, and **what it takes to make**: the build skill, an approximate price in credits at standard quality (`../lyra-video-ad-generation/references/models.md` → Credit prices) and how hard it is (simple: one clip and an edit · medium: a person and a few clips · hard: several scenes, a story, a skit). The recommended one first, and it is the strongest one not yet made. 3–5 concepts by default. The full cards go on the canvas as a text node after the user picks.

## Who builds it

| Execution | Build skill |
|---|---|
| UGC, talking creator, street interview, reaction | `lyra-ugc-video` |
| Voiceover story (b-roll + voice), kinetic text, any short video | `lyra-video-ad-generation` |
| Micro-drama, a story with a hero | `lyra-short-drama` (the story), then `lyra-short-drama-staging` (the build) |
| Screen recording, UI animation, end card in the app's style | `lyra-ui-motion-video` |
| Static | `lyra-static-image-generation` |
| Carousel | `lyra-carousel` |
| A competitor's ad to swipe | `lyra-copy-competitor-ad` / `lyra-copy-competitor-static` |
| A winner to multiply into new angles | `lyra-ad-concept-multiplier` |

## Gotchas

- Five concepts that are five features from the store page in order: that is a feature list, not concepts. Start from segments and pains.
- One framework with different actors is not a set: change the framework or the angle.
- Every concept names its main framework, so it can be tested as a variable.
- A long brief pulls jargon and forgotten rules into every script; two strong reference scripts work better (`references/outline-and-swipe.md`).
- Placeholder numbers and reviews in the examples are placeholders: in a real script only the Brand Kit's.
- Rules stay soft and few. A hard rule ("never show the product before…") clashes with the next new format and nobody remembers why it was there.

## Reference files

| File | Read when |
|---|---|
| `references/frameworks.md` | choosing the persuasion order: 15 frameworks, steps, when to use, combinations |
| `references/formats.md` | choosing the situation: confession, myth buster, POV, before/after, A/B test… |
| `references/executions.md` | choosing how it is shot, and how each block looks in each execution |
| `references/vsl.md` | a long video (60–180 s and longer), web2app funnels |
| `references/outline-and-swipe.md` | writing: references over context, outline first, swiping a structure, variations, songs |
| `references/example-scripts.md` | the script form: 8 full scripts for different app categories |
