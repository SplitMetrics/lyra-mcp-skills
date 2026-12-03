---
name: lyra-hypothesis-to-workflow
description: Builds a mobile app ad in Lyra from a connected ad account's hypothesis backlog - lists the account's creative ideas with the real performance behind each one (get_creative_metrics on the evidence, not just the idea's own description), helps the user pick the best-evidenced one, reads the generated creative brief and edits it with them before anything is built, calls create_workflow_from_hypothesis, then audits every node of the graph the backend returns (missing model_name, missing prompts, the voiceover with no voice which stays valid and still fails its run, and a node for an element the brief dropped or missing one it asked for), fills it in, lays out the canvas and runs it; also covers setting up a recurring daily check of the backlog. Use for "what should we test next for sumup france", "show the hypotheses for this ad account", "what's in our test backlog", "which idea has the best evidence", "which hypothesis performed best", "build the top hypothesis", "build the best idea for this account", "turn this hypothesis into an ad", "make the ad for this idea", "create a workflow from this hypothesis", "pick up this idea for later", "the workflow Lyra built from our idea won't run", "fill in the missing models in the generated workflow", "check our test backlog every day", "set up a recurring check for new hypotheses". Not for new angles on an ad that already won (lyra-ad-concept-multiplier, whose "Creative Hypotheses" is Lyra's canvas node, a different thing from this account backlog), one element of a finished ad (lyra-fix), or a workflow built by hand or from a template (lyra-workflow-review). Core video and image rules come from lyra-video-ad-generation and lyra-static-image-generation.
---

# lyra-hypothesis-to-workflow

The only Lyra skill whose workflow is built by the backend, not by Claude. A connected ad account has a hypothesis backlog — creative ideas Lyra's daily run derives from the account's own past creatives, each with the evidence behind it. This skill reads that backlog, helps the user pick the best-evidenced idea, gets its generated brief approved (edited or as is), builds the workflow with one tool call, and then audits every node the backend returned before a single credit is spent on it: some nodes arrive ready, some arrive with only a label, and at least one kind arrives looking valid while still certain to fail its run.

**The goal.** The user asks what to test next (or names an account), and gets back: the best-evidenced idea from their own backlog, a brief they agreed to, and a finished ad — with every blank the backend left named and filled before anything runs.

**Load the base skill now, by creative type.** Before anything else, load `lyra-video-ad-generation` for a `video` brief or `lyra-static-image-generation` for an `image` brief, with the Skill tool, `get_skill` on the Lyra MCP server, or by reading its SKILL.md file, unless it is already loaded in this conversation. The type is only known once `get_hypothesis_brief` completes (Step 2), so the load happens there — `list_ad_accounts` and `list_hypotheses` need nothing loaded yet.

**Canvas layout → `lyra-workflow-layout`. Load it now**, with the Skill tool, `get_skill` on the Lyra MCP server, or by reading its SKILL.md file, unless it is already loaded in this conversation. It is a required step of every build, not a reference: the graph this skill builds is laid out by it **before the first `run_node`**. The base skill's pre-run check (Part 1 → Step 5) stops any run on a canvas that isn't laid out yet. Because the nodes already exist when this skill reaches it, enter its Build order at step 3 (Sections), not step 2. Never call `organize_nodes` on a canvas with STEP notes.

**Base skill first.** Everything not written here follows the loaded base skill: credits, pre-run check, picking a result, links, open canvas, runtime failures, base prompt rules, the Brand Kit. This file only adds what is specific to building from a hypothesis. If the two disagree, the user wins, then this file, then the base skill.

**The one thing to understand.** `create_workflow_from_hypothesis` passes the approved brief to Lyra's backend and hands back whatever graph the backend built. There is no template behind it and no default this skill controls — no default model, no default prompt, no default voice. Some nodes come filled in, some come with only a label, and which ones varies between builds. Never assume a node is ready because it was ready last time; read every node back (Step 4) on every build.

**Two things called a hypothesis.** Don't conflate this backlog with Lyra's own canvas vocabulary:

