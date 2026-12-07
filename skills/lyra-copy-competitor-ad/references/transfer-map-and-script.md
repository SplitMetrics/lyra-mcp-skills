# The transfer map and the new script

## Step 2 addition: the transfer map and the new script

### The transfer map

Before writing a line, map each part of the reference to the user's app, for the mode and variation the user picked in Step 1c. The "Ours" column comes **only** from the Brand Kit sheet (Step 1b) and the user's words. One line per element: **reference → ours · keep / translate / drop · why**. It goes into the "Transfer map" text node and, short, into the concept.

| Element | Reference | Ours (from the Brand Kit) | Action |
|---|---|---|---|
| Audience | women 20 to 30, broke before payday | students 18 to 25, money gone by the 20th | translate |
| Pain | money runs out | no idea where it went | translate |
| Hook mechanism | combined: drop onto pillow + confession | same mechanism, new beat and line | keep (remake) |
| Old way beat | three failed hacks | tea, podcasts, counting sheep (from reviews) | translate |
| Feature | their savings goals | Coinly's 20-second daily spend check-in (real screenshot) | translate |
| Claim | "save 500 in a month" | none approved → result shown on the person, no number | drop |
| Person | their actress | Mia, 21, character card from our audience | translate |
| CTA | "it's free, just try it" | real offer from the Brand Kit: "It's free. Try it this week." | translate |
| Music | none | none | keep |
| Ending | soft CTA on her face | Coinly end card: icon, "Know where it went", Download, arrow (picked in Step 1c) | translate |

**Rules for the map:**
- Every beat of the reference has a row. A beat we drop is written as dropped, with the reason.
- Their pain becomes the **closest real pain** in the user's pain map, said in the user's audience's words. If none is close, the mechanism doesn't transfer: say so, and offer the adaptation mode or another reference.
- Their feature becomes **one real feature** of the user's app that answers that pain. Never borrow a feature the app doesn't have.
- Their claims are dropped by default; a claim comes back only if the user's Brand Kit has its own approved one.
- Their person becomes a persona from the user's audience (`lyra-ugc-video` casting), different in look from theirs.
- Their palette and look become the user's brand palette, at the same polish level.

### The new script

Written by Claude into the "Script" text node (`../lyra-video-ad-generation/references/brief-and-script.md`), from the transfer map.

- **Timing contract.** Remake: the same beats in the same order, each beat within about ±0.5 s of the reference, the same total length. Adaptation: the total length from the request, beats as the new structure needs. Durations always add up exactly.
- **Word budget per beat.** Count the reference's words per beat and match them closely, then check against the base pace (about 2.5 words per second, speech ending about 1 s before the clip ends). A translation into another language usually runs longer: shorten it, never rush it.
- **Same job, new words.** Each line keeps its job and may keep its shape; the words come from the Brand Kit and customer words. Run the rewrite test on every line.
- **Hook first.** Write the hook with `lyra-video-hooks`: it starts on frame 1 (speech or action within 0.3 s), and the on-screen text on frame 1 is a second hook of 8 to 14 words, marked for post, not a caption of the spoken line. In remake mode it keeps the reference's hook kind and mechanism; in adaptation mode it may change if a stronger hook for this pain exists, said in the plan.
- **On-screen text and captions** are rewritten too, marked for post (Video Editor only, never in a prompt).
- **Side by side in the concept.** Show the user the script next to the reference, beat by beat:

| Beat | Time | Reference (what it does) | Ours (what we do and say) | Kept | Changed |
|---|---|---|---|---|---|

The concept the user approves (`lyra-workflow-steps` Step 2) has: the Brand Kit it is built on · the mode and variation picked in Step 1c · transfer map in short · the side by side script · the ending · the plan table · the model question.
