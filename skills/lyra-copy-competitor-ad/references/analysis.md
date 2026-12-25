# Analysing the reference

## Step 1a: analyse the reference

Two paths, one standard. **Path 1 runs every time for a video reference:** only Lyra's Creative Analysis node hears the sound, and Claude and ChatGPT miss frames. Path 2 fills what Path 1 leaves out. Path 2 alone only when the node fails twice (retry once with another text model from `list_node_configs`: the node has failed on one model with "Internal error" and worked on another), and then say so in the plan. The result is always one **teardown** with two layers, saved in the user text node "Reference teardown":

- **Layer 1, creative classification:** one JSON object in the team's video ad analysis standard (`references/video-analysis-standard.md`: taxonomy, schema, rules). It says what the ad **is**, in fixed categories the team can compare and pattern-match across many ads.
- **Layer 2, production breakdown:** what Claude needs to **rebuild** it: shot list with times, person, camera setup, voice, pacing, don't copy list. Layer 1 alone isn't enough for a remake.

### Inputs and order of evidence (both paths)

- **Frames every 3 s across the whole video:** the primary source of truth for every visual field. Analyse the full arc (opening, middle, end, loop), never only the first frame.
- **Audio transcript, timestamped** (Whisper): secondary; the primary source for `hook_text` when the hook is spoken (narration, testimonial, dialogue).
- **Ad copy** (title, caption, body, description), when the user has it (Meta Ad Library shows it next to the video): tertiary, only to fill gaps not seen in the frames or heard in the transcript.
- Every field rests on evidence. Nothing is invented: a gap is marked "not seen" / "not heard" in layer 2, and in layer 1 the source field says `inferred` where the schema allows it.

### Path 1: Lyra's Creative Analysis node

Lyra has its own analysis node, **Creative Analysis** (action `pattern_import`): the reference video connected → Lyra turns it into a transcript and key frames and returns its structure, hook and tactics as text. The MCP tools can **create**, run and read it (`create_pattern_import_node`, any text model from `list_node_configs`).

1. The reference upload on the canvas (`create_upload` → `attach_upload`, or `list_uploads`) → `create_pattern_import_node` in the "Reference" section, with a prompt that asks for the fields of `references/video-analysis-standard.md` (hook, format, beats with timings, CTA, claims, colors) → `connect_nodes` upload → node. A Creative Analysis node already on the canvas → use it.
2. Read its price, say it in the approval message, run it after the yes (`run_node`, then `get_run_results` until done), read its text.
3. **Output already in the standard** (Reference K) → it becomes layer 1 after a check: exact property names, exact enum values, all required fields, `visual_summary` first, `cta_custom_text` when `cta_type` is `custom`, 2 to 5 `key_claims` in the claim format, 2 to 3 hex colors, no extra properties. **Output in another shape** → map it into the standard. Where it's silent (a field, the shot list, exact timing, voice, camera setup), fill from Path 2 if you can, or mark "not in the analysis" and ask the user.
4. The node's output is a source, not the script. The rewrite (Step 2) is still written by Claude, by this skill's rules, from the user's Brand Kit.

### Path 2: Claude's own analysis

Claude analyses the video itself when it can see it.

- **The file is in Claude's environment** (attached in the chat, or in a folder Claude can read) **and there is a shell with ffmpeg:**
  - duration and size: `ffprobe`;
  - cuts: `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -`, read the timestamps;
  - **frames for layer 1, every 3 s:** `ffmpeg -i ref.mp4 -vf "fps=1/3,scale=720:-1" frames3s/%03d.jpg`;
  - **extra frames for layer 2:** one per cut, and about two per second in the first 3 s (the hook);
  - **transcript with timestamps:** whisper if installed (for example `whisper ref.mp4 --model small --word_timestamps True --output_format json`); otherwise read the burned-in captions from the frames, or ask the user for the spoken text with rough times;
  - **colors:** the 2 to 3 dominant colors across the frames as hex (a short script over the frames, for example k-means on downscaled pixels), most dominant first.
  Then look at every frame in order and write both layers.
- **No shell, or the video can't be opened:** ask the user for screenshots about every 3 s (at least the first frame, each new shot and the last frame), the spoken words with rough times, and the ad copy if they have it. Build the teardown from them and mark what they don't cover.
- **Never describe what you didn't see or hear.** A teardown with honest gaps is better than an invented one.