| Where | What it is | Which skill |
|---|---|---|
| `list_hypotheses` on a connected ad account | a backlog idea the daily run derived from the account's own creatives, with `evidences` behind it | this file |
| Lyra's **Creative Hypotheses** canvas node (`new_angle`, `new_persona`, `new_concept`, `improve`) | cards for iterating on a winner that already exists on a canvas | `lyra-ad-concept-multiplier` |
| "Hypothesis" inside any brief ("We believe [audience] will… because…") | one line of a concept, in every Lyra skill | the loaded base skill, Reference B |

**Before you start.** `list_ad_accounts` needs at least one Meta ad account connected to the workspace. The hypothesis tools need the **Test plan** feature enabled on the selected workspace; a 403 comes back as "Test plan is not enabled for this workspace" — say it plainly and stop, there is no fallback.

**Arriving here from `get_hypotheses_summary`.** That tool's own description calls it early in a session and, unprompted, raises any account with ideas waiting — that is a separate entry point into this same skill, not a different flow. It already hands you an `ad_account_id`, a `hypothesis_uuid` and a title, so skip Step 1's account and backlog listing and go straight to Step 2 with that `hypothesis_uuid` (unless the user names a different idea once the backlog is open, which still means Step 1).

**Setting up the recurring check.** Offer this once per conversation, whenever this skill shows the user a backlog — whether you arrived via `get_hypotheses_summary` (whose own description covers that entry path) or straight into Step 1 (which covers every other entry path, e.g. "what should we test next for sumup france"). Only create it on the user's agreement, and not if an equivalent check already exists. This section is what to do once they agree. Cadence: daily — the backlog itself only refreshes once a day (`refreshed_at`, "the daily run"), so anything tighter finds nothing new. How to actually set one up is host-specific — this skill can't enumerate every client's scheduling facility (a skill or slash command for it, a Tasks/routines feature, or none at all); use whatever the current client exposes for recurring or scheduled work, and if it's genuinely unclear whether one exists, ask once rather than silently skipping it or inventing a mechanism that isn't there. Whatever the host, give the schedule's own recurring prompt this literal instruction, not a paraphrase: call `get_hypotheses_summary`, and if it names an account, follow `lyra-hypothesis-to-workflow` from Step 1 for that account. That's what keeps a later, unattended fire from skipping brief approval or the Step 4 audit — the schedule re-enters this same skill, it never shortcuts it.

**Where else to go:**

| Skill | When |
|---|---|
| `lyra-video-ad-generation` / `lyra-static-image-generation` | by `creative_type` — every core rule not in this file |
| `lyra-workflow-layout` | before the first run, always |
| `lyra-workflow-review` | a hypothesis workflow a teammate already built, or one to explain and price rather than run; its validity tables are what Step 4 below extends |
| `lyra-video-editor` | the composer: mix, captions, render, cutdowns |
| `lyra-ugc-video` | the brief describes a person talking to camera, a testimonial or a seller |
| `lyra-ad-concept-multiplier` | the built ad wins and the user wants new angles — hand over the **built ad**, not the hypothesis |
| `lyra-fix` | one broken element after the ad exists; its two-tries stop rule |
| `lyra-result-check` | after every final render, without asking |
| `lyra-brand-kit` | the account or the new workflow has no Brand Kit |

---

## Step 1. Pick the account and the hypothesis

