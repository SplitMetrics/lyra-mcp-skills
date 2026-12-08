# Steps 2, 3 and 6. Concept, plan, approval, credits

## Step 2. Concept and plan

Short: readable in under a minute.

**Concept:** 2–4 lines per deliverable (the base skill's Concept; a concept card by `lyra-ad-standard`). N deliverables = N distinct ideas; more takes of one idea is `count` on a node, not more nodes.

**Explain it in plain words** before the node table, so a user who has never built a workflow understands what will happen: what the ad will show (a video second by second: hook → pain → product → proof → CTA → end card; a static: what the eye reads first, second, last) · what Claude will generate and in what order (e.g. "first the character photo, then the phone shot with your screen, then one 15 s clip, then voice and music, then the edit") · why this way (one line: e.g. "one clip keeps the person identical in every shot") · what the user gets at the end and what they can change on the canvas. Short and friendly, no node jargon; the node table follows for those who want it.

**Plan:** name the matching row of the base skill's "Best way to build it" in one line, then list the nodes in a table: # · node label · node, model, key settings · inputs (role) · stage. The base skill has a worked example (`../lyra-video-ad-generation/references/video-steps.md`; statics: `lyra-static-image-generation`). Two different people are two rows, "Character A · …" and "Character B · …" (`two-people.md`). Say in one line why you split the build into more nodes, or don't (one clip, one image by default).

Stages: **1** = sources (uploads, people, product or phone shots, voiceover, music; fast and cheap) · **2** = built on finished sources (the ads, the clips) · **3** = assembly or adaptation (Video Editor; other sizes and languages).

**Cost:** the plan's total in credits, from the base skill's credit prices (`../lyra-video-ad-generation/references/models.md`, `../lyra-static-image-generation/references/models.md`), count and duration included, next to the balance: "≈ 500 credits · balance 47 424".

## Step 3. Approval
**One message, one question.** Everything the user has to decide goes into one message: the concept, the plan with models and quality, any question you still have, and the **cost in credits** with the balance (Step 6). It ends with one question that covers all of it, e.g. "Does the concept, Seedance 2.5 in 720p and ≈ 500 credits (of your 47 424) work for you? After your yes I build the workflow and run everything." (Answers already given in the quiz, captions included, are not asked again; if the quiz was skipped, videos with speech include the captions question, `lyra-video-editor` → Captions.) Never a separate question about money or about running. **The approval is a card too:** "Yes, build and run (≈ 500 credits) · Change something · A cheaper version (≈ 340)", the concept and plan in the message above it.

On corrections, show only what changed, with the new cost, and ask again. Don't create anything in Lyra before a clear yes. This yes also starts the run: after it, build and run everything without asking again (Step 6).

## Step 6. Credits and run
**Where the prices are.** `get_workflow` returns `credits` on every node: the estimated credits of one run of it (null = free: uploads, Video Editor, notes, user text; a Section shows the sum of its nodes; null on a paid node means a setting is missing, e.g. no resolution on Nano Banana 2: set it). Before the build, estimate with the base skill's credit prices; after the build, read the real numbers off the nodes.

1. **In the plan (Steps 2–3):** the estimated total and the balance (`list_workspaces`), inside the one approval message.
2. **After the build, before running:** add up `credits` of every node that will run. Within ~15% of the approved estimate and within the balance → run everything, stage by stage (Step 7), with no question. More than ~15% over, or over the balance → one short message: the new total, why, and a cheaper option (fewer ideas, lower count, a lower resolution, a cheaper model from the base skill's ladder); run after the answer.
3. **Reruns and follow-ups:** give the rerun's credits in the same message as the change ("Changed the prompt; rerunning Clip 1 and the Video Editor, 428 credits") and run, unless the user asked to check first.
4. **After the run:** the real spend (balance before − after) and the new balance.
5. Every generated person comes as two nodes, A and B (`two-people.md`): both run first, both are shown in the chat, the user picks with a card, and only then the stages that use the person run. This planned stop is said in the approval message.
6. The smaller skills' **Run options** sections give the run order and what each stage holds: run all of it in that order, without offering the options. A staged run (the look first, then the rest) only when the user asks for it, or when the plan is expensive and the look should be approved first: then say so in the approval message, with each stage's credits, and run the next stage on the user's yes to the look.
7. No `credits` on the nodes at all (the field is gone): estimate with the base skill's prices, say it's an estimate, and keep the same one-question flow.
