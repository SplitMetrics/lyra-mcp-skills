# Step 3: find the problems

## Step 3. Find the problems

Go through every check. Each problem gets: **where** (the node label, in quotes), **what** in plain words, **why it matters**, **the fix**, and its weight:

- **Blocks** — the node won't run, or runs with something missing.
- **Wastes credits** — it runs, but spends on nothing or makes the wrong thing.
- **Confusing** — it works, but a person reading the canvas gets lost.

### Connections

| Check | How to see it | Weight |
|---|---|---|
| An edge to or from a node that no longer exists | edge uuid not in `nodes` | Blocks |
| A frame or reference set but not connected | `image_inputs_usage.first_frame / last_frame.node_uuid` with no edge from that node | Blocks |
| A pinned result that's gone | `image_result_uuid` set, the source node rerun or cleared (check in the browser) | Blocks |
| A video node that needs images but gets none | `use: frames / references`, no image edge in | Blocks |
| Frames chosen, but no frame set | `use: frames`, `first_frame` and `last_frame` both `null` (Lyra still says valid) | Blocks |
| An image connected to a video with no role | an image edge in, no `image_inputs_usage` on the video node: the model decides (most start from the image) | Confusing (say what will likely happen; offer to set frame or reference) |
| The Video Editor uses a clip from a node that is gone or disconnected | a clip's `sourceNodeId` not in `nodes`, or in `nodes` but not connected (all of them gone → the copied edit, Step 1.6: one line) | Blocks (that clip is a dead copy) |
| A node is connected to the Video Editor but not in the edit | edge in, no clip with that `sourceNodeId` | a paid node: Wastes credits (paid, not used) · an upload: Confusing (often an optional logo or screenshot slot) |
| A text node connected by accident | a script, brief or note-like text feeding a generation node it shouldn't (its text becomes the prompt) | Wastes credits |
| Two prompts fight | the node has its own prompt and a text node feeds it too, with different content | Wastes credits |
| A dead end | a paid node that feeds nothing and isn't a final output. Final outputs: every Video Editor; in a creative with no Video Editor, the last image or video nodes. In a creative that has a Video Editor, a clip, voiceover or music with nothing after it is a dead end | Wastes credits (ask: an alternative take kept on purpose?) |
| An island | a group of nodes connected to nothing else on the canvas | Confusing (ask: kept on purpose?) |
| Wrong order | scene, card or hook numbers in the labels out of order along the edges ("Scene 3" feeds "Scene 1 · clip"), or clips in the edit not in the order of their numbers | Confusing or Wastes credits |

### Invalid nodes

**`is_valid: true` is not enough.** Lyra's check misses a lot: an upload with no file, a node with no prompt, and a setting value the model doesn't list (e.g. `duration: -1` on Seedance 2.5, which takes `"adaptive"`) all come back valid. Check every node against `list_node_configs` yourself.

