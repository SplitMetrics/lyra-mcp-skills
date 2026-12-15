# Common mistakes and quality gates

## Common mistakes (check)

| Mistake | Prevention |
|---|---|
| Says "looks good" without seeing the result | Look in the browser; otherwise the check list |
| Waits to be asked after a final render | Run the check automatically after every final result |
| Takes the render link from `get_run_results` for a render made in another chat | Results drawer in the Video Editor, or ask for the link |
| Random frames, or one frame per clip | Frames from the edit: every line, both sides of every cut, screen and hand moments, start and end card |
| Player controls left on, covering the captions and the end card | `v.controls = false` before every frame |
| Judges fingers and screen letters on the small video in the window | Canvas crops at the video's real pixels |
| Screen text judged by "looks right" | Word by word against the user's screenshot |
| Caption words not compared with the script | App name, numbers, punctuation, ellipses |
| Says the sound is fine | Report what was measured; pronunciation and lip sync are questions |
| Claims there is no morphing | Frames are still; say so and point to the spots to watch |
| Problems described in words only | Attach the crop of each problem frame |
| Invents a problem to have something to report | Only what is in a frame or measured; unsure → "please look at 0:07" |
| Report without times or frame count | "Checked N frames", every problem with m:ss and scene |
| Fixes the problem straight away | One question; the yes goes to `lyra-fix` |
| One fix round per problem | All problems into one `lyra-fix` round, one render |
| Checks in the workflow tab and leaves tabs open | The file in its own tab; close it after |
| Checks only the master, not the cutdowns, sizes or languages | Every version, each reported |

## Quality gates (check)

- **Before the report:** every frame on the list looked at, at full resolution where it matters? The sound measured? Every problem has a time, a scene, a severity, a picture, a fix and its price? Nothing reported that wasn't seen or measured? The pronunciation question and the motion caveat in where they matter?
- **Pass** = the user knows what was checked, what is broken, what it costs to fix, and what is left for them to listen to or watch.
