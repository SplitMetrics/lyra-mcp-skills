# The 8 steps: what is specific to statics

Every build follows the 8 steps in `lyra-workflow-steps` (context, concept and plan, one approval message with the cost, build, pre-run check, credits and run, run and report, verify), with its variations, two different people A and B (here called **Persona A and B**), picking results, links, follow-ups, failures, base prompt rules and common mistakes. Read it now. What follows is only what is specific to statics.

- **Step 1, the user picks the idea and the words.** Lyra's own nodes never ask and fill every gap with reasonable assumptions. For a static, run rounds 1 and 2 of `../../lyra-workflow-steps/references/quiz.md` (6–8 questions): the pain, the visual idea, the person or object, the headline written out in 3 versions, the CTA, the screenshots and logo; the copy is approved word for word. Sizes, model and style details are assumed and stated in the plan. The inputs: `statics-concept-and-look.md` → Inputs and defaults. The app card includes the brand colors (hex). Call `list_workspaces` and `list_node_configs` (models, ratios, resolutions).
- **Hard limits** to explain when a choice breaks them: transparent background on Nano Banana Pro, a ratio the model doesn't list.
- **Step 2, the concept** is the concept card (`statics-concept-and-look.md` → Concept and layout): hypothesis in one line, the visual idea, the layout map with every text in quotes, style and palette. A worked plan:

| # | Node label | Node · model · key settings | Inputs (role) | Stage |
|---|---|---|---|---|
| 1 | Concept card (note for the user) | user text | — | — |
| 2 | Logo | upload image | — | 1 |
| 3 | Screenshot: timer | upload image | — | 1 |
| 4 | Persona A: Mia · 21, student, grey hoodie | image · google/nano-banana-pro · 4:5 · 2K | — | 1 |
| 4b | Persona B: Dana · 32, platinum bob, leather jacket | image · google/nano-banana-pro · 4:5 · 2K | — | 1 |
| 5 | Ad C1: day-20 POV · 4:5 | image · google/nano-banana-pro · 4:5 · 2K | 4 (person), 3 (screen), 2 (logo) as references | 2 |
| 6 | Ad C2: proof shot · 4:5 | image · google/nano-banana-pro · 4:5 · 4K | 3, 2 as references | 2 |
| 7 | C1 · 9:16 + 1:1 | image resize · google/nano-banana-2 | 5 | 3 |

**One image by default.** A static ad is usually one Image Generation node that renders the whole ad: scene, person, phone with the real screen, headline and CTA. Add a separate source node only when: the same person appears in several images (carousel, a series, a later video) · the user wants to pick the face or the product shot first · the screenshot must sit in a phone shot that is checked on its own · a layout keeps failing and is easier in two passes (scene first, then text). Say in one line of the plan why you split or don't.

  Stages: **1** = sources (uploads, persona, product or phone shot; fast) · **2** = the ad images · **3** = adaptations (other ratios, other languages, variants). Cost from `models.md` → Credit prices, e.g. "≈ 181 credits · balance 47 424"; the approval question, e.g. "Do the 3 concepts, Nano Banana Pro 2K and ≈ 181 credits (of your 47 424) work for you? After your yes I build the workflow and run everything."
- **Step 4, canvas sections:**
  6. **Lay out the canvas now, as part of the build** (not later, not only when asked): read `lyra-workflow-layout` and follow its Build order, the same for one static as for twenty. Its sections for statics, in reading order: **Concept** (lime) → **Your app** (pink, when there are uploads) → **Persona / product** (violet) → **Ads** (rose, or violet when sizes follow) → **Sizes and languages** (rose); one STEP note above each (`create_note_node`); never `organize_nodes` after the notes. Inside them, by stage: **Sources** (concept card, uploads) → **Persona / product** → **Ads** → **Sizes and languages**. An upload sits next to the node it feeds.
- **Step 6, cheaper options:** fewer concepts, lower count, 2K instead of 4K, Nano Banana 2.
- **Step 7, run order:** sources → ads → sizes and languages. The final is the last ad set. Report example:
  > Coinly · statics · 3 concepts: done. Workflow: https://app.lyra.splitmetrics.com/workflows/{uuid} (3 ads, 9:16 and 1:1 each). Canvas: STEP 1 Concept → STEP 2 Persona / product → STEP 3 Ads → STEP 4 Sizes and languages. Spent {x} credits · balance {X}. Open it to edit any prompt and rerun.
  Next steps to offer: variants of the winner, other sizes, other languages, an animated version.
- **Step 8, what to check:** Check final assets, not only job status: completeness (every concept, ratio, language) · message (one promise, hook, claims, offer, CTA match the brief) · text (every letter, every number, hierarchy, nothing extra) · visuals (realism or the chosen style, hands, faces, logo and UI exact) · layout (reads at phone size, safe zones, one focal point) · delivery (ratio, resolution, naming) · variations (intended difference visible) · reusability (prompts editable). Use `statics-build-and-checks.md` → Quality gates. Suggest fixes only for identified defects, within authorized scope and cost.
- **Prompts for images:** concrete and renderable, things the model can show; settings (ratio, resolution, count) in node settings; exact on-image text in quotes; English unless the text must appear in another language. Errors: `errors.md`.
