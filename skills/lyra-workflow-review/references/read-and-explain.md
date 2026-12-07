# Steps 1 and 2: find and read the workflow, explain it

## Step 1. Find and read the workflow

1. **Which workflow.** A link `app.lyra.splitmetrics.com/workflows/{uuid}` → the uuid. A name → `list_workflows` with `search`; several matches → list them (title, last updated) and ask which. Nothing given → the most recently updated one, named in the first line so the user can correct it.
2. **Which variation.** `get_workflow` reads the main variation. If the user is asking about another one (`list_variations`), `switch_variation` only with their yes, because it changes which version Lyra shows and runs and renames the workflow after it; otherwise review the main one and name it.
3. **Read it now, not from memory:** `get_workflow` (nodes, `data`, `is_valid`, `validation_error`, `credits`, `estimated_generation_time`, edges, the Video Editor's `video_rendering_composition`), `list_workspaces` (credits), `list_node_configs` (models and allowed settings), and the Brand Kit if one is assigned (`brand_kit_uuid`; `null` = no kit, say so). There is no tool to read one kit by its uuid: find it in `list_brand_kits` (page through) by `uuid`.
   - **Which balance.** Lyra works in the workspace the user last selected, and `list_workspaces` doesn't mark which one that is (and can fail: "Could not load workspaces"). With a browser, read it off the Lyra sidebar: the workspace name at the top, **Credits** at the bottom. Otherwise: one workspace → its credits; several → name the one you assume ("balance in {workspace}") or ask once; never show a number from another workspace as "your balance".
   - **The Video Editor** is the node with `action: video_composer`, whatever its label ("Video Composer", "Video Editor", or a custom name).
4. **A big canvas.** A library canvas with many creatives can return 60 000+ characters and come back as a saved file. Read all of it (jq or a short script), never review from the part that fit. Count nodes by type first to see what you're dealing with.
5. **Several creatives on one canvas.** Split the graph into groups that are connected to each other (each usually ends in its own Video Editor or final images). Name each group from its section title or STEP notes. First send a short list: each creative in one line (what it makes, its node count, the number of problems found, its full rerun price), plus the nodes connected to nothing. Then ask which ones to review in full, and review each picked group as its own creative (Steps 2–5).
6. **Results and pictures.** `get_workflow` does not list each node's results, and no tool lists them without a run uuid. What `get_workflow` does show:
   - the Video Editor's composition: every clip on a track has `sourceNodeId` and `sourceResultUuid`; **no `video_rendering_composition` at all = the Video Editor was never opened or assembled**. Read the clips' ids only: a track has its own `sourceNodeId` too, which doesn't point to a node. **A copied edit:** a workflow made from a template (or copied) can carry the template's whole edit, with clip `sourceNodeId`s that are not nodes on this canvas and asset urls from the template's runs. None (or almost none) of the clip ids on the canvas → one finding, not one per clip: "the edit was copied from the template and shows the template's video; it needs re-assembling after this workflow's own runs". A clip id that is on the canvas means the edit used that node's result at some point, not that the node has a result now;
   - frames in `image_inputs_usage`: `image_result_uuid` (a pinned result) or `null` (Lyra's selected one);
   - uploads: `files` with the file's url and name; **no `files` = an empty upload**;
   - nothing else.
   For generated nodes, open the workflow in a browser signed in to Lyra (read only, nothing clicked): a screenshot after Fit view shows which nodes have an image, video or audio result; `get_page_text` returns the text results (the script a Video Script node wrote, with its scenes, timing and lines), every prompt, the count on each node ("x1") and the run history ("3 runs"). Read the text result before explaining what a script node makes. No browser → ask the user. Never write "no result" for a node you couldn't see: write "not checked".
7. **Open canvas.** Reading is safe with the workflow open. Before any edit later (Step 6), the workflow page must be closed: with a browser under Claude's control, move the tab off the workflow while editing and open it again at the end to show the result; otherwise ask the user to switch their tab away.

---

## Step 2. Explain it in plain words

Build the picture from the edges, not from the node list order (that is creation order, not run order).

1. **What it makes.** The last node(s): a Video Editor → one video ad of {length} s in {ratio}; image nodes with nothing after them → {N} images; several Video Editors → {N} videos (hooks, versions). One line.
2. **The run order.** Sort the nodes by their edges: sources first (uploads, scripts, text), then what takes from them, the Video Editor last. Group by section when there are sections (a frame's `node_uuids`), in the order of the STEP notes when they exist.
3. **Each step in one line,** in the user's words, not the tech:
   - what goes in and what comes out ("a photo of the heroine on the sofa → it becomes the first and last frame of the video");
   - the model in plain words, by its name in `list_node_configs` ("Nano Banana Pro, the most realistic image model", "Seedance 2.5, 15 s with its own sound");
   - what the user can change there ("her outfit is in this prompt").
4. **The user's own materials:** uploads, screenshots, logo, the Brand Kit, and what each one feeds.
5. **Text on the canvas.** Three kinds, say which:
   - **Note** (`action: note`, the sticky note with "Write a note..."): can't be connected to anything and never changes a generation. STEP notes and tips live here.
   - **User Text** (`user_text`, free): text written by a person. Connected to a generation node (image, video, audio, another text node), it goes into that node's generation as it is: say "this text feeds {node}". It still doesn't keep a character consistent by itself; that comes from the character image connected as a reference.
   - **Text generation nodes** (Video Script, Voiceover Script, Music Brief, Creative Analysis, Character Prompt, Text Split…: they have a `model_name` and `credits`): a language model writes a new text from the node's prompt and its inputs, and that text goes to the next node. The prompt on the canvas is the instruction, not the final words; the real text is the node's result. Rerunning it writes a new text.
   A User Text or text generation node connected to nothing is only for reading, like a Note.
6. **Short.** 5 to 10 lines for a normal workflow. Long prompts are summed up in a few words, never pasted. Text only, no diagram: the canvas already shows the connections.

> **Microphone UGC** makes one 10 s vertical UGC video with music.
> 1. **Script** (Video Script, GPT): from the brief (she taps her microphone once and says a 3-line testimonial) it writes the video's prompt.
> 2. **The heroine** (Image G/ STEP 1, Nano Banana Pro): her on a beige sofa in a sunny living room, holding a clip-on mic.
> 3. **Second frame** (Image G/ STEP 2): the same shot, her finger on the mic; made from image 1.
> 4. **The video** (Video G/ STEP 3, Seedance 2.0, 10 s with sound): starts on image 2, ends on image 1, speaks the script.
> 5. **Music** (lo-fi, 10 s) and **Video Composer** (the Video Editor): the clip with the music under it at 26%.
> (The edit was most likely copied with the template: the workflow was never updated after it was created. And the labels say STEP 3 for the video while the notes put image and video together in STEP 2: both go to Problems.)
