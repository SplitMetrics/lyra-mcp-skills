---
name: lyra-video-resize
description: The same finished Lyra video ad in another aspect ratio (9:16 to 4:5, 3:4, 1:1 or 16:9, for Feed, Stories, YouTube or another placement), each ratio in its own variation. Offers two ways as a card - A. crop the finished video in a second Video Editor (identical motion, 0 credits, edges lost) or B. generate it again in the new ratio on Seedance 2.5 with the master connected as a reference video (recomposed frame, close motion, costs credits). Use for "make this video 4:5", "a 1:1 version", "16:9 for YouTube", "the same ad for Feed", "resize the video", "other sizes of this video". Images go to lyra-image-resize.
---

# lyra-video-resize

Takes a finished video ad (the master, usually 9:16) and makes the same ad in another ratio. Nothing about the ad changes: the story, the shots, the words, the sound, the end card. Only the frame does. Open each reference only at the step that names it.

**Other skills, when you need them.** The 8 steps, the approval with its cost, variations, the five checkpoints: `lyra-workflow-steps`. Everything in the Video Editor (composition, captions, end card, render): `lyra-video-editor`. Models and their prices: `../lyra-video-ad-generation/references/models.md`. Safe zones per placement: `../lyra-image-resize/references/placements.md`. After every render: `lyra-result-check`. Another language as well: one Video Editor per language (`lyra-video-editor`), sizes after languages.

## Start here

**Load first, before the question card:** the skills `lyra-workflow-steps` and `lyra-video-editor`, with the skill tool, not from memory.

## The two ways (always offered as a card)

The user picks for each ratio; the recommended way goes first (`references/choose.md`). Each way built goes into its own variation of the master's workflow, named "{ratio} · crop" or "{ratio} · regenerated". The main variation keeps only the master.

| | A. Crop in a second Video Editor | B. Generate again in the new ratio |
|---|---|---|
| How | A new Video Editor on the same clips, the canvas set to the new size, each clip placed and scaled to keep the action in frame | Seedance 2.5 in the new ratio, the master video connected as a reference video, prompted to repeat it |
| Motion | identical, frame for frame | close, not identical |
| Frame | the edges are lost; a far ratio (9:16 to 16:9) loses most of it | composed for the new ratio |
| Credits | 0 (the Video Editor is free) | the clips' price again |
| Best for | nearby ratios (9:16 to 4:5, 3:4, 1:1) with the action in the middle | 16:9, or when the crop cuts a face, a hand, the phone or the text |

How to build A: `references/crop.md`. How to build B: `references/regenerate.md`.

## Fixed

- **It stays a video.** Every ratio ends as a rendered video from its own Video Editor, never a still or a single frame.
- **The master is never edited.** Everything happens in a new variation; the work ends with `switch_variation` back to the master, and the report names both.
- **In B, the reference video is a connection** (`connect_nodes`, reference role), never a URL written into the node's settings or prompt.
- **In B, never a first frame together with a reference video** on one node: the run is rejected.
- **Text, captions and the end card are laid again for the new frame** and its safe zones: never only scaled down from 9:16.
- **The Brand Kit is assigned to every new variation** (`assign_brand_kit`), not only to the master.
- **The report matches the canvas.** Before reporting, `list_variations` and `get_workflow` on each new variation: every variation, Video Editor and render named in the report exists there.
- **Evals after every stage:** images before clips, clips before the edit, then the final render; one line in the chat each time (`lyra-workflow-steps`, checkpoint 4).
- **Every ratio is checked** by `lyra-result-check`: faces, hands, the phone screen and every word at the new edges.

## Gotchas

- **Check the Video Editor right after `create_variation`:** it can come out empty or pointing at old results.
- **A master wider than the target** (16:9 to 9:16 or 4:5): a crop keeps about a third of the width. Recommend B; A only with a position set per shot. Check both edges of every shot for stray pieces of the old frame.
- **Edit Video must stay usable:** the new Video Editor keeps the clips connected, so the user can open it.
- **A crop that cuts a face or the phone in any shot** is a fail for A in that ratio: say it and offer B for that ratio.
- **The same sound:** voiceover, music and clip sound are copied from the master's composition with their times and volumes; nothing is regenerated for sound.

## Reference files

| File | Read when |
|---|---|
| `references/choose.md` | before the card: which way to recommend per ratio, the canvas sizes, the question card |
| `references/crop.md` | way A: the second Video Editor, placing each clip, text and end card for the new frame |
| `references/regenerate.md` | way B: the Seedance 2.5 node per clip, the reference video connection, the prompt, the new edit |