### Layer 1: creative classification (JSON)

Written exactly by the standard in Reference K:

- **one valid JSON object**, the schema matched literally: exact property names, exact enum values, no additional properties, all required fields;
- **`visual_summary` first**: the full arc in time order (what opens, what the middle shows, how it ends or loops), concrete frames, presenter actions, scene and style shifts, key on-screen text and the spoken hook transcribed exactly; never a generic "the ad promotes…";
- **`key_claims`**: 2 to 5 items, each `"[exact element from the frames or transcript] — [the rhetorical mechanism: why it works, what resistance it removes]"`; a visual element doing the persuasion is described as what is shown; nothing that isn't in the frames or transcript;
- **frames first** for visual fields, the **transcript first** for a spoken `hook_text`, ad copy only for gaps;
- `cta_custom_text` whenever `cta_type` is `custom`; `color_palette` 2 to 3 hex codes, most dominant first.

In a pipeline that expects the raw object, return only the JSON, nothing before or after it. In this skill the JSON goes into the "Reference teardown" note, and the user gets a short readable version in Step 1c.

**How layer 1 feeds the rest of the skill:**

| Field | Used for |
|---|---|
| `visual_summary` | the base of the shot list (layer 2) and of the side by side script (Step 2) |
| `hook_type`, `hook_text`, `hook_source` | the hook mechanism to keep and its kind and type in `lyra-video-hooks`; the line itself is rewritten, never reused |
| `narrative_arc`, `scene_structure` | the spine and the beat order; one clip with "cut to" or separate clips (`lyra-workflow-steps` Step 2 reasons) |
| `presenter_type`, `video_subject`, `has_human_face` | which skill builds it and who is on screen: `real_person_UGC`, `presenter_talking_head` → `lyra-ugc-video` · `app_screen_walkthrough`, `screen_only` → `lyra-ui-motion-video` · `animated_character` → stylized on Seedance 2.0 · `hands_only_POV` → hands-only shots, no face · `voiceover_only` → VO node over B-roll |
| `video_production` | the polish level and look: `UGC_handheld` → raw phone-real · `studio_directed`, `talking_head_produced` → elevated · `app_mockup_animated` → UI motion with design frames · `screen_recording_live`, `screencast_tutorial` → our real screenshots only, never a fake recording · `AI_generated_video` → still de-slop rules |
| `video_pacing`, `format` | the cut rhythm and the length (timing contract) |
| `audio_style` | native speech in the clip (`dialogue`), a VO node (`voiceover`), a music node (`music_only`, `mixed`), nothing (`silent`) |
| `on_screen_text_style`, `text_to_visual_ratio`, `copy_structure` | the Video Editor text plan (captions, headlines, lists); never in a generation prompt |
| `emotional_tone` | the tone of the new lines, inside the Brand Kit's tone of voice (the kit wins on a conflict) |
| `offer_framing`, `cta_type`, `cta_source` | the CTA slot, its type and where it sits; the content comes from the Brand Kit's offer (theirs is never reused; no offer in the kit → no offer) |
| `social_proof_type` | which proof slot the ad has; filled only with the Brand Kit's real proof, otherwise dropped or replaced by a demo |
| `key_claims` | the mechanism behind each claim (kept) and their exact wording (never reused); feeds "Their claims" and "Why it works" |
| `color_palette` | the reference's palette, replaced by the brand palette (look test) |

### Layer 2: production breakdown (template)

Short, factual, one line per field, in the same note under the JSON:

1. **Header:** platform · ratio · polish level (raw, elevated, stylized) · language · whose ad (internal only).
2. **The bet (one line):** "They bet [segment] will [action] because [reason] (the concept), told through [angle: mechanism and format]." This is what we copy.
3. **Hook detail (0 to 3 s):** kind (visual, verbal, combined) · first frame · first move · text on frame 1 · sound · awareness level it targets (`lyra-video-hooks`).
4. **Shot list** (one row per shot, times from the cuts):

| # | Time | Beat (hook, problem, solution, proof, offer, cta, end card) | Shot and framing | Camera setup and move | What happens | Spoken line | On-screen text | Sound | Cut to next |
|---|---|---|---|---|---|---|---|---|---|

