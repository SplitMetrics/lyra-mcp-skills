# Build order, templates and variations, the check, common mistakes

## Build order

1. **Plan.** The plan table (`lyra-workflow-steps` Step 2) gets a Section column; the approval message lists the steps in one line ("STEP 1 Script → STEP 2 Your app → STEP 3 Cast → … → Video Editor").
2. **Nodes and connections** as the creative skill says. Remove Claude's leftovers and empty nodes.
3. **Sections, in reading order:** `create_frame_node` per section with its nodes, its short title and its `background_color` (STEP 1 first, the Video Editor or the finals last).
4. **Notes:** `create_note_node` once per section: label "STEP N", the STEP text, the section's color, `above_node_uuid` = that section's frame.
5. **No `organize_nodes`** after this point. Optional, with a browser: place the sections on the column grid (Layout above) with the page script, reload to check it saved, close the page.
6. **Look:** with a browser, open the workflow, Fit view, screenshot, check the reading path and that nothing overlaps; without one, `get_workflow` and the check below.
7. **Check** (below), fix, check again.
8. **Report** the steps in the chat with the same words as the notes, plus what the user does next.

**This is part of every build, the first one included,** for statics, carousels and sizes as much as for video: the creative skill doesn't hand over the workflow until the sections, colors and STEP notes are there and the check below passes. No browser is needed for any of it.

---

## Templates, variations and the user's own workflows

**A workflow made from a template (`use_template`).** Keep the template's own layout: its notes and sections were placed by the producers. Fix the notes with `update_note` (typos, continuous numbers, colors from the code, "Video Editor", notes that no longer match their nodes). Never press Organize nodes there (no `organize_nodes`). Nodes Claude adds get their own section (`create_frame_node`) and note (`create_note_node` above it).

**Variations** (`create_variation`) copy the whole canvas with its layout. Keep it; update the notes and labels that name what changed. **A copied canvas with no sections or notes is laid out whole in the new variation** (Claude's own copy, so no question is needed), never only the new node; the original stays as it is, with a one-line offer to tidy it too. Each variation has its own nodes: lay out each one.

**The user's own workflow.** Don't rearrange or delete without asking; add Claude's nodes in new noted sections and offer the tidy-up in one line.

**Follow-ups on a workflow Claude built:** a new hook → a new note and section with the next STEP number, placed after the last step; a size or a language → its own variation (`create_variation`), laid out the same way there; the main variation keeps only the master.

---

## Check before handing over

`get_workflow` and a screenshot:
- [ ] Every node that isn't a frame or a note appears in exactly one frame's `node_uuids`.
- [ ] One note per section, above it, same color; STEP 1 to N continuous, in reading order.
- [ ] The script section is first (left, top); the Video Editor last (right).
- [ ] No empty nodes, no "unused" section, no one big note with all the steps.
- [ ] No "(copy)", "Image 1", "Upload Image" or empty labels; the editor is "Video Editor".
- [ ] Text cards (if any) are connected to nothing.
- [ ] Nothing overlaps; every section hugs its nodes (no big empty frames).
- [ ] All connections, prompts and results the same as before the layout.

## Common mistakes

- One big note with every step instead of a note per section.
- Organize nodes on a canvas with notes, or the script left wherever Organize put it.
- Frames created before the nodes are placed (they keep the old, huge size).
- An "unused" section full of empty uploads.
- Editing through MCP while the workflow page is open (the page saves an older canvas).
- STEP 0, gaps, repeats, "3&4"; a note that says one thing while the nodes do another.
- Step numbers in node labels; titles in a language the user doesn't use.
- `\n` typed into a note's `text` instead of a real line break.
