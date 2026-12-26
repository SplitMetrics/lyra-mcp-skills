---
name: lyra-short-drama
description: Writes short drama (micro-drama) video ads for mobile apps in Lyra, up to the beat sheet and its review, without generating anything - a hero from the audience heads for a moment that matters, falls until they quit, and the app is what turns the story right there; the win happens in front of someone, and someone else asks for the app. Concepts from the Brand Kit, a story from a brief or a synopsis, a re-skin of a live drama, product variants, a 60 s version or a recut, then the cold reads and a scorecard. Use for "a short drama ad", "a micro-drama / mini-series / story ad", "write a drama script for my app", "a 60 s story", "a 60–90 s cartoon story ad", "an animated story for my app", "a 2-3 minute story ad", "turn this synopsis into a script", "re-skin this drama for another app", "recut this drama to 60 s", or a story reference to adapt. Staging and the build in Lyra are lyra-short-drama-staging.
---

# lyra-short-drama

Writes the story of a short drama ad for a mobile app, from the brief to an approved beat sheet. A short drama is a tiny film about a person the viewer knows from their own life, who is close to losing their place with the people who matter, sinks until they quit, and then climbs back; the app is what flips the story at the very moment of quitting. A sales pitch, an interview or a review with a plot glued on is not a short drama. This skill stops at the story; staging it into generations and building it in Lyra is `lyra-short-drama-staging` (offer it when the beat sheet is approved). Splitting the two keeps script work cheap: iterating on a story never loads the production rules.

**Other skills.** The six blocks, CTA and end card, the words concept / angle / hook: `lyra-ad-standard`. The 8 steps of every build: `lyra-workflow-steps` (here only Steps 1–3 apply: context, concept, approval of the story). Openings to test on a finished film: `lyra-video-hooks`. Another audience or market on the same story: `lyra-audience-variations`.

