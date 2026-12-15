# Steps 3 to 5: what reruns, the plan and cost, in place or a variation

## Step 3. What reruns

Build the rerun list from the edges, not from memory: the fixed node (or the new edit node), then every node downstream of it, in run order.

| Fixed | Reruns |
|---|---|
| Character or persona image | every image and clip it feeds → Video Editor (big: check the variation line) |
| Keyframe or phone shot (edited) | the clip(s) that take it, re-pointed to the edit → Video Editor |
| Clip (new take) | Video Editor |
| Insert clip (new) | Video Editor (the insert laid in) |
| Voiceover | Video Editor (the new VO length checked against the clip) + captions |
| Music | Video Editor |
| Video Editor only | Video Editor (0 credits) |
| Static image (edited) | that image (+ its resized and translated children if agreed) |
| Carousel card | that card |

Nodes not in the list are not run. Their results stay and cost nothing. An edit node feeds the next node instead of the source: move the connection from the source to the edit (`disconnect_nodes`, `connect_nodes`), and keep the source on the canvas with its results. When the source fed the Video Editor directly, disconnect it from the Video Editor too, or its clip comes back into the edit (`lyra-video-editor` → Known behaviour).

---

## Step 4. Plan and cost: one question

One short message, one question (`lyra-workflow-steps` Step 3), with:
1. **What I found:** the node and why there ("the fingers are already wrong in the image 'Scene 3: kitchen', so I fix the image, not only the clip").
2. **What changes and how:** the before → after words, and the route: "an edit of the image, everything else stays" or "a new take of the clip, the pose and face may shift a little".
3. **What reruns:** the list from Step 3 with each node's credits (read from `get_workflow`, `lyra-workflow-steps` Step 6) and the total, next to the balance. A second take of an edit, if it may be needed, named with its price ("+23 if the first try changes her face").
4. For a shot inside a multi-shot clip: options A and B with their credits.
5. Variation instead of in place, if it applies (Step 5).

> Scene 3 · six fingers: the hand is already wrong in the image "Scene 3: kitchen". I edit only her right hand on Nano Banana Pro (five fingers, both hands on the mug), the rest of the image stays; then the clip reruns from it. Reruns: hand fix 23 (+23 if a second try is needed) · Clip 3 338 · Video Editor 0 = **361 credits** of your 40 120. Run it?

**Free fixes run straight away** (another existing result, a Video Editor-only change): say what you did and send the new render. Everything that costs credits waits for the yes. The yes runs the whole rerun list, including the second take of an edit named in the plan; don't ask again between stages unless the real cost is more than ~15% over (`lyra-workflow-steps` Step 6).

---

## Step 5. In place or a variation

`update_node` keeps every result already generated, a rerun adds new results next to the old ones, and an edit is a new node next to its source. So a fix of one or two nodes is made **in place**, in the variation the user is working in: the old results stay, and the user can go back.

Make a **variation** first (`lyra-workflow-steps` → variations: `create_variation` "{name} · fix: {what}", `switch_variation`) when: the user wants to compare old and new side by side · the fix touches many generation nodes (the character, the whole clip) · the user asks. Never edit a variation the user made for something else without saying so. Right after `create_variation`, read the Video Editor's composition and the frame pins: in a new variation the edit can come out empty or pointing to old results; rebuild it by `lyra-video-editor` before any render.

The old prompt is overwritten by an in-place new take: quote the changed words, old and new, in the report so it can be put back.

**Going back** ("go back", "the old one was better"): pin the old result again on every node after it (`lyra-workflow-steps` Step 7), or move the connection back from the edit node to the source; put the old words back in the prompt if it was changed (`update_node`); render the Video Editor again (free). The edit node stays on the canvas with its result unless the user asks to remove it.

**Open canvas.** Before editing through the tools, ask the user to switch their tab away from the workflow (an open canvas can write its old state over the edits). With a browser under Claude's control, move the tab off the workflow yourself while editing, then open the workflow again at the end to show the result.
