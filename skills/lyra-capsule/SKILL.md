---
name: lyra-capsule
description: Create and use Lyra capsules - reusable characters, settings, styles and other looks with reference images, a description and, for characters, a voice. Use for "create a character", "save this as a capsule", "give the character a voice", "use my capsule in this workflow", "use only some capsule images", or keeping one character consistent across ads.
---

# lyra-capsule

A capsule is a reusable look kept in the brand's library: a category (`character`, `environment`,
`setting`, `object`, `material`, `style`, `moodboard`), a name, a description, up to 10 reference
images, an optional preview image (its cover) and, for characters only, a voice. Use one whenever the
same character, place or style has to stay the same across scenes or ads.

## Find before you create

`list_capsules` with the brand's `brand_uuid` (search by name or filter by category). Lyra's Example
capsules come first and can be used but not changed. If one fits, skip to **Use a capsule**.

## Create a capsule

1. **Gather the inputs.** Category, name, description (looks, age, mood, materials; it is passed on as
   text and the preview is drawn from it) and reference images as `files`: each one is an `upload_id`,
   an `asset_uuid` or a generated `image_result_uuid`.
2. **Preview (optional, costs credits).**
   - `quote_capsule_preview` with `is_new_capsule` for the first preview, or with the `draft_uuid`
     for a later one (the same target you will generate with). Only a new capsule's first preview
     can be free; tell the user the price if it is not free and wait for their OK.
   - **Character only: ask the user for the preset.** Never pick one for them. `front_profile` (face
     front and profile), `face_full_body` (close-up plus full body), `turnaround_sheet` (front, profile,
     back, close and full), `full_breakdown` (turnaround plus expressions, clothing, accessories,
     materials), or none (`is_without_preset`, drawn from the description alone, which is then required).
   - First preview: `generate_capsule_preview` with `is_new_capsule`, `category`, description,
     `references` and the preset. Keep the returned `draft_uuid`: every later preview of this capsule
     passes it (with `category`) instead of `is_new_capsule`, and is charged. Never send
     `is_new_capsule` again for the same capsule.
   - `get_capsule_preview` until `completed` or `failed` (a failed preview costs nothing), then
     `show_capsule_preview` once and describe the image as well. Never paste its signed URL.
   - If the user wants changes, adjust the description, references or preset, quote, and generate
     again with the same `draft_uuid`.
3. **Character only: ask the user for the voice.** `list_voice_filters` gives the uuids for gender,
   age, language, accent and use case. Then call `show_voices` with filters that match the character,
   so the user can play the samples, and also list the names and traits in chat. Let the user pick.
   Skip the voice only if the user says the character will never speak.
4. **Save.** `create_capsule` with the fields, `voice_uuid` and `files`. If the capsule was previewed,
   always pass its `draft_uuid` (so its previews stay with it), plus the chosen `preview_uuid` to keep
   one as its cover. If it was never previewed, pass `is_without_preview` instead.

**Change a capsule:** `update_capsule` changes only the fields you pass. `files` replaces all
reference images, so use `add_capsule_files` to add some (e.g. images a workflow just generated). For
a new cover, `generate_capsule_preview` with its `capsule_uuid`, then `update_capsule` with
`preview_uuid`. `is_voice_removed` and `is_preview_removed` clear those fields. Workflows that already
use the capsule keep their own copy.

## Use a capsule in a workflow

1. `create_capsule_node` with `workflow_uuid` and `capsule_uuid`. It runs no model and copies the
   capsule into the node.
2. `connect_nodes` from the capsule node. By default it sends images and the description (as text) to
   generation nodes, only images to a talking head, and only the voice to a voiceover node, which then
   uses that voice. Pass `ports` (`images`, `text`, `voice`) to choose what one connection carries,
   e.g. images only when the description would fight the prompt. Connecting the same pair again
   replaces its ports. Into a video node, `role` sets `first_frame`, `last_frame` or `reference`; leave
   it out to let Lyra decide.
3. **Choose which files go downstream.** Every image is selected at first and all of them are passed
   on. When the user wants only some (one pose, one angle, one image as a video's first frame):
   - `show_capsule_images` (workflow + capsule node) shows the images numbered, each marked
     selected or not. Say how many there are and which are selected, and give `workflow_url`.
   - `select_results` on the capsule node with the chosen `image_result_uuids` from that view. The
     order matters: a frame role takes the first selected image, so put that image first.
   - Downstream nodes then get only the selected images.

## Rules

- Ask; don't assume: preview spend, the character preset and the character voice are the user's
  choices.
- Before `run_node`, check that the target node's `is_valid` is true after connecting.
- To keep a character consistent across scenes, feed every image and video node from the same capsule
  node. Do not re-describe the character by hand in each prompt.
