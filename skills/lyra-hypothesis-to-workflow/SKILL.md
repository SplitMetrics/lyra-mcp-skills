---
name: lyra-hypothesis-to-workflow
description: Builds a mobile app ad in Lyra from a connected ad account's hypothesis backlog - lists the account's creative ideas with the real performance behind each one (get_creative_metrics), helps the user pick the best-evidenced one, edits the generated creative brief with them before anything is built, calls create_workflow_from_hypothesis, audits and fills in every node of the graph the backend returns, lays out the canvas and runs it; also covers setting up a recurring daily check of the backlog. Use for "what should we test next for sumup france", "show the hypotheses for this ad account", "what's in our test backlog", "which idea has the best evidence", "build the top hypothesis", "turn this hypothesis into an ad", "create a workflow from this hypothesis", "pick up this idea for later", "the workflow Lyra built from our idea won't run", "fill in the missing models in the generated workflow", "check our test backlog every day". Not for new angles on an ad that already won (lyra-ad-concept-multiplier, whose "Creative Hypotheses" is Lyra's canvas node, a different thing from this account backlog), one element of a finished ad (lyra-fix), or a workflow built by hand or from a template (lyra-workflow-review). Core video and image rules come from lyra-video-ad-generation and lyra-static-image-generation.
---

# lyra-hypothesis-to-workflow

The only Lyra skill whose workflow is built by the backend, not by Claude. A connected ad account has a hypothesis backlog — creative ideas Lyra's daily run derives from the account's own past creatives, each with the evidence behind it. This skill reads that backlog, helps the user pick the best-evidenced idea, gets its generated brief approved (edited or as is), builds the workflow with one tool call, then audits every node the backend returned before a single credit is spent on it.

**The goal.** The user asks what to test next (or names an account) and gets back: the best-evidenced idea from their own backlog, a brief they agreed to, and a finished ad — with every blank the backend left named and filled before anything runs.

**The one thing to understand.** `create_workflow_from_hypothesis` passes the approved brief to Lyra's backend and hands back whatever graph the backend built. There is no template behind it and no default this skill controls — no default model, prompt or voice. Some nodes come filled in, some with only a label, and which ones varies between builds. Read every node back (Step 4) on every build; never assume a node is ready because it was last time.

## Load these first

Load each with the Skill tool, `get_skill` on the Lyra MCP server, or by reading its SKILL.md, unless already loaded in this conversation.

- **Base skill, by `creative_type`:** `lyra-video-ad-generation` for `video`, `lyra-static-image-generation` for `image`. The type is only known once `get_hypothesis_brief` completes (Step 2), so load it there; `list_ad_accounts` and `list_hypotheses` need nothing yet. Everything not written here follows the base skill: credits, pre-run check, picking a result, links, open canvas, runtime failures, prompt rules, Brand Kit. If they disagree, the user wins, then this file, then the base skill.
- **`lyra-workflow-layout`, now.** A required step of every build: the canvas is laid out **before the first `run_node`** (the base pre-run check stops any run on an unlaid canvas). The nodes already exist, so enter its Build order at step 3 (Sections), not step 2. Never call `organize_nodes` on a canvas with STEP notes.

## Context

**Two things called a hypothesis.** Don't conflate this backlog with Lyra's canvas vocabulary:

| Where | What it is | Which skill |
|---|---|---|
| `list_hypotheses` on a connected ad account | a backlog idea the daily run derived from the account's own creatives, with `evidences` behind it | this file |
| Lyra's **Creative Hypotheses** canvas node (`new_angle`, `new_persona`, `new_concept`, `improve`) | cards for iterating on a winner that already exists on a canvas | `lyra-ad-concept-multiplier` |
| "Hypothesis" inside any brief ("We believe [audience] will… because…") | one line of a concept, in every Lyra skill | the loaded base skill, Reference B |

**Before you start.** `list_ad_accounts` needs at least one Meta ad account connected to the workspace. The hypothesis tools need the **Test plan** feature on the selected workspace; a 403 comes back as "Test plan is not enabled for this workspace" — say it plainly and stop, there is no fallback.

**Arriving from `get_hypotheses_summary`.** That tool is called early in a session and, unprompted, raises any account with ideas waiting. It is a separate entry point into this same skill: it already hands you an `ad_account_id`, a `hypothesis_uuid` and a title, so skip Step 1's account and backlog listing and go straight to Step 2 with that `hypothesis_uuid` (unless the user names a different idea once the backlog is open, which means Step 1).

**Where else to go:**

| Skill | When |
|---|---|
| `lyra-workflow-review` | a hypothesis workflow a teammate already built, or one to explain and price rather than run; its validity tables are what Step 4 extends |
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
4. **Which one is best.** Call `get_creative_metrics` first, for every hypothesis with evidence worth comparing — pass each one's evidence `ad_asset_id`s and its own `ad_account_id`; an id the lake has no data for is absent from the result, not zero. Then read these signals, in no fixed priority order, and say which you weighed:

   | Signal | Where to read it | How to read it |
   |---|---|---|
   | Real performance | `get_creative_metrics` on the evidence `ad_asset_id`s | the strongest signal when present; compare the same metric across hypotheses (ThruPlays against ThruPlays), never different metrics against each other |
   | Evidence volume | length of `evidences` | several creatives behind an idea is a repeated pattern, not one lucky ad |
   | Numbers in the idea itself | the hypothesis `description` | fallback for what `get_creative_metrics` didn't cover; still never mix metrics |
   | Evidence creatives still live | `evidences[].url`, with a browser or the user's Ads Manager | an idea built on an ad still running beats one built on a dead ad |
   | `status` | `new` / `not_started` / `in_progress` | `in_progress` already has a workflow (`automation_uuid` set) — open it, don't rebuild; `not_started` means someone already picked it up |
   | `refreshed_at` | how recently the daily run re-derived it | fresher evidence, same idea, is worth a fresh look |
   | Fit with the request | title and description against what the user asked | the user's explicit wish wins over every row above |
   | `creative_type` | `video` or `image` | decides which base skill loads in Step 2 |

   **Honesty rule.** `evidences` carries only `ad_asset_id`, `ad_asset_name` and `url` — no metrics live on the hypothesis object. Numbers `get_creative_metrics` has no data for, and numbers not quoted in the hypothesis's own `description`, must not be invented — say the gap plainly and rank on evidence count and fit instead.
5. **Offer the recurring check** — once per conversation, on every entry path (here, or when arriving from `get_hypotheses_summary`), even if the user is only browsing or declines to build. See "Recurring check" below. Create it only if they agree.
6. **Recommend one**, with the reason in one line, and say in one line each what the runners-up bet on. Let the user pick; never pick for them.
7. **Park without building:** the user wants to claim an idea but not build yet → `pick_up_hypothesis(hypothesis_uuid)` (sets `not_started`), say it's marked, stop.
8. **Already built:** `automation_uuid` set → `get_workflow(automation_uuid)`. Wants it explained or priced → `lyra-workflow-review`. Wants it finished → skip to Step 4 (the audit works the same on a workflow built last week).

### Recurring check

Offer it if nothing already checks this account's backlog daily. Cadence is daily — the backlog only refreshes once a day (`refreshed_at`), so anything tighter finds nothing new. How to set one up is host-specific (a scheduling skill or slash command, a Tasks/routines feature, or none); use whatever the current client exposes, and if it's unclear whether one exists, ask once rather than skipping it or inventing a mechanism. Whatever the host, give the schedule's recurring prompt this literal instruction, not a paraphrase: *call `get_hypotheses_summary`, and if it names an account, follow `lyra-hypothesis-to-workflow` from Step 1 for that account.* That keeps an unattended fire from skipping brief approval or the Step 4 audit.

---

## Step 2. The brief: read it, edit it, get it approved

1. `get_hypothesis_brief(hypothesis_uuid)`. The first call queues generation and usually returns `not_started`; call again while `not_started` or `in_progress` (usually a couple of calls, default `wait_seconds` 30, max 45). `failed` → call again to retry; **two failed calls in a row → stop and tell the user**, don't loop silently.
2. `completed` → read `creative_type` (`video`/`image`), `aspect_ratio` (`9:16`/`16:9`/`1:1`/`4:5`), `description` (the whole brief, markdown), `elements_to_include` (any of `music`, `voiceover`, `logo`, `brand_video_asset`). **Load the base skill** for this `creative_type` now.
3. **Say what the brief is, in plain words** — what the ad shows and in what order, the hook, the feature, the CTA, the language and market, what music/voiceover/logo/brand video it asks for, the ratio. Never paste the markdown into the chat; it lives on the canvas as the brief node.
4. **The brief is editable, and that's the point of this skill.** `create_workflow_from_hypothesis` never reads the brief itself — what you pass is exactly what gets built:

   | Field | Values | Change it when |
   |---|---|---|
   | `description` | any markdown | a Brand Kit fact is missing or contradicted, a forbidden claim or an invented number is in it, a placeholder is left, the language or market is wrong, the user wants a different hook, angle or length |
   | `aspect_ratio` | `9:16` · `16:9` · `1:1` · `4:5` | the placement differs (9:16 for Reels/TikTok, base Reference J) |
   | `creative_type` | `video` · `image` | the user wants the idea as a static instead — the image base skill applies from here on |
   | `elements_to_include` | `music` · `voiceover` · `logo` · `brand_video_asset` | each decides which nodes the backend builds: dropping `voiceover` drops the voiceover-script and voiceover nodes and their credits; adding one adds a node Step 4 must fill in |
5. **Brand Kit cross-check** (base Reference I): find the account's kit in `list_brand_kits` by its `brand_kit_uuid`; check the brief against it — app name, approved claims, offer, tone, and forbidden claims, enforced absolutely. A conflict goes into the approval message with the proposed edit.
6. **Approval — one message, one question** (base Step 3). Carries: the hypothesis and its evidence in one line · the brief in plain words · what you changed and why (old → new, a few words) · creative type, ratio, elements · what Step 4 will still need to fill in, named now so there's no second round · the estimated credits with the balance, said plainly to be an estimate since the graph doesn't exist yet · "After your yes I build the workflow and run everything." **Nothing is created before the yes.**

---

## Step 3. Build the workflow

1. `create_workflow_from_hypothesis(hypothesis_uuid, creative_type, aspect_ratio, description, elements_to_include)` with exactly the five values the user approved.
2. `get_workflow` straight away — that read, not the create response and not memory, is what Step 4 audits.
3. `brand_kit_uuid: null` on the new workflow → `assign_brand_kit` with the ad account's kit. No kit at all → say so in one line and offer `lyra-brand-kit`.
4. **One workflow per hypothesis.** A second call fails, naming the existing workflow. A brief that turned out wrong is fixed **in the nodes** (Steps 4–5), never by rebuilding; a second version of the same idea is a **variation** of the built workflow (base skill → Variations).
5. **Build succeeded, read-back failed** (a logged, separate failure): open it with `get_workflow` using the workflow uuid named in the error; **never** retry the create — the workflow already exists.

---

## Step 4. Audit what came back — before any `run_node`

`lyra-workflow-review`'s rule **"`is_valid: true` is not enough"** applies here harder than anywhere: some nodes come back invalid with a clear `validation_error` (easy to fix); at least one kind comes back **valid and still fails its run with no message at all**.

**Procedure:** `get_workflow` → `list_node_configs` once → `list_voices` if there's a voiceover node → walk every node → `update_node` with listed values only → `get_workflow` again and confirm each value stored.

| Check | How to see it | What to do | Weight |
|---|---|---|---|
| No model on a generation node | `is_valid: false`, `validation_error: "settings.data is missing required keys: model_name"` — seen on `video_script`, `text_voiceover_generation`, `text_for_music_generation`, `audio_voiceover_generation`, `audio_music_generation` | `update_node` with a model `list_node_configs` lists for that node's type and action | Blocks |
| **Voiceover node (`audio_voiceover_generation`) with no `voice`** | `data` has `model_name` and **no `voice`**; `is_valid` stays **`true`**, no `validation_error`, nothing names the problem. The run then fails outright with a generic "Internal error, something went wrong" — no fallback to a default voice | `list_voices` (`search` by the brief's language or market); pick on language, accent, gender, age and description against the persona in the brief; `update_node {voice: "<uuid>", language_code: "<xx>"}`. Offer `preview_url` if the user wants to hear it | **Blocks** |
| Model arrived pre-filled (seen on the video-generation node) | `is_valid: true`, a `model_name` and settings (e.g. duration) nobody here chose | check against the base skill's Reference A and the brief's length; name it and the recommended alternative with the price difference (Step 5) | Wastes credits |
| No prompt on a text-generation node **that already has an incoming text edge** | no `prompt` in `data`, an edge from the brief node present | the edge is the **source material**, not the instruction — `video_script`, `text_voiceover_generation` and `text_for_music_generation` each need their **own** prompt saying what to write *from* that input (base Prompt rules) | Blocks |
| No prompt, no text edge in | no `prompt`, no text edge | write it from the brief (base Prompt rules / Reference F) | Blocks |
| A prompt that doesn't belong to this ad | content clearly unrelated to the brief, on a node you didn't write to | say what you found, ask before overwriting; verify prompt content even on nodes that look valid — backend-carried state isn't automatically trustworthy | Wastes credits |
| An upload with no file | no `files` in `data` (`upload_video` "Brand video asset" can be empty and still `is_valid: true` — an optional slot) | check the assigned Brand Kit for a brand video asset: it has one → attach it (`create_upload` → `attach_upload`); none → `delete_node` it rather than leave an empty node wired into the composer. The logo usually arrives attached from the Brand Kit, so in practice this is almost always the brand-video-asset node. Ask the user only if it's genuinely unclear whether the brand has one | Confusing if left empty |
| `credits: null` on a paid node | a setting is missing | set it — the node can't be priced until then | Blocks |
| Settings against the brief | duration, ratio, resolution vs. the brief's ratio and length | `update_node` with listed values | Wastes credits |
| Edges | brief → music brief → music · brief → voiceover script → voiceover · brief → video script → video · {logo, brand asset, music, voiceover, video} → composer | observed pre-wired correctly in every build so far; check anyway, `connect_nodes` whatever's missing | Blocks if missing |
| Composer arrives with an empty timeline | `video_composer`, ratio set, no tracks yet | normal — it absorbs its connected inputs on first run (Step 7) | — |

**Does the graph match what was approved?** The table catches a half-filled node, not the backend including or omitting the wrong node entirely. Check the graph against `elements_to_include` and the brief's `description` before Step 5:
- A node for an element the brief **excluded** (e.g. a voiceover node when `voiceover` was dropped) → name it and `delete_node` it; nothing has run, so there's no result to lose.
- Something the `description` clearly asks for that no `elements_to_include` value can express (a persona shot, an extra screen, a second scene) with no node in the graph → add it with the matching `create_*_node` tool and `connect_nodes`.
- Name every addition or removal in the Step 4 report; the user approved a brief, not a specific graph, and should see where the two diverged.
- Bounded by `delete_node`'s own rule: a node with actual content that doesn't trace back to an excluded element, or an upload the user did attach, is not this skill's to remove without asking first.

**One observed build** (not a contract): a 9:16 video hypothesis with `elements_to_include: [music, voiceover, logo, brand_video_asset]` came back as a `user_text` brief (filled, valid) · an `upload_image` logo (pre-attached from the Brand Kit, valid) · an `upload_video` brand asset (no file, still valid — deleted since the Brand Kit had none) · `text_for_music_generation` + `audio_music_generation` (label-only, no `model_name`) · `text_voiceover_generation` + `audio_voiceover_generation` (label-only, no `model_name`) · a `video_script` (label-only, no `model_name`) · a `video_generation` (pre-filled with a Kling turbo model, `duration: 5`, valid) · a `video_composer` with the ratio set and an empty timeline.

---

## Step 5. Customize before running

The build is a starting point, not a finished ad.

- **Models.** Every model on this canvas was set by the backend or by Step 4 — never by the user. For each: say what's on the node now, what the base skill recommends for this format (video → Reference A; images → the image skill; voiceover `elevenlabs/v4`, music `elevenlabs/music` by default), and the price difference. Values always from `list_node_configs`, never a hardcoded table.
- **Prompts.** Write the instruction prompts on `video_script`, `text_voiceover_generation` and `text_for_music_generation` from the brief, by the base skill's Prompt rules. Read every prompt that came with the build before running, even ones that look fine.
- **Duration, ratio, resolution** per the brief and the base skill's defaults. (Voice is settled in Step 4.)
- **The brief's format decides whose rules apply on top:** a person talking to camera, a testimonial or a seller → `lyra-ugc-video` (person, place, voice, speech, no music under live speech) · a story → `lyra-short-drama` · app screens → `lyra-ui-motion-video` · an image brief → the image base skill's concept and layout rules.
- **This step does not change the idea.** A wrong idea goes back to Step 1 (a different hypothesis) or Step 2 (an edited `description`, before the build). After the build the idea is baked into the nodes; rewriting all of them is almost always the wrong move — distinct from the one-node adds and removes Step 4 covers.
- Every model change moves the price: re-read `credits` before the run (Step 7).

---

## Step 6. Lay out the canvas

The backend's graph arrives with no sections and no STEP notes. Per "Load these first": enter `lyra-workflow-layout`'s Build order at step 3 — `create_frame_node` per section in reading order, then `create_note_node` above each.

Sections for a hypothesis-built video, in reading order: **Creative brief** (lime) → **Your app** (pink: logo, brand video asset) → **Scripts** (lime: video script, voiceover script, music brief) → **Voiceover and music** (violet) → **Video** (violet) → **Video Editor** (rose). The backend's labels are mostly usable; a bare `video_script` node and the composer ("Video composer") get the house defaults ("Video Script", "Video Editor" — `lyra-workflow-layout` → Node labels).

---

## Step 7. Pre-run check, credits and run

1. **Base pre-run check**, unchanged, plus this skill's two gates: every generation node has its model, and every `audio_voiceover_generation` has a voice (both Step 4).
2. **Credits.** Read `credits` off every node — the first real price of this build. Within ~15% of the approved estimate → run; over, or over the balance → one short message with the new total and a cheaper option (base Step 6).
3. **Run order** (base stages): sources — the text-generation nodes (video script, voiceover script, music brief; ~1 credit each) → clips and audio — video generation, voiceover, music → the composer last. A node runs only when every node it takes from has a result.
4. **The composer absorbs its inputs by itself.** Run `video_composer` once with its inputs ready — no `update_video_composition` first. `get_workflow` afterward shows `absorbedSourceNodeIds` listing the video, logo, music and voiceover, with audio tracks at roles `music` and `voiceover`.
5. **Check the canvas length afterward** — `lyra-video-editor`'s "black tail" behaviour applies on the first render, not only after a later edit. The composer's `canvas.durationMs` can default to something unrelated to the clip length. Per `lyra-video-editor`: `get_video_composition_schema` once, then `update_video_composition` with `canvas.durationMs` set to the end of the last clip and any image clip's own `durationMs` trimmed to match — then run the composer again (free). From here, mix, captions, text and cutdowns follow `lyra-video-editor`.
6. Never `run_node` on a running node; poll `get_run_results`.

---

## Step 8. Report and what's next

- Which hypothesis was built and the evidence behind it, one line.
- What the build came with and what you filled in — one line, not nine.
- The workflow link and the final result link; real spend and the new balance; the canvas's STEP list.
- The hypothesis is now `in_progress` and keeps its `automation_uuid`: reopening it later is `get_hypothesis` → `get_workflow`, **never** a second `create_workflow_from_hypothesis`.
- `lyra-result-check` on the final render straight away, without asking (free, base rule).
- 2-3 next steps: the next hypothesis in the backlog (Step 1) · once this ad wins, new angles with `lyra-ad-concept-multiplier` — handing over the **built ad** · another market or language (`lyra-audience-variations`) · one broken element (`lyra-fix`).

---

## Runtime failures in a hypothesis-built workflow

Base Reference G covers model errors in general. What's specific here is a run failing with a bare **"Internal error, something went wrong"** — no `validation_error`, on a node that was `is_valid: true`; seen on text-generation and voiceover nodes. The ladder:

| # | Do | Why |
|---|---|---|
| 1 | `audio_voiceover_generation`? Check `voice` **first**; not set → Step 4's voice fix, rerun | three blank failures in a row across two models, fixed first try by the voice alone |
| 2 | Any node: `get_workflow`, read the actual prompt or content. Empty, or not this ad's? Fix and rerun | a node can be valid and still have nothing — or the wrong thing — to work from |
| 3 | Still failing → **one** retry with a different `model_name` from `list_node_configs` for that action; say which and its credits in the same message | observed once: a text node failed on one vendor's models and ran first time on another's — a fact about one deployment on one day, **not** a rule; re-test it, never hard-code "never use X" |
| 4 | **Two failed tries on the same node → stop.** One message: what was tried, what it has cost, and 2-3 ways on (another model, a simpler prompt, drop that element and rebuild the edit without it, leave it to the user) | `lyra-fix`'s stop rule — never loop through the model list unasked |

Every failed try spends credits; put the running spend in the same message (base Step 6).

---

## Checklist

**Before the build:** brief read in plain words, every edit named old → new? Brand Kit checked, forbidden claims clear? Creative type, ratio and elements confirmed? Cost estimated with the balance, one question asked, nothing created yet? Hypothesis picked by the user, ranked on `get_creative_metrics` rather than its description alone?

**Before the first run:** every node audited against `list_node_configs` — models set, prompts written **and read**, voiceovers with voice and language, uploads filled from the Brand Kit or deleted? Graph checked against `elements_to_include` and the brief, additions and removals named? No overwritten prompt without asking? Canvas laid out with sections and STEP notes, never `organize_nodes`? No failing node retried more than twice?

**After the run:** every node has a result? Composer canvas length matches its clips, no black tail? `lyra-result-check` run on the final? Report names the hypothesis, its evidence, the real spend and both links? Recurring check offered once?
