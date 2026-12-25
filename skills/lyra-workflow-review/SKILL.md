---
name: lyra-workflow-review
description: Review any Lyra workflow and explain it in plain words - what it makes and in which order it runs, section by section - then find what is wrong (broken connections, invalid nodes, empty nodes, nodes with no result, dead ends, settings that don't match), price a full rerun and each part of it, and, if the user wants, fix the problems and tidy the canvas by lyra-workflow-layout. Read-only by default - in a workflow Claude did not build in this chat, nothing is deleted, moved or changed without the user's yes. Use for "review my workflow", "explain this workflow", "what does this workflow do", "why doesn't it run", "check my canvas", "is anything broken here", "how much to rerun it", "how much does this template cost", "audit this workflow", or a Lyra workflow link with a question about it.
---

# lyra-workflow-review

Reads a Lyra workflow the way a creative producer would. The creative skills build workflows, `lyra-fix` repairs one part of a finished ad, `lyra-workflow-layout` decides how a canvas reads; this one opens any workflow (the user's own, a teammate's, a template copy, one Claude built last week), says what it does, what is wrong with it and what a run costs, and only then offers to fix. **The goal:** the user sends a link and gets back, in one message, what this workflow makes, its steps in order, a short list of problems with a fix for each, and the price of running it all again or only a part. Nothing on their canvas has moved. Open each reference only at the step that names it.

**Other skills, when you need them.** Credits, pre-run check, picking a result, links, open canvas: `lyra-workflow-steps`. The creative rules: `lyra-video-ad-generation` (video), `lyra-static-image-generation` (images). What a finished ad should have (hook, CTA, end card): `lyra-ad-standard`. Canvas rules: `lyra-workflow-layout`. A defect in a result: `lyra-fix`; looking at a finished video or image: `lyra-result-check`.

**The hands-off rule (short).** A review reads; it does not change the workflow. In a workflow Claude did not build in this chat, nothing is deleted, moved, renamed, reconnected, rerun or tidied without the user's yes to that exact change. Big changes go into a variation. Never run nodes to check them. The full rule and what the tools do behind the scenes: `references/hands-off.md`.

**Fixed:** read before saying anything · plain words · every problem with its fix · prices from the nodes · never guess a result you haven't seen · the hands-off rule.

## How to work

1. **Find and read the workflow, explain it in plain words** (what it makes, section by section, the user's own materials): `references/read-and-explain.md`.
2. **Find the problems** (connections, invalid nodes, empty nodes, nodes without a result, inside the edit, the canvas, what a review does not judge): `references/problems.md`.
3. **Price a full rerun and each part, write the review message** with one question: `references/cost-and-message.md`.
4. **Fix what the user picked, tidy the canvas on request:** `references/fix-and-tidy.md`.
5. **Mistakes and quality gates:** `references/checks.md`.

## Gotchas

- **`switch_variation` renames the whole workflow** after that variation: say it before, offer to switch back after.
- **`delete_node` can't be undone** and clears the frame and reference settings that used the node; when in doubt, disconnect.
- **An existing workflow on another video model is described as it is;** any model change offered follows the order in `../lyra-video-ad-generation/references/models.md` (Seedance 2.5, Seedance 2.0, HappyWan, Flux 3 Max, then the rest), never Kling, Veo, Gemini Omni or Runway.
- **Inside the edit,** a missing end card, one outside 1.5 to 3 s, or music that stops before the last frame is flagged; sizes or languages in the main variation are offered a move to their own variations.
- **Creative opinions only when asked,** in a separate short block.

## Reference files

| File | Read when |
|---|---|
| `references/hands-off.md` | what may and may not be changed, what the tools do behind the scenes |
| `references/read-and-explain.md` | Steps 1 and 2: reading the workflow, the variation, results, the plain-words explanation |
| `references/problems.md` | Step 3: the problem tables with how to see each one and its weight |
| `references/cost-and-message.md` | Steps 4 and 5: prices, the review message and the one question |
| `references/fix-and-tidy.md` | Steps 6 and 7: fixing, tidying the canvas |
| `references/checks.md` | common mistakes and quality gates |
