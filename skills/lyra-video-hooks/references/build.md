# Building the hooks

## Deliverable and naming

1. The **hook bank** (about 30 hooks with scores, the four picked marked) saved in a "Hook bank" text node.
2. N hook clips and **N finished videos**, one per picked hook, each in its own Video Editor. All variants share the same body (Brain), CTA (Pocket), music and end card, so the test isolates the hook.

Name every final by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`): the same name for all four except the hook, e.g. `Pawly_WorriedDogOwners_Confession_UGC_H2_9x16_EN_v1`. Node label: "Final: C1H2 · combined clap + pain line".

## Best way to build it

The user's explicit choices override any row. Models and prices: `../lyra-video-ad-generation/references/models.md`.

| If the hook is | Best approach (graph) | Models |
|---|---|---|
| **Combined, UGC person** (common default) | character image → hook keyframe (the visual beat at frame 0) → one clip with the beat, then the spoken line in quotes, then the pain; or the hook as its own 4 to 5 s clip trimmed to 1.5 to 3 s | nano-banana-pro · seedance-2.5 |
| **Verbal, talking head** | character image → clip starting mid-sentence, the line in quotes, natural gestures | nano-banana-pro · seedance-2.5 |
| **Visual, no speech** (object POV, metaphor, transformation, ASMR) | hook keyframe → clip 4 to 5 s with exact action order; music or SFX; caption in post | seedance-2.0 (frame) or seedance-2.5 (refs) |
| Dialogue or "people talking about the prospect" | two character images as references → one clip, who says what by [ImageN] | seedance-2.5 |
| Shows the app (demo, feature) | user screenshots → phone image → short clip or UI insert (`../lyra-video-ad-generation/references/app-ui.md`) | seedance-2.0 (frames) or 2.5 (refs) |
| Mode A, same person as the body | a still of that person from the body as reference; no still → a faceless hook | seedance-2.5 |
| Mode B, full short ad | per hook: character → one multi-shot clip 10 to 15 s with "cut to" between hook, pain and solution, or separate clips joined in the Video Editor; VO + music; logo end card | seedance-2.5 · nano-banana-pro |
| Lyra Hook template picked | use_template → adapt (`hook-templates.md`) → one Section per hook | as the template, upgraded |
| Double hook variant | hook clip A + hook clip B + body → one extra Video Editor | as above |
| Only hook texts | stop after the rubric and the four | none |
| Catchy: talking object, AI character, micro-drama | original character image (nano-banana-pro, the style chosen: lo-fi, cartoon, 3D) → clip with the line in quotes; one character reference for the whole series | nano-banana-pro · seedance-2.0 (stylized) or 2.5 (realistic) |
| Catchy: split screen | top clip (person or story) + bottom clip (original satisfying loop) → Video Editor with two video layers positioned top and bottom (position x/y/width/height), captions in the editor | seedance-2.5 + seedance-2.0 |
| Catchy: chat thread, comment reply | message or comment images designed with exact text in quotes (stylised, not a copy of a real messenger) → laid over the video in the Video Editor, one by one | nano-banana-pro + video_composer |
| Catchy: trend remix | the trend mechanic as an image or clip with the user's character → hard cut to the app part | per trend: seedance-2.5 (another model only if the user asks) |
| Many hooks, tight budget | hook clips on a draft model, rerun winners on the recommended one | seedance-2.0-fast |

**Hook clip length.** Seedance's minimum is 4 s: generate 4 to 5 s, put the hook beat in the first 1.5 to 3 s, plan a clean cut point (end state) into the next shot, trim in the Video Editor.

**Layout.** Section "Hook bank" (text node), one Section per hook (its nodes + its Video Editor), one Section for the shared body, music and VO. Labels: "C1H1: clap + pain (frame)", "C1H1: clap + pain (clip)", "Final: C1H1 · clap + pain".

## Video Editor per hook

One `video_composer` per hook, in playback order: hook clip → body clip(s) → end card, then VO and music. Everything except the hook is identical across variants: same body trims, same music (starting at 0 so the hit lands on every hook), same body VO and CTA, same end card. Keep the hook's own sound or line; lower the body clip's sound if it clashes. The on-screen hook text (a second hook, `lyra-ad-standard`) is added in the Video Editor, in a free zone, not over a face. Captions, if the user wants them (asked in the approval message), follow the base rule (`lyra-video-editor` → Captions: size 80, at 75% of the height, under the face); the hook text on frame 1 is its own line, placed in the safe zone and never duplicating the captions. If the hook opens a loop or promises a list, check the body delivers it.

## Run options for hooks

**Run order, not a menu** (`lyra-workflow-steps` Step 6): after the user's yes, run all of it in this order without offering options. Stop between stages (the look first, then the rest) only when the user asked for it, or when the plan is expensive and that was said in the approval message.

As in the base skill, credits read from the nodes and multiplied by N; the hook bank costs nothing. **A. Hook images (recommended):** all N keyframes and characters · **B. Hook clips** for the frames the user picked · **C. Everything** → N Video Editors.

## Prompt rules (hooks)

| Node | Write | Avoid |
|---|---|---|
| Hook bank (text node) | each hook with number, stem, format, mechanism, pain, awareness level, visual, line, on-screen text, word count, scores 1–6 and total; the four picked marked; the reserve | long explanations |
| Hook keyframe | the hook moment itself at frame 0: the visual beat mid-action or the person mid-sentence, the pain visible, phone-real for UGC, 9:16 | an establishing shot; text; drawn UI or logos |
| Hook clip | action from frame 1; for combined hooks, the exact order ("she claps once in front of the lens, lowers her hands, looks into the camera and says: '…'"); the surprise readable in ≤1.5 s; spoken line in quotes; who says what in dialogue; cause and effect; the end state at the cut point | slow build up; two surprises; the caption text in the prompt; a polished "ad" look |
| Hook VO (if separate) | the exact hook line as its own short VO node; body VO shared | filler openers; price; claims not in the Brand Kit |

No third-party brands, games, channels, landmarks used as brands, or famous people in prompts unless the user owns the rights.

## Truth and brand safety

- **Brand safety** (Lyra's System Preamble, `../lyra-video-ad-generation/references/brief-and-script.md`): no profanity, no political statements, no unsubstantiated health claims, no competitor disparagement. The Brand Kit's **forbidden claims are enforced absolutely**, in every hook line, caption, first frame and VO; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.
- Hooks never carry a claim, number or offer that isn't in the Brand Kit or the user's message; a provocative or negative hook challenges a habit, never the viewer, a group or a competitor.
