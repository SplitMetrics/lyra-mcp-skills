# Truth, naming, mistakes, checks

## Truth, rights and brand safety

- The competitor's ad is a reference for analysis. Their footage, frames, audio, music and text are never part of our ad.
- No competitor name, logo or product in our ad, and no comparison with them by name. A comparative ad that names a competitor is a legal question for the user's team, not a default; this is not legal advice.
- Their claims, numbers, ratings, reviews and awards are theirs. Ours come only from the user's Brand Kit or the user.
- No lookalike of their actor or creator, no cloned voice, no copy of their mascot or characters.
- Trends and formats are free to use; specific creative work isn't. When in doubt, move the ad further from the reference (adaptation mode).
- AI people follow `lyra-ugc-video` Truth and disclosure: never presented as real customers; remind the user once about the platform's AI label.
- **Brand safety** (Lyra's System Preamble, `../lyra-video-ad-generation/references/brief-and-script.md`): no profanity, no political statements, no unsubstantiated health claims, and no digs at the competitor even without its name. The Brand Kit's **forbidden claims are enforced absolutely**, in every line, caption, visual and VO, even when the reference makes that claim; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.

---

## Deliverable and naming

1. A "Reference teardown" note and a "Transfer map" note in Section "Reference".
2. The new "Script" note with the side by side table.
3. All planned images, clips, audio and one Video Editor per final (two when remake and adaptation run as an A/B).

Name every final by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`), with the mode and the reference after the format: `Coinly_StudentsBrokeBy20th_Confession_UGC-CopyRemake-R1_H1_9x16_EN_v1`. Static finals are named by `lyra-copy-competitor-static`. Hooks tested on it change `H{n}`; personas add `-P{n}` after the format. The competitor's name stays out of the code; `R1` points to the teardown note.

---

## Common mistakes (copy)

| Mistake | Prevention |
|---|---|
| Script written before the reference is understood | Teardown first, then the Brand Kit, then the questions, then the transfer map, then the script |
| Brand Kit skipped "because it's a close remake" | Step 1b in both modes; every name, pain, feature, claim and offer from the kit |
| Several kits on the workflow or in the workspace, one picked silently, or two mixed | Ask which kit; one kit per ad |
| Gaps in the kit filled from the competitor's ad | Pain hypotheses to confirm, hidden screen, no claim |
| Mode asked as an abstract choice | Both modes and 2 to 3 variations told with the kit's real name, audience, pain and offer |
| No app at the end, or the CTA only on the end card | The standard end card by default, a native ending only when picked; the CTA said or shown before it |
| Classification by the first frame only, or enums invented | Frames every 3 s across the full arc; values only from Reference K |
| Claims paraphrased or added from the ad copy | `key_claims` quote the frames or transcript exactly; ad copy only fills gaps |
| A static reference built with this video skill | `lyra-copy-competitor-static` |
| The teardown describes things Claude didn't see or hear | "Not seen" / "not heard" + ask; frames and transcript only |
| Asking the user to add a Creative Analysis node | Create it yourself (`create_pattern_import_node`) and connect the reference |
| Their lines translated or lightly reworded | Same job, new words; rewrite test on every line |
| Their claim ("save 500 in a month") reused for our app | Their claims listed and dropped; ours only from the Brand Kit |
| A feature borrowed from their app | One real feature of ours per transfer map; no fit → adaptation or another reference |
| Our actor looks like theirs, same outfit, same room | Persona from our audience; look test |
| Their palette and look kept, so our ad reads as theirs | Our brand palette at the same polish level |
| Their video connected to generation by default | Analysis only; video reference only on request, in remake mode, with its job stated and a leak check |
| Their footage used as B-roll, frame or motion source | Never; for motion transfer use footage we own |
| "As in the reference video" in a prompt | Describe the shot in words; prompts are self-contained |
| Remake drifts in timing or beat order | Timing contract: same beats, about ±0.5 s each |
| Adaptation loses the hook mechanism | Keep the bet, the hook mechanism and the beat order |
| Their song or artist named in the music brief | Describe genre, tempo and energy; no names |
| Competitor's name in the final's name or on screen | Internal teardown note only; `R{n}` in the code |
| A 60 s reference promised in one clip | Two parts joined in the Video Editor (`../lyra-video-ad-generation/references/models.md`) |
| Page link from Ad Library retried as a file | Ask for the downloaded file or an upload in Lyra |

## Quality gates (copy)

- **Stage 0 (teardown, Brand Kit, map and script; Claude checks before sending):** the Brand Kit chosen and confirmed (asked when there was more than one)? Its sheet filled, gaps marked? Mode, variation and ending picked by the user, all told in the kit's terms? Layer 1 a valid JSON object by Reference K (exact names and enums, all required fields, `visual_summary` first, claims in the claim format, analysed on frames every 3 s across the whole video)? Every field of layer 2 filled or marked as a gap? The bet in one line? Every reference beat mapped (keep, translate, drop)? Pain and feature real for our app? Their claims dropped? Lines pass the rewrite test? Timing adds up (remake: each beat about ±0.5 s)? Word counts fit at a calm pace? Don't copy list written?
- **Stage 1 (images):** our persona from our audience, clearly not their actor? Our palette and setting? The reference's framing and camera setup there? (Plus the base, UGC or UI stage 1 checks.)
- **Stage 2 (clips):** beats in the reference's order and rhythm? The hook lands like theirs, in our words? If a video reference was used: no leak of their people, colors, text or logo? (Plus the format's stage 2 checks.)
- **Stage 3 (final), side by side:** ask the user to watch both one after the other. Same mechanism, same energy in the first 3 s? Is it clear in one watch what **our** app does? Anything that still says "competitor" (a phrase, a look, a sound, a color)? Promise matches our store page? Captions, CTA, 9:16, planned resolution, length, name with its code? AI label reminder given?

## After the test

Read the test as in `lyra-video-hooks` (After the test). A reference that wins for a competitor is a hypothesis for us, not a promise: judge ours by our own KPIs (hook rate, hold rate, cost per trial, payers). Say what won: the mechanism (the copy works → make more on this bet with new hooks, personas, languages) or not (the mechanism doesn't transfer to our audience → note it, try the adaptation or another reference). Save the teardown and the result to the project's hook or creative repository, so the next copy starts from what we already learned.