**Fixed:** truth (the story is fiction, never a real customer; only the Brand Kit's features, claims, offers and timelines), the Brand Kit's forbidden claims, platform policy, the user's explicit choices. Everything else is a tool: when another choice serves the story better, take it and say why in one line.

## Start here

**Load first, before the quiz and before anything else:** the skills `lyra-workflow-steps` (the 8 steps, cards for every question, the character pick, the price) and `lyra-video-ad-generation` (the base video rules). Load them with the skill tool, not from memory; they hold the rules this skill builds on. Then read the files under "Always read" below, each at its step.

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- Step 1: `references/intake.md`, then the one picked profile in `references/formats/`
- Concepts: `references/concepts.md`; the story: `references/beat-sheet.md`
- Before showing the script: `references/truth-and-safety.md` and `references/review.md`
- The build: the skill `lyra-short-drama-staging`

## The laws of the format

Every story this skill writes keeps these. The rest of the skill is how to meet them.

1. **The app arrives at the drop, not before and not after.** The drop is the moment the hero visibly gives up (deletes the message, puts the pot by the bins, hands the role to someone else); if the app never came, the story could end right there, badly, and still make sense; the hero's hope is at its lowest. An app that arrives before the drop breaks the film, whatever else is good.
2. **The stake lives between people.** The problem (a dying plant, debt, an accent) only sets things off; what the hero can lose is how the family, the team or a partner sees them.
3. **Two goals.** An outer goal pushes the plot (get through Sunday's visit, pass the interview); an inner goal is what the viewer feels for (to belong, to be taken seriously). The ending settles the inner one.
4. **Muted, it still makes sense:** what people do, their faces, the cards and the captions tell it.
5. **We watch the win happen, and someone else watches it too;** nobody just announces it.
6. **The ending settles the fear the drop raised,** that one, not a general good mood. Questions may stay open in the middle, never at the end: it's an ad, not an episode (series: `references/formats/series.md`).
7. **Big situations, believable reasons.** Emotions are visible, a situation is clear in a second, and nobody turns into someone else without a reason we see.
8. **Someone else asks for the app at the end** ("what did you do?", "send me that app"), and the last frame belongs to the hero.

**The hope meter.** Each beat is scored from 0 to 10 by the hero's hope at that point. The hook jumps 4+ points against the next beat; act one falls; the drop is 0–1; after the app the line rises with no dip over 2; the last beat is 9–10. A beat whose score doesn't change gets cut or merged. Details and diagnostics: `references/building-the-story.md`.

## How to work

1. **Intake.** Brand Kit and pain map, the category sheet, the questions only the user can answer (length is always asked: up to 60 s, or a long film of 2–4 minutes). A synopsis is a brief: keep its story and lines, list the gaps and contradictions first. `references/intake.md`.
2. **Three concepts** that differ in who brings the app, where the hurt comes from and who sees the win; one recommended; each passes the novelty check against the brand's last ads. `references/concepts.md`.
3. **Build the story from its two ends:** the threshold and the deadline, then the drop at the threshold and the win across it, then the beats between, scoring hope as you go, then the lines. `references/building-the-story.md`, `references/people.md`, `references/lines.md`.
4. **The beat sheet** in the template, with the music cues. `references/beat-sheet.md`.
5. **Review:** the story check, three cold reads for a long film, the scorecard (0–20, with the Lyra build cost in it). Fix the must-fix items before sending. `references/review.md`.
6. **Hand over:** "The beat sheet is ready. Shall I stage it for Lyra? About N generations." Then `lyra-short-drama-staging`. A full cycle asked for → go on without asking.

Story shapes, tropes and the look: `references/structures-and-looks.md`. Why the format works and what the market runs: `references/why-it-works.md`. Truth, safety and platform rules: `references/truth-and-safety.md`.

## Formats

One way of writing, seven format profiles. The long film is the default when the user picks "long"; pick the profile from the quiz and the user's words, say it in the header of the beat sheet, and read only that profile (two when they combine, like a long film and its cutdowns).

| Format | What the user wants | Read |
|---|---|---|
| long-film | a film of 2–4 minutes or more (default "long") | `references/formats/long-film.md` |
| short-60 | up to 60 s, written for it from scratch | `references/formats/short-60.md` |
| cutdowns | 59 s, 30 s and a 10–15 s teaser cut from one film | `references/formats/cutdowns.md` |
| recut-60 | a 60 s version from finished footage, several openings | `references/formats/recut-60.md` |
| from-existing | a new story built like a live drama, a re-skin, a proven core, a competitor's mechanism | `references/formats/from-existing.md` |
| several-apps | one story produced once, two blocks swapped per app | `references/formats/several-apps.md` |
| series | 2–3 episodes or more, each a complete ad | `references/formats/series.md` |

## Gotchas

- **Evals after every stage:** images before clips, clips before the edit, then the final render; one line in the chat each time (`lyra-workflow-steps`, checkpoint 4).
- **The app before the drop** is the most common failure; the fix is a heavier fall, not a longer one.
- **The drop has to be lived:** at least 2–3 s with no words, then a visible quitting act. A 2-second shrug on the stairs is not a drop.
- **The app never reads as a list.** One feature, shown by what the hero does differently; no title cards with feature names, nobody reading the screen aloud, no "it does X and Y".
- **No countdown over the recovery** ("3 weeks / 10 days / Sunday") when the brief forbids timelines: viewers read it as a promise. Cards show practice or a non-numeric jump ("A few weeks later").
- **A story Lyra can't build is a bad story.** Up to 60 s: about 3–4 named people and 2–3 places; a crowd laughing at a table costs as much as a lead. Score it in the review.
- **Thin lines are under-played drama,** but every line must be an event; a messenger who explains the app is a VSL with actors.
- **The win in front of the people from the start:** a hook witness who never returns takes energy the story never pays back.
- **Never imitate phone UI** (notifications, OS buttons); the app's screen only from real screenshots, or turned away.

## Reference files

| File | Read when |
|---|---|
| `references/intake.md` | Step 1: the Brand Kit, the pain map, the category sheet, a synopsis as input, the quiz |
| `references/concepts.md` | Step 2: three concepts, the people choices, the novelty check, the concept card |
| `references/building-the-story.md` | Step 3: build order, the threshold, the hope meter, beat by beat from hook to the ask |
| `references/people.md` | writing the messenger, the source of hurt, a rival, the witness |
| `references/lines.md` | writing dialogue and narration |
| `references/beat-sheet.md` | Step 4: the template, music cues, the story check |
| `references/review.md` | Step 5: three cold reads, the continuity ledger, the scorecard |
| `references/formats/*.md` | the picked format only (table above) |
| `references/structures-and-looks.md` | story shapes and tropes in Step 3; offering the look (realistic or animated) |
| `references/why-it-works.md` | explaining the format, research, market examples, the reference teardown |
| `references/truth-and-safety.md` | claims, fiction frame, children, pets, platforms, AI labels |
