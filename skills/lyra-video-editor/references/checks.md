# Common mistakes and quality gates

## Common mistakes (Video Editor)

| Mistake | Prevention |
|---|---|
| A person freezes on screen (a frozen tail after the line, a freeze frame used to stretch a clip) | Trim every clip where its motion stops; freeze frames only under the end card; check motion in `lyra-result-check` |
| Opens the editor in a new variation and renders an empty edit | Read the composition after `create_variation`; rebuild it by the tools |
| Runs an empty Video Editor ("Remotion render failed") | Pre-render check: clips on the tracks |
| Adds a Video Editor and leaves it outside any section, with no STEP note | Step 1: its own rose section and STEP note by `lyra-workflow-layout`; offer the tidy-up of the rest |
| A black tail at the end after speed, transitions or trims | `canvas.durationMs` = the end of the last clip; check the last frame |
| The edit plays an old take after a rerun | Update each clip's `assetUrl` / `sourceResultUuid` |
| Connects a new VO after the edit exists and expects it to appear | Add it to the composition yourself |
| Rebuilds the composition from memory, drops captions or volumes | Read the whole composition, change only the needed fields |
| Invents a transition, effect or style name | Use the names seen in Lyra, or set it once in the UI and read it back |
| Uses `transition_effect` on the node for transitions | `transitionOut` on the clip |
| Captions added without asking | Ask yes / no in the approval message |
| Captions with a box by default, or left in Lyra's yellow | No box; highlight colour from the Brand Kit, the logo or the video |
| Captions left at 115 or at Lyra's ~88% default | Size 80, `position {540, 1440}` |
| Caption words not checked (whispers drop lines, app name, punctuation) | Word check against the script every time |
| Presses Captions on a video without speech | Captions only on speech |
| A static talking head for 15 s | A change every 2 to 3 s; punch-ins; an interrupt at 7 to 10 s |
| A punch-in that crops the hands, the phone screen or the text | Pick another moment or a smaller scale |
| Keywords over a face or on the caption band | Upper half, inside the safe zone |
| Adds or asks about SFX on every ad | Action sounds go into the video prompt; editor SFX only when the user asks |
| SFX on top of a key word, or too loud | On edit points, volume 0.3 to 0.6 |
| Invents an SFX file or link | ElevenLabs music node; if it doesn't work, ask the user for the file |
| Music over the voice, ending early or stopping hard | 0.1 to 0.2 under speech, trimmed, 1 s fade |
| A clip with speech muted to kill its music | Rerun it with the no-music sound line |
| Speed on a talking clip | Avoid; the voice changes |
| Edits with the workflow open in a tab | Move the tab off first, reopen after |
| Reports a render without looking at it | Edit check (Step 6), then `lyra-result-check` |
| A 30 s cut made by cutting the master's VO mid-sentence | Its own short VO per version |
| A silent end card (an ad without music, the speech ends before the card) | Room tone carried on unlooped, or a short sting; measure the last 2 s |
| A flat end card on a plain background, no arrow | The template in `lyra-ad-standard`: the last frame blurred under a brand panel, icon, line, Download, arrow, badge |
| A CTA panel with the same words the captions show at the same time | One text at a time: the panel says something else, or the captions carry it alone |
| Captions cut mid-phrase ("dead in a", "when each") | Lines break at meaning: a whole phrase or clause per caption, never a dangling article or preposition |
| Captions over a phone insert | Move them off the screen for the insert's length, or shrink the insert above them |
| The hook text appears at 0.5–1 s, frame 0 is empty | The hook text starts at 0 ms |
| A store promo frame (mockup, headline, coloured background) used as the app insert | Crop to the bare screen first (`lyra-workflow-steps` context) |

## Quality gates (final video)

**Edit check (Step 6):** no black tail, the planned length · the hook frame and its text at 0 s · captions without a box, the highlight colour from the brand or the video, size 80, at 75%, the words as in the script · punch-ins keep faces in frame · keywords off faces and off the caption band · the end card complete, with sound measured in its last 2 s.

**Everything else** (faces, hands, screen, logo, cuts, text, the measured sound, and the questions to the user about pronunciation and voice) → `lyra-result-check`.

**Versions:** each cutdown keeps the hook, the app moment and the end card, with its own VO and captions.

Pass = every point that applies is fine. Fix only what fails; editor fixes are free and render again at once.
