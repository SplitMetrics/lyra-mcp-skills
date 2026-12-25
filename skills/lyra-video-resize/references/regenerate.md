# Way B. Generate again in the new ratio

The frame is composed for the new ratio; the motion is close to the master, not identical. Costs the clips' price again.

## Build

1. `create_variation` of the master's workflow, title "{ratio} · regenerated" → `switch_variation` to it. Check the Video Editor at once: empty or stale → rebuild from the master's composition (`lyra-video-editor`).
2. **One new video node per master clip**, Seedance 2.5 (the model's rules: `../../lyra-video-ad-generation/references/models.md`), labelled "Scene N · {ratio}":
   - aspect ratio = the new ratio; duration = the master clip's length; resolution = the master's (or the cheaper look first, if the user picked it); sound as in the master clip.
   - **The master clip connected as a reference video** with `connect_nodes`, reference role. Never a URL in the settings or prompt.
   - The same image references the master clip used (character, product, phone screen, keyframe), connected as references, so faces and UI stay the same.
   - No first frame on this node: a first frame together with a reference video is rejected.
3. **The prompt:** "Repeat the reference video [Video1] shot for shot in {ratio}: the same person, place, action, camera move, timing and spoken line. Compose the frame for {ratio}: {what fills the extra width or height, e.g. more of the room on both sides, the person's hands and the phone fully in frame}. Keep [Image1]… exactly." Write the spoken line word for word when the clip has speech.
4. **A still or keyframe in the new ratio is resized, never redrawn.** When a master still must change ratio (a keyframe with a face cut, an end card, a still the user approves first), run it through `../../lyra-image-resize/SKILL.md` (the Image Resize node, or a Nano Banana Pro recompose with the master still connected as a reference), compare it with the master still, then connect it as an image reference. A new still that looks different from the master is a fail.
5. **The new edit:** a Video Editor labelled "FINAL · {ratio} · regenerated", canvas at the new size (`choose.md`), the new clips in the master's order, cuts, trims and transitions at the same times, the master's sound tracks copied unchanged. Text, captions and the end card laid again for the new frame, as in `crop.md` step 3.
6. Run order: the clips (one by one or together, each `completed` before the edit), then the edit render, then `lyra-result-check`.

## Checks before the final

- Each new clip against the master clip, side by side: the same action, line and length. A clip that cuts on its own, adds a person or changes the face → rerun that clip once with the difference named in the prompt, then report.
- Speech in sync with the master's voiceover times; if a line drifts, trim in the edit, don't regenerate the sound.
- The report names the credits spent per ratio.