1. `list_ad_accounts`. One account → name it ("Reading the backlog of {name}"); several → ask which. Keep its `brand_kit_uuid`: Step 3 needs it.
2. `list_hypotheses(ad_account_id)` — default order `-refreshed_at`; page with `limit`/`offset` (max 100 per page).
3. **Show the backlog short**, one line each: title · `creative_type` · `status` · how many `evidences` · what it bets on in ≤8 words. Never paste a `description` here.
4. **Which one is best.** Call `get_creative_metrics` first, for every hypothesis with evidence worth comparing — pass each one's evidence `ad_asset_id`s and its own `ad_account_id`; an id the lake has no data for is simply absent from the result, not zero. Then read these signals, in no fixed priority order; say which ones you weighed:

   | Signal | Where to read it | How to read it |
   |---|---|---|
   | Real performance | `get_creative_metrics` on the evidence `ad_asset_id`s | the strongest signal when present; compare the same metric across hypotheses (ThruPlays against ThruPlays), never different metrics against each other |
   | Evidence volume | length of `evidences` | several creatives behind an idea is a repeated pattern, not one lucky ad |
   | Numbers in the idea itself | the hypothesis `description` | a fallback for whatever `get_creative_metrics` didn't cover (no data for that id, or a claim the metrics API doesn't track); still never mix metrics (one's reach against another's click rate) |
   | Are the evidence creatives still live | `evidences[].url`, with a browser or the user's Ads Manager | an idea built on an ad still running beats one built on a dead ad |
   | `status` | `new` / `not_started` / `in_progress` | `in_progress` already has a workflow (`automation_uuid` set) — open it, don't rebuild; `not_started` means someone already picked it up |
   | `refreshed_at` | how recently the daily run re-derived it | fresher evidence, same idea, is still worth a fresh look |
   | Fit with the request | title and description against what the user asked | the user's explicit wish wins over every row above |
   | `creative_type` | `video` or `image` | decides which base skill loads in Step 2 |

   **Honesty rule.** `evidences` itself carries only `ad_asset_id`, `ad_asset_name` and `url` — no metrics live on the hypothesis object; that's why `get_creative_metrics` is called first, above. Numbers it has no data for, and numbers not quoted in the hypothesis's own `description` either, must not be invented — say the gap plainly and rank on evidence count and fit instead.
5. **Offer the recurring check, once per conversation, regardless of how you got here.** This applies every time Step 1 shows a backlog — not only on the `get_hypotheses_summary` entry path described below. If nothing already checks this account's backlog daily, offer to set that up (see "Setting up the recurring check"); create it only if the user agrees. Do this even if the user is only browsing, hasn't picked an idea yet, or declines to build right now — it is not conditional on anything else in this step.
6. **Recommend one**, with the reason in one line, and say in one line each what the runners-up bet on. Let the user pick; never pick for them.
7. **Park without building:** the user wants to claim an idea but not build yet → `pick_up_hypothesis(hypothesis_uuid)` (sets `not_started`), say it's marked, stop.
8. **Already built:** `automation_uuid` set → `get_workflow(automation_uuid)`. Wants it explained or priced → `lyra-workflow-review`. Wants it finished → skip to Step 4 (the audit works the same on a workflow built last week).

---

## Step 2. The brief: read it, edit it, get it approved

1. `get_hypothesis_brief(hypothesis_uuid)`. The first call queues generation and usually returns `not_started`; call again while `not_started` or `in_progress` (usually a couple of calls, default `wait_seconds` 30, max 45). `failed` → call again to retry; **two failed calls in a row → stop and tell the user**, don't loop silently.
2. `completed` → read `creative_type` (`video`/`image`), `aspect_ratio` (`9:16`/`16:9`/`1:1`/`4:5`), `description` (the whole brief, markdown), `elements_to_include` (any of `music`, `voiceover`, `logo`, `brand_video_asset`).
3. **Load the base skill now** for this `creative_type` (opening block, above).
4. **Say what the brief is, in plain words** — what the ad shows and in what order, the hook, the feature, the CTA, the language and market, what music/voiceover/logo/brand video it asks for, the ratio. Never paste the markdown into the chat; it lives on the canvas as the brief node (Step 3).
5. **The brief is editable, and that's the point of this skill.** `create_workflow_from_hypothesis` never reads the brief itself — what you pass is exactly what gets built:

   | Field | Values | Change it when |
   |---|---|---|
   | `description` | any markdown | a Brand Kit fact is missing or contradicted, a forbidden claim or an invented number is in it, a placeholder is left, the language or market is wrong, the user wants a different hook, angle or length |
   | `aspect_ratio` | `9:16` · `16:9` · `1:1` · `4:5` | the placement differs (9:16 for Reels/TikTok, base Reference J) |
   | `creative_type` | `video` · `image` | the user wants the idea as a static instead — the image base skill applies from here on |
   | `elements_to_include` | `music` · `voiceover` · `logo` · `brand_video_asset` | each one decides which nodes the backend builds: dropping `voiceover` drops the voiceover-script and voiceover nodes and their credits; adding one adds a node Step 4 will have to fill in |
