# The house style and what the tools can do

## The house style: how Lyra's templates are laid out

Lyra's templates (Creators workspace, Templates) are made by the creative producers, and they all follow one pattern:

- **A reading path.** The script on the left, the work sections in the middle stacked top to bottom, the Video Editor on the right. The eye goes left to right, and top to bottom inside a column.
- **A small STEP sticky note above every section**, in the section's color, numbered in the order the user goes through it:
  - "STEP 1 · Check the script"
  - "STEP 2 · Insert a screenshot/video of your app."
  - "STEP 3 · Generate Image & Video"
  - "STEP 4 · Generate Music · You can create your own music and combine it with the video in the Video Editor"
  - "STEP 5 · Combine scenes"
- **Each note is short:** the step number, a 2 to 5 word action, at most one helper sentence. Plain instructions, no explanations of the tech. One note per section, never one big note with all the steps.
- **Color by kind of step:** lime for the script, pink for the user's own app assets, violet for every generation, rose for the final assembly.
- **One section per kind of work, with its nodes side by side**, flowing left to right inside it.

The templates also have slips that Claude's canvases never repeat: "Gerate", duplicate or missing step numbers, a STEP 0, "STEP 3&4", notes in the wrong color, "(copy)" and "Note (" labels, the editor called Composer in one note and Video Editor in the next, a "Generate Music" note in a workflow with no music node, empty leftover notes and empty upload nodes.

---

## What the tools can do (Lyra MCP, Nov 2026)

Re-check at the start of a build: tools change. **Everything below is done with the MCP tools; a browser is only needed for the final look (a screenshot) and for hand placement in a grid.**

| Need | How | Notes |
|---|---|---|
| A section | `create_frame_node` (workflow_uuid, node_uuids, label, background_color) | The label is the section's title, shown in one line above it. The frame is drawn around its nodes; if that would cover other nodes, Lyra moves the nodes into the frame **to the right of the rest of the canvas**. So create the sections **in reading order** (STEP 1 first): they then line up left to right. |
| Section color | `background_color` in `create_frame_node`, or `update_frame` later. Swatch names: **lime, pink, violet, rose, slate** = the color code below (lime → `#bef26480`, violet → `#c4b5fd80`, rose → `#fda4af80`, checked Nov 2026) | Width and height can't be set. |
| Add nodes to a section later | `update_node` on the frame: `{"node_uuids": [the full list]}` | The whole list. If the section must change size, delete the frame (its nodes stay) and create it again. |
| A STEP sticky note | `create_note_node` (workflow_uuid, text, label "STEP N", background_color = the section's swatch, **above_node_uuid = the section's frame**) | Lyra places it just above that frame. 240×200, Markdown text. Change it with `update_note` (text, label, color). Existing notes in a template are edited the same way. **`text` needs real line breaks, not the two characters `\n`** (they show as a literal backslash-n): check the returned `content`, fix with `update_note`. |
| Positions | No position tool. Sections created in reading order line up left to right in one row, notes above them: that is already a readable canvas. For the column grid (Layout below), a browser signed in to Lyra: a short script on the workflow page moves nodes through the canvas's own change handlers (`onNodesChange` with position changes, then `onNodeDragStop`); Lyra saves it like a drag | Keep the user's tab off the workflow while the MCP tools edit it, and close the page before MCP edits, or the page can save an older canvas over them. |
| Tidy automatically | `organize_nodes`, or the **Organize nodes** button | **Don't use it on a layout with STEP notes**, even though the tool's own description says to call it after a build. Tested 5 Nov 2026: it puts the unconnected Concept / Script section last instead of first and throws the STEP notes away from their sections. Only for a canvas with no notes, and then the notes are made after it. |
| A text card | `create_user_text_node` | A real text node: never connect it to anything, or its text feeds the next node. Not for STEP notes (`create_note_node` makes real notes). |
| Run one step | The **Run** button on a section's top right corner | Runs every node of that section. |
| Remove an empty or stray node | `delete_node` | Only nodes that hold nothing and feed nothing (an empty upload), or Claude's own leftovers; say which in the report. Anything with content: ask first. |
