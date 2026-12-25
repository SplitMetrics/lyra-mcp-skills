# Change one thing in a winner

A winning ad is kept as it is and one element changes (a hook line, a prop, the person in one shot, a screen, the last shot). Everything else stays identical, so the test teaches one thing.

## 1. Ask first

In the same message as the plan: "Everything else stays identical: the same shots, timing, voice, music and edit. Only [the element] changes. OK?" If the user wants more than one change, it is a variation (`fix-or-variation.md`), not this route.

## 2. Pick the path

| The change | Path |
|---|---|
| One element inside a shot (an object, the outfit in one shot, a screen, a face in one shot) | **Frames** (below), the default |
| The whole shot restyled (another look, another light for the full shot) | **Video to video:** Seedance 2.5 with the original shot as the reference video. Expect drift in faces, hands and timing; check every second against the original |
| The opening only | `lyra-video-hooks` mode A (new hook + the same body) |
| Text, captions, order, trims, music | the Video Editor, free (`lyra-video-editor`) |

Video references often fail on a small change: the model rebuilds the shot and other things move. First and last frames hold the shot.

## 3. Frames path

1. **Get the stills:** the first and last frame of the shot that changes. Lyra has an Extract Frames node, but the tools can't create it: ask the user to add it, or to send the two frames, or take them from the rendered video in the browser (`lyra-result-check` frame grab), then `create_upload` and `attach_upload`.
2. **Edit the stills** on Nano Banana Pro: each frame connected, one "change only…" line, everything else kept (`find-and-change.md` → image edits). Compare old and new side by side before any video credits.
3. **Animate between them:** Seedance 2.0 with the edited frames as `first_frame` and `last_frame`, the same length as the original shot, the same camera move, sound off (the original audio stays). Seedance 2.5 takes no frames and drifts, so not here.
4. **Splice it in:** a new Video Editor in a variation of the original. Lay the original video, trimmed around the shot, the new clip in the gap, and the original audio track under the whole length, untouched. The cut points match the original frame for frame.
5. **Check:** the new shot against the old one (only the element changed), the cut points (no jump), the audio in sync, then `lyra-result-check`.

## 4. Report

The original as control and the new version side by side, what changed in one line, the credits, the workflow link. Name the variation by the change ("Control" and "New mug").