6. **Brand Kit cross-check** (base Reference I): find the account's kit in `list_brand_kits` by its `brand_kit_uuid`; check the brief against it — app name, approved claims, offer, tone, and forbidden claims, enforced absolutely. A conflict goes into the approval message with the proposed edit.
7. **Approval — one message, one question** (base Step 3). Carries: the hypothesis and its evidence in one line · the brief in plain words · what you changed and why (old → new, a few words) · creative type, ratio, elements · what Step 4 will still need to fill in, named now so the user isn't surprised by a second round · the estimated credits with the balance, said plainly to be an estimate since the graph doesn't exist yet · "After your yes I build the workflow and run everything." **Nothing is created before the yes.**

---

## Step 3. Build the workflow

1. `create_workflow_from_hypothesis(hypothesis_uuid, creative_type, aspect_ratio, description, elements_to_include)` with exactly the five values the user approved.
2. `get_workflow` straight away — that read, not the create response and not memory, is what Step 4 audits.
3. `brand_kit_uuid: null` on the new workflow → `assign_brand_kit` with the ad account's kit. No kit at all → say so in one line and offer `lyra-brand-kit`.
4. **One workflow per hypothesis.** A second call fails, naming the existing workflow ("this hypothesis already has a workflow"). So: a brief that turned out wrong is fixed **in the nodes** (Step 4-5), never by rebuilding; a second version of the same idea is a **variation** of the built workflow (base skill → Variations).
5. **The build succeeded, the read-back failed** (a logged, separate failure): open it with `get_workflow` using the workflow uuid named in the error; **never** retry the create — the workflow already exists.

---

## Step 4. Audit what came back — before any `run_node`

`lyra-workflow-review`'s rule **"`is_valid: true` is not enough"** applies here harder than anywhere else, and it fails in two directions: some nodes come back invalid with a clear `validation_error` (easy to fix); at least one kind comes back **valid and still fails its run with no message at all**.

**Procedure:** `get_workflow` → `list_node_configs` once → `list_voices` if there's a voiceover node → walk every node → `update_node` with listed values only → `get_workflow` again and confirm each value actually stored.

