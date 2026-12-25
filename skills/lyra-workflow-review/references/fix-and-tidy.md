# Steps 6 and 7: fix what the user picked, tidy the canvas

## Step 6. Fix what the user picked

Only what the yes covered, by the hands-off rule.

1. **Open canvas** (Step 1.7): tab off the workflow before editing.
2. **Variation first** if the fix is big or the user chose it.
3. **Make each change:** `connect_nodes` / `disconnect_nodes`, `update_node` with values from `list_node_configs`, `delete_node` only for nodes the user named. For a video node change the whole `image_inputs_usage` from `get_workflow` with one field changed (`lyra-video-ad-generation` → Step 7, Picking a result).
   **A video model to change** (the model can't take its inputs, or it isn't offered any more) → Seedance: 2.5 for people and speech, 2.0 for stylized, UI and exact frames; then HappyWan and the rest of the list in `../../lyra-video-ad-generation/references/models.md`; never Kling, Veo, Gemini Omni or Runway as the fix. A workflow that already runs on another model is described as it is and left on it unless the user asks to move it.
4. **A fix in a result** (six fingers, a warped logo, a wrong ending) → `lyra-fix`; a new person, angle or size → its variation skill. Say it in one line and hand over.
5. **Check:** `get_workflow` again; every fixed node `is_valid`, every planned edge there, nothing else changed (other prompts, settings, connections, picked results). Lost something by accident → put it back and say so.
6. **Runs** only on a separate yes with the price (Step 4), by the base pre-run check and run order.
7. **Report:** what changed, node by node, old → new in a few words; what's left; the link. Then open the workflow again for the user to see.

---

## Step 7. Tidy the canvas (on request)

Offered in Step 5, done only on a yes, by `lyra-workflow-layout`:

- **A template copy:** keep the producers' layout; fix the notes (typos, continuous numbers, colors, "Video Editor") and the labels; never Organize nodes.
- **The user's own canvas:** a full tidy-up moves every node, so do it in a variation by default ("{name} · tidy"), unless the user says "in place". Notes, sections, colors, labels and positions by the layout skill; connections, prompts, settings and results untouched.
- **Labels the user wrote** are renamed only when they break the pattern badly or the user agrees; list the renames before doing them.
- Finish with the layout skill's check list and a screenshot.