5. **Person:** archetype (mirror, friend a step ahead, skeptic, insider, two people) · age range · look and energy · setting and time of day · voice (gender, age, accent, pace, energy).
6. **Pacing detail:** number of cuts · average shot length · where the energy rises · new stimulus every N s.
7. **Audio detail:** words per second · music (genre, tempo, energy curve, vocals or not) · SFX hits.
8. **The app in the ad:** how the product is shown (the change on the person, the result in life, the phone moment, real screens) · when · for how long.
9. **CTA and end:** spoken CTA, caption, end card.
10. **Their claims** (from `key_claims` and anything else said or shown, listed so we never reuse them).
11. **Why it works:** 2 to 3 short reasons.
12. **Don't copy list:** the identity elements of this ad by name (their app name, slogan, actor look, sound logo, mascot, color look).
13. **Can't be reproduced truthfully:** what depends on something the user doesn't have (a real review, a celebrity, a feature, a number, a physical product) and the nearest truthful version.

**Example (short, fictional).** Layer 1:

```json
{
  "visual_summary": "Opens on a handheld front-camera selfie: a woman in her twenties drops onto a sofa at the end of the month, phone held above her face, and says \"I tried every budgeting hack on TikTok.\" Text overlay: \"every. single. one.\" Three fast jump cuts follow (2.5 to 6 s), each closer: a jar of coins, a spreadsheet on a laptop, scissors cutting a store card. At 6 s she turns the phone screen toward herself, not visible to the viewer, and says \"This one says save 500 in a month.\" Cut at 10 s to B-roll: she pays for a coffee and smiles at the receipt, the phone face down on the counter. Ends at 13 s back on the selfie, smiling: \"It's free, just try it.\" Word-by-word captions at the centre throughout.",
  "hook_type": "UGC_testimonial",
  "hook_text": "I tried every budgeting hack on TikTok.",
  "hook_source": "transcript",
  "narrative_arc": "problem_agitate_solve",
  "presenter_type": "real_person_UGC",
  "scene_structure": "single_continuous",
  "on_screen_text_style": "mixed_overlays",
  "video_production": "UGC_handheld",
  "video_subject": "presenter_talking_head",
  "format": "video_6_15s",
  "emotional_tone": "empathetic_relatable",
  "copy_structure": "story_arc_narrative",
  "offer_framing": "free_trial",
  "cta_type": "try_free",
  "cta_source": "transcript",
  "key_claims": [
    "\"I tried every budgeting hack on TikTok.\" — a confession of failure puts her on the viewer's side before any product appears; the viewer's own failed tries become the proof that the problem is real.",
    "Three jump cuts: the coin jar, the spreadsheet, the cut card — the old ways shown fast and closer each time, so the frustration builds without a word of explanation.",
    "\"This one says save 500 in a month.\" — a specific number turns a vague hope into a result the viewer can test this month.",
    "A coffee paid without wincing, the phone face down — the result is shown on the person, not on the screen; her calm is the demo."
  ],
  "social_proof_type": "user_quote",
  "color_palette": ["#2B2F36", "#E9C46A", "#F4F1EA"],
  "has_human_face": true,
  "text_to_visual_ratio": "visual_dominant",
  "video_pacing": "medium",
  "audio_style": "dialogue"
}
```

Layer 2:
> Header: TikTok · 9:16 · raw · English · a budgeting app (internal).
> Bet: they bet women 20 to 30 whose money is gone before payday will install because they feel they've tried everything (the concept), told through a tired end-of-month confession that makes the app feel like a friend's tip (the angle).
> Hook detail: combined · she drops onto the sofa · text "every. single. one." · cushion thump · problem aware.
> Shots: 5 cuts, average 3 s; 0 to 2.5 s selfie on the sofa (handheld, arm's length); 2.5 to 6 s three jump cuts, one per hack, closer each time; 6 to 10 s phone moment, screen toward her; 10 to 13 s paying for a coffee, phone face down (B-roll); 13 to 15 s back to selfie, soft CTA.
> Audio detail: about 2.4 words per second; no music; room tone.
> Their claims: "save 500 in a month" (theirs, never reused).
> Why it works: pain in 2 s in her words; the three failed hacks are the viewer's own history; no screen needed.