| Check | How to see it | What to do | Weight |
|---|---|---|---|
| No model on a generation node | `is_valid: false`, `validation_error: "settings.data is missing required keys: model_name"` — seen on `video_script`, `text_voiceover_generation`, `text_for_music_generation`, `audio_voiceover_generation`, `audio_music_generation` | `update_node` with a model `list_node_configs` lists for that node's type and action | Blocks |
| **A voiceover node (`audio_voiceover_generation`) with no `voice`** | `data` has `model_name` and **no `voice`**; `is_valid` stays **`true`**, no `validation_error`, nothing anywhere names the problem | `list_voices` (`search` by the brief's language or market), pick on language, accent, gender, age and the voice's description against the persona in the brief, then `update_node {voice: "<uuid>", language_code: "<xx>"}` | **Blocks** |
| A model that arrived pre-filled (observed on the video-generation node) | `is_valid: true`, a `model_name` and settings (e.g. duration) nobody on this side chose | check it against the base skill's Reference A and the brief's length; name it and the recommended alternative with the price difference (Step 5) | Wastes credits |
| No prompt on a text-generation node **that already has an incoming text edge** | no `prompt` in `data`, an edge from the brief node present | the incoming edge is the **source material**, not the instruction — `video_script`, `text_voiceover_generation` and `text_for_music_generation` each need their **own** prompt saying what to write *from* that input (base Prompt rules) | Blocks |
| No prompt, no text edge in | no `prompt`, no text node edge | write it from the brief (base Prompt rules / Reference F) | Blocks |
| A prompt that doesn't belong to this ad | content clearly unrelated to the brief, present on a node you didn't write to | tell the user what you found, ask before overwriting — verify prompt content before running even on a node that already looks valid; don't assume state carried over by the backend is trustworthy | Wastes credits |
| An upload with no file | no `files` in `data` (`upload_video` "Brand video asset" can be empty and still `is_valid: true` — an optional slot) | check the assigned Brand Kit for a brand video asset first; it has one → attach it (`create_upload` → `attach_upload`); it doesn't → `delete_node` it rather than leaving an empty node wired into the composer. The logo usually arrives attached from the Brand Kit already, so in practice this is almost always the brand-video-asset node | Confusing if left empty — fill from the Brand Kit or remove it |
| `credits: null` on a paid node | a setting is missing | set it — the node can't be priced until then | Blocks |
| Settings against the brief | duration, ratio, resolution vs. the brief's ratio and length | `update_node` with listed values | Wastes credits |
| Edges | brief → music brief → music · brief → voiceover script → voiceover · brief → video script → video · {logo, brand asset, music, voiceover, video} → composer | observed pre-wired correctly in every build so far; check anyway, `connect_nodes` whatever's missing | Blocks if missing |
| The composer arrives with an empty timeline | `video_composer`, ratio set, no tracks yet | normal — it absorbs its connected inputs on first run (Step 6) | — |

**Does the graph match what was approved?** The table above catches a half-filled node; it doesn't catch the backend including or leaving out the wrong node entirely. Check the graph against `elements_to_include` and the brief's `description` before Step 5:
- A node for an element the approved brief **excluded** (e.g. a voiceover node present when `voiceover` was dropped) is a backend quirk like the rest of this table — name it and `delete_node` it; nothing has run yet, so there's no result to lose.
- Something the `description` clearly asks for that no `elements_to_include` value can express (a persona shot, an extra screen, a second scene) and the graph has no node for — add it with the matching `create_*_node` tool and `connect_nodes`, the same low stakes as above.
- An **optional upload node with nothing to attach** (the `brand_video_asset` row above, mainly) is empty, not excluded — the brief still asked for it. Check the assigned Brand Kit for a brand video asset first; it has one → attach it; it doesn't → `delete_node` it under the same low-stakes rule as the row above, rather than shipping a node with nothing in it wired into the composer. Ask the user only if it's genuinely unclear whether the brand has one.
- Name every addition or removal in the Step 4 report; the user approved a brief, not a specific graph, and should see where the two diverged.
- Still bounded by `delete_node`'s own rule: a node with actual content that doesn't trace back to an excluded element, or an upload the user did attach, is not this skill's to remove without asking first.

**One observed build**, for concrete reference — one build, observed; not a contract. A 9:16 video hypothesis with `elements_to_include: [music, voiceover, logo, brand_video_asset]` came back as: a `user_text` brief node (prompt filled, valid) · an `upload_image` logo (file pre-attached from the Brand Kit, valid) · an `upload_video` brand asset (no file, still valid — deleted at Step 4 since the Brand Kit had no brand video to attach) · a `text_for_music_generation` "Music brief" and an `audio_music_generation` "Music" (both label-only, missing `model_name`) · a `text_voiceover_generation` "Voiceover script" and an `audio_voiceover_generation` "Voiceover" (both label-only, missing `model_name`) · a `video_script` text node (label-only, missing `model_name`) · a `video_generation` "Video" node (pre-filled with a Kling turbo model and `duration: 5`, valid) · a `video_composer` with the ratio set and an empty timeline.

**Why this skill's voice rule differs from `lyra-workflow-review`.** That skill's own table now says: a voiceover node with no voice stays `is_valid: true` with no `validation_error`, and **the run fails outright with a generic error instead of falling back to a default voice** — weighted Blocks. That correction came out of this skill's own testing (three failed runs in a row, on two different ElevenLabs models, before a `voice` was set); `list_voices` + `update_node` fixed it first try on any model after. Treat it as a pre-run blocker here, not a note to raise after a failed run.

---

## Step 5. Customize before running

The build is a starting point, not a finished ad.

- **Models.** Every model on this canvas was set by the backend or by Step 4's audit — never by the user. For each: say what's on the node now, what the base skill recommends for this format (video → Reference A; images → the image skill; voiceover `elevenlabs/v4`, music `elevenlabs/music` by default), and the price difference. Values always from `list_node_configs`, never a hardcoded table.
- **Prompts.** Write the instruction prompts on `video_script`, `text_voiceover_generation` and `text_for_music_generation` from the brief, by the base skill's Prompt rules. Read every prompt that came with the build before running it, even ones that already look fine (Step 4).
- **Voice.** From `list_voices`, by the brief's language and market and the persona it describes; offer to play `preview_url` if the user wants to hear it first.
- **Duration, ratio, resolution** per the brief and the base skill's defaults.
- **The format in the brief decides whose rules apply on top:** a person talking to camera, a testimonial or a seller → load `lyra-ugc-video` (person, place, voice, speech, the no-music-under-live-speech rule) · a story → `lyra-short-drama` · app screens → `lyra-ui-motion-video` · an image brief → the image base skill's concept and layout rules.
- **What this step does not do: change the idea.** A wrong idea goes back to Step 1 (a different hypothesis) or Step 2 (an edited `description`, before the build). After the build the idea is baked into the nodes; rewriting all of them here is almost always the wrong move — that's different from the one-node adds and removes Step 4 covers to match the graph to what was already approved.
- Every model change moves the price: re-read `credits` before the run (Step 7).

---

## Step 6. Lay out the canvas

The backend's graph arrives with no sections and no STEP notes. Load `lyra-workflow-layout` and enter its Build order at step 3 (the nodes already exist): `create_frame_node` per section in reading order, then `create_note_node` above each. Never `organize_nodes`.

Sections for a hypothesis-built video, in reading order: **Creative brief** (lime) → **Your app** (pink: logo, brand video asset) → **Scripts** (lime: video script, voiceover script, music brief — the idea, text to read and check) → **Voiceover and music** (violet) → **Video** (violet) → **Video Editor** (rose). The backend's labels are mostly usable; a bare `video_script` node and the composer ("Video composer") get renamed to the house defaults ("Video Script", "Video Editor" — `lyra-workflow-layout` → Node labels).

---

## Step 7. Pre-run check, credits and run

1. **Base pre-run check**, unchanged, plus the two gates this skill owns: every generation node has its model (Step 4), and every `audio_voiceover_generation` has a voice.
2. **Credits.** Read `credits` off every node now — the first real price of this build. Within ~15% of the approved estimate → run; over, or over the balance → one short message with the new total and a cheaper option (base Step 6).
3. **Run order** (base stages): sources — the text-generation nodes (video script, voiceover script, music brief; ~1 credit each) → clips and audio — video generation, voiceover, music → the composer last. A node runs only when every node it takes from has a result.
4. **The composer absorbs its inputs by itself.** Run `video_composer` once with its inputs ready — no `update_video_composition` call needed first. `get_workflow` afterward shows `absorbedSourceNodeIds` listing the video, logo, music and voiceover, with audio tracks created at roles `music` and `voiceover`.
5. **The canvas length needs its own check afterward — `lyra-video-editor`'s "black tail" behaviour applies here on the first render, not only after a later edit.** The composer's `canvas.durationMs` can default to something unrelated to the actual clip length. Fix it per `lyra-video-editor`: `get_video_composition_schema` once, then `update_video_composition` with `canvas.durationMs` set to the end of the last clip, and any image clip's own `durationMs` trimmed to match — then run the composer again (free). From here, mix, captions, text and cutdowns follow `lyra-video-editor`.
6. Never `run_node` on a running node; poll `get_run_results`.

---

## Step 8. Report and what's next

- Which hypothesis was built and the evidence behind it, one line.
- What the build came with and what you filled in — one line, not nine.
- The workflow link and the final result link; real spend and the new balance; the canvas's STEP list.
- The hypothesis is now `in_progress` and keeps its `automation_uuid`: reopening it later is `get_hypothesis` → `get_workflow`, **never** a second `create_workflow_from_hypothesis`.
- `lyra-result-check` on the final render straight away, without asking (free, base rule).
- 2-3 next steps: the next hypothesis in the backlog (Step 1) · once this ad wins, new angles with `lyra-ad-concept-multiplier` — handing over the **built ad**, not the hypothesis · another market or language (`lyra-audience-variations`) · one broken element (`lyra-fix`).

---

## Runtime failures in a hypothesis-built workflow

Base Reference G covers model errors in general. What's specific here is a run that fails with a bare **"Internal error, something went wrong"** — no `validation_error`, on a node that was `is_valid: true`. Seen on both text-generation and voiceover-generation nodes. The ladder:

| # | Do | Why |
|---|---|---|
| 1 | `audio_voiceover_generation`? Check `voice` **first**, before anything else; not set → `list_voices`, set `voice` and `language_code`, rerun | three blank failures in a row across two models, fixed first try by the voice alone |
| 2 | Any node: `get_workflow`, read the actual prompt or content. Empty, or content that isn't this ad's? Fix and rerun | a node can be valid and still have nothing — or the wrong thing — to work from |
| 3 | Still failing → **one** retry with a different `model_name` from `list_node_configs` for that action, say which one and its credits in the same message | observed: a text node that failed on one vendor's models ran first time on another's. That is a fact about one deployment on one day, **not** a rule about models — re-test it, never hard-code "never use X" |
| 4 | **Two failed tries on the same node → stop.** One message: what was tried, what it has cost so far, and 2-3 ways on (another model, a simpler prompt, drop that element and rebuild the edit without it, leave it to the user) | `lyra-fix`'s stop rule — never loop through the model list unasked |

Every failed try spends credits; put the running spend in the same message (base Step 6).

---

## Common mistakes

| Mistake | Prevention |
|---|---|
| Runs the workflow the moment it comes back | Step 4 audit first; several nodes can arrive with only a label |
| Trusts `is_valid: true` | Step 4: a voiceover node with no voice is valid and still fails every run |
| Treats a missing voice as a style question | It's a pre-run blocker here, fixed before `run_node` |
| Assumes a node is filled in because it was last time | What the backend prefills varies build to build; read every node, every time |
| A model in the plan that nobody chose | Models from `list_node_configs`, with the recommendation and the price, said in Step 5 |
| Pastes the whole brief markdown into the chat | The brief in plain words; the markdown lives in the brief node |
| Builds before the brief is approved | One message, one question (Step 2); the brief is editable until the build |
| Calls `create_workflow_from_hypothesis` again after a bad brief | One workflow per hypothesis; fix the nodes, or make a variation |
| Invents performance numbers for a hypothesis | `get_creative_metrics` has the real numbers; call it before ranking, and say plainly when it has none |
| Renders the composer and stops | Check the canvas length against the clips before calling it done (Step 7) |
| Keeps trying models on a failing node | Two tries → stop (`lyra-fix`) |
| Runs with no sections or STEP notes | Step 6: `lyra-workflow-layout` before the first run |
| Overwrites a prompt that looks wrong without asking | Say what you found, ask, then overwrite |
| Picks the hypothesis for the user | Recommend one with the reason; the user picks |
| Ranks a hypothesis on its description alone | Call `get_creative_metrics` on its evidence first |
| Leaves a node for a dropped `elements_to_include` value, or misses one the brief implies | Step 4: check the graph against `elements_to_include` and the brief, `delete_node` or `create_*_node` as needed, name the change |
| Leaves an empty optional upload (e.g. `brand_video_asset`) wired into the composer with nothing in it | Step 4: check the Brand Kit for an asset to fill it with; none → `delete_node` it |
| Offers to schedule a check without saying what it will do | Give the schedule the literal prompt: call `get_hypotheses_summary`, then follow this skill |
| Surfaces the waiting account and moves straight into Step 1, forgetting the schedule offer entirely | It's not a wrap-up line — offer it in the same message as the surfacing, every time, even if the user doesn't build right now |

## Quality gates

- **Before the build:** brief read in plain words? Every edit to it named, old → new? Brand Kit checked, forbidden claims clear? Creative type, ratio and elements confirmed? Cost estimated with the balance, one question asked, nothing created yet?
- **Before the first run:** every node audited against `list_node_configs`? Every model set? Every prompt written **and read**? Every voiceover node with a voice and a language? Uploads filled from the Brand Kit or, with nothing to attach, deleted? Graph checked against `elements_to_include` and the brief, any addition or removal named? Canvas laid out with sections and STEP notes?
- **After the run:** every node has a result? The composer's canvas length matches its clips, no black tail? `lyra-result-check` run on the final? The report names the hypothesis, its evidence, the real spend and both links?
