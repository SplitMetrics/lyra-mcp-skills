# Steps 6 and 7: run, put it back, report

## Step 6. Run and put it back

1. **Pre-run check** (`lyra-workflow-steps` Step 5) before every run: connections, references, frames, settings, valid nodes, inputs ready.
2. `run_node` in run order; `get_run_results` until done; never `run_node` on a running node.
3. **Compare before going on.** After an edit or a new take, look at the new result next to the old one (Step 2 → Images, point 4; for clips, frames at the same times). Only then run the nodes after it. Without a browser, ask the user to compare, or run `lyra-result-check` on that part.
4. **Pin the new result.** After a rerun the node holds old and new results. Make sure every node after it uses the new one: on video nodes set `reference_result_image_uuids` or the frame's `image_result_uuid` to the new result (`lyra-workflow-steps` Step 7), then `get_workflow` to check it held. Then run the next node.
5. **Video Editor** (`lyra-video-editor`). Read `video_rendering_composition` first and change only what's needed:
   - **the edit plays the result it was pinned to.** Each clip in the composition points to one result (`sourceNodeId`, `sourceResultUuid`, `assetUrl`). After a rerun, a new take or an edit node, the editor still plays the old clip: set the new result's `sourceNodeId`, `sourceResultUuid` and `assetUrl` (from `get_run_results`) on that clip yourself, then `get_workflow` to check;
   - the new clip in its place, at the same `startMs`; a different length → adjust its `trim` or `durationMs` and the clips after it, so the ad keeps its planned length and the cuts stay where the VO expects them; `canvas.durationMs` = the end of the last clip, or the render ends on black;
   - an insert clip: a node connected after the edit exists is not added on its own, so add it to the composition yourself (`assetUrl`, `sourceNodeId`, `sourceResultUuid`) as an overlay layer above the main video at the shot's `startMs`, its own sound muted if the main clip carries the sound;
   - music volume under the voice, muted clip sound, captions size 80 at 75% of the height: kept exactly as they were;
   - captions after a changed line: made again (`lyra-video-editor` → Captions) and checked against the new script;
   - after anyone opens the editor, the 5-second check (`lyra-video-editor` → Known behaviour).
   Then run the Video Editor.
6. **Failure.** A failed run → name it, one retry with a changed prompt or model and its credits (`lyra-workflow-steps` → Runtime failures).

**When to stop.** Two fix rounds on the same problem without a clean result → stop before spending again. One message: what was tried, the total spent on this fix so far, and 2–3 other ways (a simpler shot, another model, an insert or overlay in the edit, leave it for the designer, keep the best take so far). Run only on the user's pick.

---

## Step 7. Report

> Scene 3 fixed: five fingers, the rest of the ad unchanged (compared with the old frame: same face, light and pose). Video: {video url} · Workflow: https://app.lyra.splitmetrics.com/workflows/{uuid}. The fix cost {x} credits · balance {X}. New node "Scene 3: kitchen · fix: hand" (take 2 went on). The old image and clip are still there; say "go back" to switch.

- **Links by `lyra-workflow-steps`:** one video → the new Video Editor result + the workflow · one image → the new image + the workflow · several → the workflow only. Name the variation if the fix went into one.
- **Real spend:** balance before − after.
- **What changed,** in one line: the route, the new node or the old and new words, which take went on.
- **What was compared,** in one line (or that the user still has to compare).
- **Next step:** run `lyra-result-check` on the new render straight away (evals ≈ 2 credits, in the fix's price), only on the frames of the fixed part and the cuts around it, and the sound when the fix touched it (music volume, VO, a fade). No browser and no check skill → send the check list for the fixed part (Quality gates) and ask the user to look.
