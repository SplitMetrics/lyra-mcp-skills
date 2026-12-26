# Steps 4, 5, 7, 8. Build, pre-run check, run and report

## Step 4. Build the workflow
1. `create_workflow` (or `use_template`, or the user's own workflow, or a variation of an existing one: Variations below), then `assign_brand_kit`.
2. Upload the assets the ad needs (`context.md` → Files): logo, app icon, screenshots, product photos, references. Never generate a logo, icon, store badge or UI.
3. Write every prompt (the base skill's prompt rules): brief, script or concept card, image and video prompts, voiceover text, music prompt. The script or concept card can go into a user text node (`create_user_text_node`) as a note for the user, connected to nothing. A user text node feeds its text into any node it is connected to, so keep this one unconnected (a Note on the canvas can't be connected at all, but the tools can't create one). The text doesn't keep the character consistent: consistency comes only from the character image connected as a reference, plus the anchors written into every prompt.
4. Create every node from the plan with its prompt, its model and settings from `list_node_configs`, and a label that says what it's for ("Scene 2: app demo", "VO: hook"), never "Image 1".
5. **Connect the whole graph now** (`connect_nodes`), so the workflow can run on its own with "run all": the person → every image and video node that shows them (reference) · uploads → every node that uses them · images → video · clips, voiceover, music → Video Editor **in playback order** · the approved ad → resize and translation nodes. Never leave connections "for after the user approves an image". **References** connect before anything is generated (checked in Lyra). **First / last frame** from a generated image needs that image to have a result first (an uploaded image can be a frame right away): on frame models, say in the plan that the frame link is made right after the image runs, and make it automatically before running the clip.
6. **Lay out the canvas now, as part of the build** (not later, not only when asked): read `lyra-workflow-layout` and follow its Build order, the sections the base skill names for this kind of ad, one STEP note above each (`create_note_node`). Never `organize_nodes` after the notes. Don't put the whole graph in one Section.
7. Check `is_valid` and `validation_error` on every node; fix with `update_node` using listed values.

## Variations, not new workflows
A new version of something that already lives in a workflow goes into a **variation of that workflow** (Lyra's **Create variation**), never into a new workflow, unless the user asks for a new one.
- **When:** a new version of an ad (another story with the same characters, another angle, hook, person, setting, length or language, a remake of a failed take), more room for another round, splitting the work, or the user asks for several variations.
- **How:** `create_variation` (it copies the whole canvas: nodes, connections and results) with a clear title ("D2 · Dan's turn") → `switch_variation` to it (the tools and runs work on the main variation; Lyra also renames the workflow after it) → `delete_node` the nodes this version doesn't need → update the prompts and add the new nodes → connect → pre-run check → run. Nodes kept as they are keep their results and cost nothing (characters, places, the end card clip). The variation keeps the canvas layout: update the section titles and labels that name what changed (`lyra-workflow-layout`).
- **Check the Video Editor right after `create_variation`:** in a new variation the edit can come out empty or pointing to old results (opening the editor there deletes the tracks), and pinned first / last frame results can be cleared. Read the composition and the frame pins, and rebuild them by `lyra-video-editor` before any render.
- Deleting inside a variation you just made for this version is part of the build and needs no extra ask. Never delete in the original variation or in one the user made.
- **Report:** the workflow link, the name of the variation with the new version, and that the original is untouched in its own variation (to show it again: `switch_variation`, which renames the workflow back).
- **Images:** new statics, sizes or languages can stay in the same variation as new nodes, one Section per set, unless the user asks for a separate workflow or the canvas gets crowded; then a variation, as for video.
- **Open canvas:** before editing an existing workflow through the tools, ask the user to close its tab or switch away (an open canvas can write its old state over the tool edits), and tell them when it's safe to open it again.

## Step 5. Pre-run check
Right before **every** stage of runs (the first run, each next stage, reruns, follow-ups); nodes started together share one check. The canvas changes between build and run: the user edits it, and an edit on the canvas can drop or overwrite connections. A run with a missing input spends credits for nothing, so never trust what you built a few minutes ago.
1. `get_workflow` now, not from memory (once for the stage; for waiting on a run use `get_run_results`).
2. Compare it with the plan: every planned edge (source → target) is there · every node that takes images has them as planned (`image_inputs_usage`: references or frames; a frame points to an existing result) · every node `is_valid`, no `validation_error` · no empty prompt · settings as planned (model, ratio, duration, resolution, count).
3. Lost or changed by accident → restore it (`connect_nodes`, `update_node`) and say it in one line ("the link Character → Clip 1 was gone, reconnected"). Changed by the user on purpose (their prompt, model, a node they added) → keep it and use the workflow as it is now; never overwrite their edits. Not sure which → ask before running.
4. Inputs ready: a node runs only when every node it takes from has a result. Never run a node with a missing input.
5. **References are really connected.** Every [ImageN] named in a prompt has its reference connected, in the same order in every node of the workflow (the same person is [Image1] everywhere); one source of the look for each hero, a hero object included (the plant, the product); an "after" image is made from the "before" image (the "before" connected), never on its own. A missing reference draws another person.
6. **Check the images before the clips, evals first.** Between the image stage and the clip stage the evals run on every image (end of this step); then Claude looks at every image it is about to animate (`get_run_results` and the browser): the person, the count of hands, which way the phone screen faces and what it shows, the object the line talks about in the frame. A defect is fixed on the image (cheap) before any clip is made from it (expensive). This is Claude's own look, not a question to the user. **Evals on every keyframe** before its clip runs: `evaluate_result` on the image, `get_evaluations` until done, a warning fixed on the image first (`../lyra-result-check/references/evals.md`).
   **Turn on automatic evals once, right after `create_workflow`** (they were in the approved price): `set_auto_evaluation_scopes` with `image`, `video` and `video_editor`; a new variation → check it with `get_auto_evaluation_settings`. Then after each stage read `get_latest_evaluations`: every node of the stage must be there; a node missing → `evaluate_result` on its result. The same gate stands between the clips and the edit, and after the final render.
7. **Canvas laid out** (`lyra-workflow-layout`): every node is in a section and every section has its STEP note above it, no stray or empty nodes. If not, lay it out first (free), and only then run. Nodes added since the last run (a fix, a cutdown, a new Video Editor) go into a section too.

After the build, tell the user once that the workflow is built and running and that they can edit any prompt on the canvas and rerun.

## Step 7. Run and report
1. `run_node` on every node whose inputs are ready, stage by stage in the base skill's order (video: sources → images → clips → Video Editor last; statics: sources → ads → sizes and languages). Pre-run check (Step 5) before each stage. Keep each `run_uuid` and `variation_uuid`; call `get_run_results`; while `in_progress`, call it again. **Never call run_node on a running node** (second paid run).
2. **Picking a result.** A node with several results: when the user names one ("take the second", "the first one"), set it yourself on every node that uses it; don't send the user to tick it in Lyra. On a node with `image_inputs_usage` (video nodes): `update_node` with its whole `image_inputs_usage` from `get_workflow` and one field changed: references → `reference_result_image_uuids: [picked uuid]` (or the other results in `exclude_reference_result_image_uuids`); frames → `first_frame` / `last_frame` = `{"node_uuid": source node, "image_result_uuid": picked uuid}`. The results' uuids and their order (first, second…) come from `get_run_results` of the source node's run. Then `get_workflow` to check it held, and rerun what comes after it (pre-run check first). Only when the node has no such setting or the tool refuses: ask the user to tick it in Lyra and say why. Without a pick, the next stage uses Lyra's selected result; say which one went on.
3. Run a stage only after its inputs have results.
4. **Finished means `completed`.** Poll `get_run_results` until every node of the stage is `completed` (or `failed`); a time estimate that has passed is not a result. Runs of up to 20 minutes happen: keep the status lines going and never treat a command that hasn't returned as done. The Video Editor renders only after every clip it holds is `completed`.

**When a build stops before the final.** Credits run out, a run fails twice, the user says stop, or the chat is about to end: add a note on the canvas, title "STATUS" (`create_note_node`, in the first section), with three lines: what ran (by node label), what didn't, and the next step with its credits. Say the same in the chat. The next session starts from that note.

**Time and progress.** Before the run, say how long each stage takes (images about 1 min, a video clip 3 to 8 min, a Video Editor render 1 to 3 min; use real times from this session when you have them). While waiting, one status line at each check ("2 of 4 clips ready, about 5 min left"); never go quiet through a long wait. On a failure, say what failed and what you do next in the same line.

**Showing results.** After a run is completed or failed, call `show_run_results` once for it: every stage with images (characters, keyframes, statics) and always the final video, so the user sees it in the chat without opening Lyra. Previews in the chat are small (300 px), so for a full-size look give the file's `browser_url`. Never paste signed file links.

**The final is easy to find.** Label the final node "FINAL · …" (the Video Editor of a video, the last ad set of statics), in the last rose section; in the report the final's link comes first.

**Links in every report.** Never only file links. Two kinds of link, nothing else:
- **Workflow:** `https://app.lyra.splitmetrics.com/workflows/{workflow_uuid}` (opens for anyone signed in to Lyra with access to the workspace; results in a variation: name the variation to open).
- **Result:** the file's `browser_url` from `get_run_results` (never the signed `url`).
- one video → the video link + the workflow link
- several videos → the workflow link only
- one image → the image link + the workflow link
- several images → the workflow link only
A video ad's final is the Video Editor result; clip links only when the user asks.

Report: the ad and what it is, the links, the spend and the balance, the canvas sections in order, which person went on and how to switch, "open the workflow to edit any prompt and rerun". The base skill has an example.

- Name failed nodes: label, what it was asked to do, why if known, the fix you suggest.
- When every node has a result, offer 2–3 next steps (new hooks, a new angle on the same concept, variants of the winner, other sizes, other languages).
- After the final result, run `lyra-result-check` straight away, without asking (its evals are in the approved price): it runs the evals on the result, opens it in a browser, checks the frames (and the sound of a video), and reports the problems with pictures and fixes. Never describe or grade a result you haven't seen; without a browser send the stage checklist (the base skill's quality gates) and ask what works and what doesn't. Refer to nodes by label, never by uuid.

## Step 8. Verify output quality
Check final assets, not only job status: completeness (every output, order, the six blocks of `lyra-ad-standard`) · message (hook, value, claims, offer, language match the brief) · visuals (continuity, correct UI and logo, no major defects; every letter on an image) · audio (words, voice, pronunciation, sync, no clipping) · delivery (duration, ratio, resolution, naming, final render) · variations (intended differences visible) · reusability (inputs editable). Use the base skill's quality gates. Suggest fixes only for identified defects, within authorized scope and cost.

## Follow-ups
- One change ("make her older", "faster music", "bigger headline"): `update_node` on that node, show the new prompt, pre-run check, rerun it and the nodes that depend on it (the rerun's credits in the same message, Step 6). The same node, never a new one beside it: a canvas that gains a node per try ends with hundreds of nodes and orphans nobody dares to touch. A test of another look (2D vs 3D, another price, another style) goes into its own variation.
- A new angle, persona, size or language: hand over to the matching skill.
- Never delete or overwrite results the user may want: a new version goes into a variation (Variations above). `delete_node` only inside a variation you just made for this version, or when the user asks.

## Runtime failures
See the base skill's errors reference. In short: validation_error → fix with listed values · run failed → name it, one retry with a changed prompt or model and its credits · in_progress → poll again · not enough credits → stop, show the balance and what's missing, offer cheaper (Step 6) · model refused content → tell the user, don't rephrase around it · file without public link → ask for a link or upload in Lyra.
