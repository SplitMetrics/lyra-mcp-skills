# Node audit — full table (SKILL.md, Step 4)

Detail behind Step 4's checklist. The blockers are already summarized in SKILL.md; this adds the "how to see it", weights, graph-matching rules and one observed build.

`lyra-workflow-review`'s rule **"`is_valid: true` is not enough"** applies here harder than anywhere: some nodes come back invalid with a clear `validation_error` (easy to fix); at least one kind comes back **valid and still fails its run with no message at all**.

| Check | How to see it | What to do | Weight |
|---|---|---|---|
| No model on a generation node | `is_valid: false`, `validation_error: "settings.data is missing required keys: model_name"` — seen on `video_script`, `text_voiceover_generation`, `text_for_music_generation`, `audio_voiceover_generation`, `audio_music_generation` | `update_node` with a model `list_node_configs` lists for that node's type and action | Blocks |
| **Voiceover node (`audio_voiceover_generation`) with no `voice`** | `data` has `model_name` and **no `voice`**; `is_valid` stays **`true`**, no `validation_error`, nothing names the problem. The run then fails outright with a generic "Internal error, something went wrong" — no fallback to a default voice | `list_voices` (`search` by the brief's language or market); pick on language, accent, gender, age and description against the persona in the brief; `update_node {voice: "<uuid>", language_code: "<xx>"}`. Offer `preview_url` if the user wants to hear it | **Blocks** |
| Model arrived pre-filled (seen on the video-generation node) | `is_valid: true`, a `model_name` and settings (e.g. duration) nobody here chose | check against the base skill's Reference A and the brief's length; name it and the recommended alternative with the price difference (Step 5) | Wastes credits |
| No prompt on a text-generation node **that already has an incoming text edge** | no `prompt` in `data`, an edge from the brief node present | the edge is the **source material**, not the instruction — `video_script`, `text_voiceover_generation` and `text_for_music_generation` each need their **own** prompt saying what to write *from* that input (base Prompt rules) | Blocks |
| No prompt, no text edge in | no `prompt`, no text edge | write it from the brief (base Prompt rules / Reference F) | Blocks |
| A prompt that doesn't belong to this ad | content clearly unrelated to the brief, on a node you didn't write to | say what you found, ask before overwriting; verify prompt content even on nodes that look valid — backend-carried state isn't automatically trustworthy | Wastes credits |
| An upload with no file | no `files` in `data` (`upload_video` "Brand video asset" can be empty and still `is_valid: true` — an optional slot) | check the assigned Brand Kit for a brand video asset: it has one → attach it (`create_upload` → `attach_upload`); none → `delete_node` it rather than leave an empty node wired into the composer. The logo usually arrives attached from the Brand Kit, so in practice this is almost always the brand-video-asset node. Ask the user only if it's genuinely unclear whether the brand has one | Confusing if left empty |
| `credits: null` on a paid node | a setting is missing | set it — the node can't be priced until then | Blocks |
| Settings against the brief | duration, ratio, resolution vs. the brief's ratio and length | `update_node` with listed values | Wastes credits |
| Edges | brief → music brief → music · brief → voiceover script → voiceover · brief → video script → video · {logo, brand asset, music, voiceover, video} → composer | observed pre-wired correctly in every build so far; check anyway, `connect_nodes` whatever's missing | Blocks if missing |
| Composer arrives with an empty timeline | `video_composer`, ratio set, no tracks yet | normal — it absorbs its connected inputs on first run (Step 7) | — |

## Does the graph match what was approved?

The table catches a half-filled node, not the backend including or omitting the wrong node entirely. Check the graph against `elements_to_include` and the brief's `description` before Step 5:

- A node for an element the brief **excluded** (e.g. a voiceover node when `voiceover` was dropped) → name it and `delete_node` it; nothing has run, so there's no result to lose.
- Something the `description` clearly asks for that no `elements_to_include` value can express (a persona shot, an extra screen, a second scene) with no node in the graph → add it with the matching `create_*_node` tool and `connect_nodes`.
- Name every addition or removal in the Step 4 report; the user approved a brief, not a specific graph, and should see where the two diverged.
- Bounded by `delete_node`'s own rule: a node with actual content that doesn't trace back to an excluded element, or an upload the user did attach, is not this skill's to remove without asking first.

## One observed build (not a contract)

A 9:16 video hypothesis with `elements_to_include: [music, voiceover, logo, brand_video_asset]` came back as a `user_text` brief (filled, valid) · an `upload_image` logo (pre-attached from the Brand Kit, valid) · an `upload_video` brand asset (no file, still valid — deleted since the Brand Kit had none) · `text_for_music_generation` + `audio_music_generation` (label-only, no `model_name`) · `text_voiceover_generation` + `audio_voiceover_generation` (label-only, no `model_name`) · a `video_script` (label-only, no `model_name`) · a `video_generation` (pre-filled with a Kling turbo model, `duration: 5`, valid) · a `video_composer` with the ratio set and an empty timeline.