| Check | How to see it | Weight |
|---|---|---|
| `is_valid: false` | read `validation_error` and translate it ("no resolution set", "this model doesn't take a last frame") | Blocks |
| A model Lyra no longer offers, or a setting not in `list_node_configs` | compare `model_name` and every value with the model's allowed ones. When `list_node_configs` contradicts itself (Seedance 2.0: the description allows `-1`, the minimum says 4), mark it "unverified", not Blocks | Blocks |
| `credits: null` on a paid node | a setting is missing (e.g. no resolution) | Blocks |
| The model can't use what it's given | read the model's parameters in `list_node_configs`: references on a model with no `reference_images` (Kling 3 Pro, Veo 3.1 Fast, Sora 2) · frames and references together (Seedance: one or the other) · a last frame without a first frame · Veo 3.1 references with a ratio other than 16:9 or a length other than 8 s · a motion-control model without its reference video · a Sora first frame in another ratio than the video · a ratio set on a model that ignores it when a first frame is given (Kling) | Wastes credits (the input is ignored) or Blocks |
| Settings don't fit together | a 16:9 clip from a 9:16 frame · a clip shorter than its voiceover · music shorter than the video · the Video Editor canvas a different ratio or length than its clips | Wastes credits |
| A voiceover with no voice chosen | no `voice` in `data`: still `is_valid: true`, but the run fails with a generic "Internal error" (no default voice) | Blocks |
| A voiceover with no language chosen | no `language_code` in `data`, a `voice` set | Confusing (ask if that's on purpose) |
| The prompt says one thing, the settings another | "10-second" in the prompt, `duration: 5`; "vertical" with 16:9; "no music" with music connected | Wastes credits |
| A clip where someone speaks has no music ban | speech in the clip (a spoken line in the script or prompt, `generate_audio: true`) and no "no music, no background music" sound line: the model may lay its own music under the voice, which can't be removed (`lyra-video-ad-generation` → Reference C) | Wastes credits |
| Speech that doesn't fit the clip | the lines in the script (its text result) need more time than the clip's `duration` at a calm pace (~2.5 words/s) | Wastes credits |
| A prompt or script asks for something that isn't there | "use the provided voiceover script" with no voiceover node; "the logo from [Image2]" with one image connected | Wastes credits |

### Empty nodes

| Check | How to see it | Weight |
|---|---|---|
| An upload with no file, connected to something | no `files` in `data` | Blocks (or a blank layer in the edit) |
| An upload with no file, connected to nothing | no `files`, no edges | Confusing |
| A generation node with no prompt and no text fed in | no `prompt` in `data`, no text node edge in | Blocks |
| A text generation node with no prompt | it writes from its inputs only; say what it will write from | Confusing |
| An empty note, an empty section (a frame with no `node_uuids`), a User Text with no text | | Confusing |
| An ad with no app | no Brand Kit, no app name in any prompt, and the script talks about "the app" | Wastes credits (the ad sells nothing) |
| A placeholder left in a prompt: "[App Name]", "(app name)", "{product}", "<app>", "TBD", "XXX", "Lorem" | search every `prompt` and note, case-insensitive, even when a Brand Kit is assigned (the kit doesn't fill a placeholder in a prompt) | Wastes credits (the model draws or says the placeholder) |
| Markdown left in a prompt (`**`, `*`, `#`) | search every `prompt` | Confusing (the model may read the stars literally) |

### Nodes without a result

| Check | How to see it | Weight |
|---|---|---|
| A node never run | the browser shows no result; no clip in the composition | — (say it; it's the cost in Step 4) |
| A node waits for an input that has no result | its source has no result | Blocks (run the source first) |
| The Video Editor was never assembled | no `video_rendering_composition` in `data` | — (say it: the video isn't made yet) |
| The Video Editor's edit is empty, or holds old clips | no clips on the tracks; or a clip's `sourceResultUuid` is an older take than the one picked on the node (browser) | Blocks / Confusing |
| A failed run | the browser shows an error on the node | Blocks (the fix by base Runtime failures) |

### Inside the edit (when there is a composition)

| Check | How to see it | Weight |
|---|---|---|
| A placeholder clip left in the edit | a "Text" or empty clip with no content | Confusing |
| Clips overlap on one track, or gaps between them | `startMs` + `durationMs` of neighbouring clips | Confusing |
| The edit is shorter than its clips, or music shorter than the edit | `canvas.durationMs` vs the clips; the music clip's `durationMs` | Wastes credits (cut off) |
| Music too quiet or too loud | the music track's `volume` against `lyra-video-editor` → Audio | Confusing (ask) |
| An older take in the edit | the clip's length doesn't match the node's `duration` now | Confusing |
| Old asset links | asset urls on another domain (e.g. `muse.splitmetrics.com`) | Confusing (check they still play) |
| No end card, or one shorter than 1.5 s or longer than 3 s | the last clip or image layer and its `durationMs` | Confusing (ask; `lyra-ad-standard`) |
| The music or voice stops before the last frame | the audio clips end before `canvas.durationMs` | Confusing (a silent end card) |

### Canvas (by `lyra-workflow-layout`)

Only the points that make the canvas hard to read; full layout checks belong to the tidy-up (Step 7). Typos in notes ("Gerate"), leftovers in note text (`&nbsp;`, `**`, a STEP pasted twice: "Combine scenesSTEP 5"), steps missing, repeated or out of order, a note that names a node that isn't there (a "Generate Music" note with no music node), the editor called Composer in one place and Video Editor in another, step numbers in labels ("Image G/ STEP 2"), default labels ("Upload Image", "Image 1", "(copy)"), nodes outside any section, overlaps. All **Confusing**.

Sizes or languages built as extra nodes in the main variation: offer to move each into its own variation (the main keeps only the master).

### What a review does not judge

Whether the idea is good, the script is strong or a picture looks right is a creative opinion: give it only when the user asks, in a separate short block, or hand over (`lyra-result-check` to look at a finished video or image for defects, `lyra-fix` to repair one, the creative skill for a new angle). The Brand Kit: point out only a clear mismatch (another app's name in a prompt, a claim the kit forbids). **No Brand Kit** (`brand_kit_uuid: null`): say it in one line and offer in Step 5 to assign one (`list_brand_kits` → `assign_brand_kit`) or build it with `lyra-brand-kit`; assigning changes the workflow, so it waits for a yes like any fix.
