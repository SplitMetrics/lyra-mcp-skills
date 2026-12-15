---
name: lyra-workflow-layout
description: Canvas layout for every Lyra workflow Claude builds or changes, in the house style of Lyra's templates - nodes grouped into sections in run order (a Section is a frame node), a small STEP sticky note above every section that says what happens there and what the user can change, the creative team's color code (lime the idea and script, pink the user's own app assets, violet generation, rose the result), a clear reading path (the idea on the left, the steps stacked in columns, the Video Editor on the right), clear node labels, no stray or empty nodes, and a final check. Use whenever a Lyra skill creates or edits a workflow (video, UGC, hooks, short drama, UI motion, statics, carousels, competitor copies, variations, concept multiplier, resize, translation, brand kit starter), and for "make the workflow clear", "tidy up the canvas", "sign the sections", "add notes for the user", "the canvas is confusing", "lay it out like the templates".
---

# lyra-workflow-layout

Helper skill for every Lyra skill. The other skills decide **what** to build; this one decides **how it reads on the canvas**. Every workflow Claude builds or changes is laid out by it, **before the first `run_node`**. **The goal:** anyone who opens the workflow (the user tomorrow, a teammate, a client) understands in ten seconds what it makes, in which order it runs, and where to change something by hand, the way Lyra's own templates read: colored sections in run order, each with a small STEP note. Open each reference only at the step that names it.

**Who decides what.** The creative skill decides which sections its creative needs (its "Layout" lines). This skill decides how they are placed, numbered, explained, colored, labelled and checked. The user's explicit wishes win over both. The steps come from `lyra-workflow-steps`.

**Fixed:** every node in a section · one STEP note per section · steps in run order · the color code · labels a person understands · no empty or stray nodes · each size and language in its own variation · Lyra's technical limits.

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- Every canvas: `references/path-sections-labels.md` and `references/build-and-check.md`

## How to work

1. **The house style and the tools** (how the templates are laid out, what the MCP tools can and can't do with frames, notes and positions): `references/house-style-and-tools.md`.
2. **The reading path, sections, the color code, STEP notes, standard sections per creative, node labels:** `references/path-sections-labels.md`.
3. **Build order, templates and variations, the check before handing over, common mistakes:** `references/build-and-check.md`.

## The color code (short)

Lime `#bef26480`: the idea and text to read (script, concept, hook bank, Text Split) · pink `#f9a8d480`: the user's own materials (screenshots, screen recording, logo, icon, end card, product photos) · violet `#c4b5fd80`: generation (cast, places, keyframes, clips, voice, music, resize, translation) · rose `#fda4af80`: the result (Video Editor, final ads) · slate `#cbd5e180`: kept for analysis, nothing runs (a competitor reference, brand notes).

## Gotchas

- **A template keeps its own layout:** fix its notes, never press Organize nodes there; Claude's nodes go into their own noted sections.
- **The user's own workflow:** nothing rearranged or deleted without asking; offer the tidy-up in one line.
- **Variations copy the whole canvas:** keep the layout, update only the notes and labels that name what changed.
- **Sizes and languages never go into the main variation:** each in its own variation, the main keeps the master.
- **Look before handing over:** Fit view and a screenshot when a browser is there; otherwise `get_workflow` and the check list.

## Reference files

| File | Read when |
|---|---|
| `references/house-style-and-tools.md` | how Lyra's templates read; what the tools can do |
| `references/path-sections-labels.md` | the reading path, sections, colors, STEP notes, standard sections by creative, labels |
| `references/build-and-check.md` | build order, templates, variations, the user's own workflows, the final check, common mistakes |
