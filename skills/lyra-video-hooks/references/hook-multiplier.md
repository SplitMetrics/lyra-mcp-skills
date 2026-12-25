# Modes and the hook multiplier

**When MORE is the right move:** right after an ad is validated · hook rate low while hold rate and CTR are fine · a winner fatiguing after 2 to 6 weeks (keep audience and angle, replace only the hook) · a losing streak (new hooks on a past winner). Not this skill: weak body or high CPC → Better; dead angle → new concept or angle (base skill). Only hook texts wanted → stop after the rubric and the four.

| Mode | When | What gets built |
|---|---|---|
| **A. Hook multiplier** (true MORE; default when a body exists) | The user has a body: an existing or winning ad, a Lyra workflow, a video to upload | the original ad as control + N new hooks, each a hypothesis; only the first 2 to 3 s change → N Video Editors (hook N + same body, music, CTA) |
| **B. Hook-led short ads** (default when there is no body) | Nothing exists yet | N ads of 10 to 15 s on the default spine: hook → pain → app solves it → CTA; pain, solution and CTA as identical across variants as the hooks allow |

Mode A body sources: the user's own Lyra workflow (build the hooks inside it, in a new Section) or a finished video (create_upload + attach_upload). Results can't be connected across workflows.

## Hook multiplier: testing hypotheses with the same body

Only the first 2 to 3 s change; everything after the cut point stays exactly as it is. That makes each new hook a clean test of one **hypothesis**, and the cheapest way to learn what stops this audience.

**1. Hypothesis per hook.** Every hook in the bank carries one line: "We think [segment] stops for [pain / hook mechanism / hook kind / format]." Decide what the round is testing and vary that, keeping the rest close:

- **Which pain or desire** hits hardest (same kind of hook, different pain from the pain map).
- **Which kind** works: visual vs verbal vs combined (same pain, different kind).
- **Which segment** responds: a callout per segment (students vs parents vs freelancers).
- **Which framing:** negative vs positive, question vs statement, identity vs feature.
- **Which format:** UGC person vs catchy or brainrot vs demo.
- **Finer tests** for a winner: same line with a different first frame, or same first frame with a different line.

A round can mix hypotheses, but say which hook tests what, so the result teaches something.

**2. Control.** Keep the original ad with its own hook in the test as the control (champion). New hooks are challengers; a hook wins only if it beats the control on the user's KPI.

**3. The cut point.** Find where the old hook ends (usually 2 to 3 s; ask the user or read the composition in the Video Editor). Trim the body from that point (`trim.sourceStartMs`). Check that the body still makes sense without the old hook: the voiceover doesn't start mid-sentence, no line refers back to the old opening, the first body frame follows the new hook naturally. If the old hook was spoken over the body, trim the VO too and keep the rest identical. The new hook ends on an end state that cuts cleanly into the body's first frame (cut on action, match cut, or a deliberate hard cut).

**4. Scale.** Four new hooks per round by default (the rubric's four); more when the budget allows, built in rounds from the shortlist and the bank. Each round's winners and losers go to the hook repository with the hypothesis they tested.

**Change one thing inside the body** (a prop, a screen, one shot), not the hook: `../lyra-fix/references/change-one-thing.md`.

**5. Reading the result.** The winning hypothesis is the learning, not only the winning video: a winning pain or segment feeds the next ads, angles and Brand Kit notes; a winning kind or framing becomes the default for the next round.

**Double hook (optional, mode A):** a second proven hook right after the first (0 to 3 s, then 3 to 6 s). Offer as one extra variant when hold rate is low or CPC is high; it is a Better test.
