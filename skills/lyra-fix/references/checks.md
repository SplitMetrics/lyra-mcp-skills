# Common mistakes and quality gates

## Common mistakes (fix)

| Mistake | Prevention |
|---|---|
| Changes one word and reruns the node, the whole image comes out different | One element = an edit of the result on Nano Banana Pro (Step 2) |
| Uses Lyra's `change_element_on_image` node | Always a new image node on Nano Banana Pro with the source connected |
| Calls it fixed without comparing with the old result | Compare face, pose, light, background, screen, text (Step 2 → Images, point 4) |
| One try, something else moved, sent anyway | A second take with the drift named, then pick the take where only the element changed |
| Rewrites the whole prompt for a one-word change | Replace only the words that cause the problem; anchors and the user's words stay |
| Fixes the clip when the defect is already in its image | Fix at the source: walk back along the edges (Step 1) |
| Reruns the whole multi-shot clip for one shot | Offer the insert clip first (Step 2 → Video) |
| Regenerates a clip for on-screen text, captions or a logo | Fix them in the Video Editor or as an overlay, for free |
| New take of a talking clip, the line or voice changes, music sneaks in | The same line word for word, the same voice, the no-music line; the reference video only when the lips must stay |
| The sweater fixed in one scene, still grey in the next | Every node that shows it, same words, compared with each other |
| Reruns nodes the fix doesn't touch | Rerun list from the edges only (Step 3) |
| Runs a paid fix before saying the price | Cost in the same question (Step 4); only free fixes run straight away |
| A separate question for the price | One message, one question |
| The next node still uses the old result | Pin the new result, or move the connection to the edit node, and check with `get_workflow` |
| A new clip of another length breaks the edit | Adjust trims and the clips after it in the composition |
| The new render still shows the old clip | Set the new result's `sourceResultUuid` and `assetUrl` on the clip in the composition |
| The insert clip is missing from the render | Add it to the composition yourself; a node connected later isn't added |
| Several changes in one edit, or each edit from the original | One change per edit, each from the best result so far |
| Captions, music volume or muted sound lost in the new render | Read the composition first, change only the clip |
| Reruns an unchanged prompt "for luck" | Change the prompt, a setting or the model; say what changed |
| Keeps spending round after round | Two rounds → stop, the total so far, other ways (Step 6) |
| Turns a new person or story into a "fix" | Fix or variation table; hand over to the variation skill |
| Grades the new result without seeing it | Look with a browser or `lyra-result-check`; otherwise ask the user with the check list |
| Three fixes, three renders | One fix round: all changes, one cost, one Video Editor run |
| "Go back" with nothing to go back to | Old results stay, edits are new nodes, old words quoted in the report |

---

## Quality gates (fix)

- **Before sending the plan (Claude checks):** the right node, at the source? Edit or new take chosen, and said what may shift? Only the asked thing changes, shown as before → after? A free route in the Video Editor checked first? The rerun list from the edges? Every node's credits, a possible second take, and the total next to the balance? A fix, not a variation? For a shot inside a clip, options A and B?
- **After each edit or new take:** compared with the old result: the change is there and complete · face, hair, pose, hands, framing, light, background, screen, logo and text the same · no bleed · the same element the same in every node that shows it.
- **After the render:** the asked thing is fixed · no new defect in the fixed part · the new piece sits in the edit at the right time, the cuts and the VO still line up · music, captions and volume as before · the planned length · the old result still there.

Pass = the user is happy with the fixed part and nothing else changed. A new problem in the fixed part → one more fix round with its cost (and the stop rule); a problem elsewhere that was already there → a separate fix, named as such.
