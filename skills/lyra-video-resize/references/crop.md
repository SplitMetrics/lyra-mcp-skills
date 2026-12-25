# Way A. Crop in a second Video Editor

Free and identical: the same clips, the same cuts, the same sound, in a smaller frame.

## Build

1. `create_variation` of the master's workflow, title "{ratio} · crop" → `switch_variation` to it. Check the Video Editor at once: empty or stale → rebuild from the master's composition (`lyra-video-editor`).
2. Keep the master's Video Editor in this variation as the one to change, relabelled "FINAL · {ratio} · crop", or add a new one (`create_video_composer_node`) with the same inputs connected in playback order. Its own rose section and STEP note (`lyra-workflow-layout`).
3. Read the whole composition (`get_workflow`), change only these fields, send it back whole with `update_node`, then read it back:
   - `canvas.width` and `canvas.height` to the new size (`choose.md`); `durationMs` unchanged.
   - **Each video clip's `position`** (`x`, `y`, `width`, `height`): keep the clip's own aspect, scale it to fill the new frame's short side, and shift it so the action of that shot (face, hands, phone) stays inside the frame and its safe zone. A shot whose action moves across the frame: place it for the moment that matters most (the line, the tap), and say it.
   - **Text layers:** same words, same times; `position` and `font.sizePx` set for the new frame, inside its safe zone, never over a face.
   - **Captions:** the track's `position.y` and font size for the new frame (about 75% of the height, size scaled to the frame's width), 2 lines max.
   - **The end card:** its image or layers recomposed for the new ratio (logo, line, CTA, badge in the safe zone); a 9:16 end card image only scaled down is a fail.
   - Sound tracks untouched.
4. Render (0 credits), then `lyra-result-check` on the render: every cut, both sides, at the new edges.

## When A fails

A face, hand, phone screen or line of burned-in text cut in any shot, and no position keeps it: say which shot, and offer B for that ratio (with its credits). Never "fix" it by zooming in further than the master's framing.
