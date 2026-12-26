# Evals: Lyra's own check of a result

Lyra judges a finished result against the brand's evaluation rules (the built-in ones, such as text readable on a phone, the logo visible, the voiceover fitting the video, plus the rules the team added in Brand identity → Evaluation rules). The agent doesn't have to watch every frame to find what those rules cover: it runs the evals, reads the findings and acts on them. The frame check (`scope-and-frames.md`) stays on top of it for what the rules don't cover: hands, faces, screen text against the user's screenshot, the sound.

## When

- **Keyframes before a clip** (Step 5 of `lyra-workflow-steps`): every image a clip will be made from, before the clip runs. A flipped object or a wrong shoe found here costs one image, not a clip.
- **Every final render:** the Video Editor's result (scope `video_editor`), each cutdown and language version; the final statics, each size and language.
- **After a fix:** the fixed result only.

Not on intermediate takes nobody will use.

## How

0. **Already checked?** `get_auto_evaluation_settings`: when the workflow evaluates this kind of result on its own, read it with `get_evaluations` and don't pay for a second run. Automatic evals are turned on at the start of a build when the approved price named them (`../../lyra-workflow-steps/references/build-and-run.md`); in the user's own workflow only when they ask.

1. The result's uuid from `get_run_results` of its run (the picked result on a node with several).
2. `evaluate_result` with the workflow, the `result_type` (`image`, `video`, `text`, `audio`; a Video Editor render is `video`) and the `result_uuid`. It spends credits: they are in the approved price (`lyra-workflow-steps` → plan and approval). Several results: one call each, then wait for all.
3. `get_evaluations` (by `run_uuid` or `node_uuid`, `wait_seconds` 30–45) until none is `in_progress`.
4. Read every finding:
   - **pass** → nothing to do; say the count ("evals: 9 rules passed").
   - **warning** → what is off and how to fix it. For a generated image or clip: its `suggested_prompt` goes into the fix offer (`update_node` with it, then `run_node`). For a Video Editor result: the `layer_id` and the `start_ms` to `end_ms` it names are the place to fix with `update_video_composition` (`lyra-video-editor`).
5. Every warning goes into the report, next to the frame problems, with its fix and price. Fixes run only after the user's yes, through `lyra-fix`. A warning the user accepts on purpose ("the logo stays small, that's the brand") is dismissed with `dismiss_finding`, only when the user says so.
6. A quick view of where a whole workflow stands: `get_latest_evaluations`.

## What counts at each stage

An eval judges every result as if it were the whole ad, so on parts of an ad some warnings are expected:

| Result | Act on | Expected, don't fix here |
|---|---|---|
| Character, keyframe | faces, hands, fingers on the phone screen, garbled or invented UI, warped logo, an unsupported claim or number in the image | "no logo", "no offer", "tone too sad", "misses the audience": the story and the end card carry them |
| Clip | artifacts, drift, wrong words, music inside the clip | no offer, no brand, no spoken hook when the hook is added in the edit |
| **Final render** | **everything**: hook, offer, safe zones, captions, brand, end card | only what the format does by design (a sung hook in a song ad) |

Say the expected ones in one short line, never hide them. Never take a `suggested_prompt` whole when it changes the approved story: take only the part that fixes the defect.

## Rules

- **Evals before "done":** a final with no eval run is not checked, whatever the frames looked like.
- **Never hide a warning:** a warning not fixed is either dismissed by the user or listed in the report as open.
- **Evals are suspects, not verdicts, where they judge by meaning:** confirm on the frame before calling it a defect, and say when a warning looks wrong.
- **Format rules can misfire:** in a song ad "the hook is sung, not spoken" is right by design; say so in one line and don't fix it.
- **After a fix, evals run again** on the new result before Claude looks at it.
- **The rules come from the brand:** which rules apply is set per brand, workflow and node (`get_evaluation_settings`). Don't turn a rule off to make a result pass; only the user decides that.
- **The evals tools fail or are missing** (an error, no result after several waits): say so in one line, do the frame check alone, and name in the report that evals did not run.
