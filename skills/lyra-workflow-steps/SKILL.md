---
name: lyra-workflow-steps
description: The 8 steps every Lyra build follows, for videos and images alike - context and the intake quiz, concept and plan, one approval message with the cost, build, the pre-run check, credits and run, run and report, verify - plus variations instead of new workflows, two different people A and B, picking results, links in reports, follow-ups, failures, base prompt rules and the common mistakes. Read it at the start of any Lyra ad build, together with the base skill of the format (lyra-video-ad-generation or lyra-static-image-generation). Not used on its own.
---

# lyra-workflow-steps

How every Lyra skill works, whatever it makes. The base skill of the format adds what is specific: the quiz questions, the plan example, the canvas sections, the run order, prices, prompt rules and quality gates (`lyra-video-ad-generation` for video, `lyra-static-image-generation` for images). Open each reference only at the step that names it.

**Deliverable:** a Lyra workflow in which every planned node has been generated. The user opens the canvas and finds the results, the prompts that produced them, and a graph they can edit and rerun for the next app, angle, size or market.

**Whose instructions win:** (1) the user's explicit instructions in this chat · (2) the skills' best practices and defaults · (3) the Brand Kit: real app facts, claims, value proposition, features, audience, colors. Best practices are defaults, not rules for the user. When a user's choice will likely hurt the result, follow it and say once in the plan what you'd do instead and why; don't argue twice. When a choice breaks a hard limit, explain and offer the closest build that works.

## Five checkpoints in every build (not optional)

Each one shows in the chat, so a reader of the transcript can tick it off.

0. **The quiz, in three rounds, before any concept, script or price is presented as decided:** the idea → the script → production (`references/quiz.md`). A detailed brief is the start of the quiz, not a replacement for it. The user picks the pain, the concept, the person, the hook, the story and the ending from cards and approves the script word for word. Asking only about the model and the length is a fail.
1. **Reference analysed in Lyra.** Any reference the user gives (a video, a static, a competitor ad, a winner to vary) goes through a Creative Analysis node before the script or concept (`create_pattern_import_node`, then `run_node`). Claude and ChatGPT can't hear a video and miss frames; the node hears and sees it. Say in the plan what it found. A failed analysis: retry once with the other model the node offers, then say so and go on from your own look.
2. **The plan with its credits, and a yes,** before any `run_node` (Step 3). Evals cost credits too: they are in the total.
3. **Every run finished before the next step.** A stage is done only when `get_run_results` says `completed` for every node in it. Never render, report or say "done" on a run that is still `in_progress` or a command that hasn't returned: a render started that way has come out with the clips out of order.
4. **Evals after every stage, not only at the end.** A stage is not finished until its evals are back and read:
   - **images done → evals on every image** → fix → only then `run_node` on a clip;
   - **clips done → evals on every clip** → fix → only then the edit;
   - **static, carousel, resize, translation:** evals on the base image before anything is made from it, then on every finished image;
   - **final render → evals on it** → then `lyra-result-check` looks at the frames itself.
   **Each time, one line in the chat:** "Evals · keyframes: 5 of 5 checked, 1 warning (hand in scene 2), fixing". No such line = the stage was skipped, and the next `run_node` is not allowed. An image costs about 1 credit and a clip about 2; a bad clip costs hundreds. **Known failure:** all images, clips and the render were made for over 1 000 credits and nothing was checked until the user asked why.

## Always read (not optional)

The "Read when" table below is for everything else; these files are read every time, at the step named, whatever the task looks like. Skipping one is how the known defects happen (no character choice, a wrong hand on a phone, a silent end card). Open these files one at a time, not several in one call: reads sent together have come back empty. A file that comes back empty is read again at once. Never skip one to save time or context, and never replace one with a past workflow of the brand: a past workflow shows the layout, not the rules.

- Step 1: `references/context.md`, then `references/quiz.md`
- Steps 2, 3 and 6: `references/plan-and-approval.md`
- Any ad with a person, before the plan: `references/two-people.md`
- Step 4 before the build, and Step 7 before the report: `references/build-and-run.md`
- Before the first run: `references/prompt-rules-and-mistakes.md`

## The 8 steps, in order

1. **Context.** Read the Brand Kit, keep an app card, run the quiz in three rounds of cards (the idea, the script, production) and get a yes to the script; bring the logo, icon and files in yourself, find what the kit lacks on the store pages and the official site; see what this brand already has in Lyra (its workflows and uploads) before asking for anything or recommending an angle. `references/context.md`, `references/quiz.md`.
2. **Concept and plan.** Short concept (a concept card by `lyra-ad-standard`), explained in plain words, then the node table and the cost. `references/plan-and-approval.md`.
3. **Approval.** One message, one question: concept, plan, models and quality, open questions, the cost with the balance, a cheaper look first as an option when the plan has 1080p clips (the keyframes alone, or the clips in 720p, then 1080p after the look is approved), and one line **"Rules read:"** naming the "Always read" files of every skill in use read so far. A file that isn't read can't be listed: read it before sending the message. The yes also starts the run. Nothing is created in Lyra before it.
4. **Build.** Workflow, Brand Kit assigned, assets uploaded, every prompt written, every node, the whole graph connected, the canvas laid out by `lyra-workflow-layout`. A new version of an existing ad goes into a variation. Nothing runs yet. `references/build-and-run.md`.
5. **Pre-run check** right before every stage of runs: read the workflow back, restore what was lost by accident, keep the user's edits, inputs ready, canvas laid out.
6. **Credits and run.** Within ~15% of the approved estimate and within the balance → run everything, stage by stage, with no second question; the one planned stop is the character pick (A or B, shown in the chat). `references/plan-and-approval.md`.
7. **Run and report.** Stage by stage, status lines while waiting, picked results set by you, the final labelled "FINAL · …", the right links, the real spend; then `lyra-result-check` straight away. **Load the skills themselves, not from memory:** `lyra-video-editor` before building any edit, `lyra-result-check` after every final render and after every fix. A check made without loading `lyra-result-check` doesn't count. `references/build-and-run.md`.
8. **Verify** the final assets against the base skill's quality gates; fix only what fails, within the budget, with its credits.

## Gotchas

- **Never a separate question about money or about running:** the cost is in the one approval message, and its yes starts the run.
- **Never `run_node` on a running node:** that is a second paid run. Poll `get_run_results`.
- **Never trust a graph you built a few minutes ago:** the user edits the canvas, and an edit can drop connections. `get_workflow` before every stage of runs (one read covers the nodes started together); poll a running node with `get_run_results`, never with `get_workflow`, whose answer is long and eats the chat's context.
- **Count 2 is not a choice:** it returns the same face twice. Two different people are two nodes with two prompts (`references/two-people.md`).
- **A new version is a variation, not a new workflow.** Check the Video Editor right after `create_variation`: it can come out empty.
- **Ask the user to close an open canvas** before editing it through the tools: an open tab can write its old state over the edits.
- **A skill file that comes back empty:** read it again at once; still empty → say in the next message which file didn't load, never go on as if you had read it.
- **Set picked results yourself;** don't send the user to tick them in Lyra.
- **Every question is a card** (the client's question tool), the recommended option first: the quiz, the approval, the character pick, modes, fixes. Never a question in plain text when the tool exists.
- **Two characters, the user picks from the pictures:** A and B run first; the pick card comes only after both pictures are shown in that same reply (`show_run_results`, plus each one's `browser_url` as a link "Character A", "Character B"); never a pick from descriptions alone. The person's stages wait for the pick (`references/two-people.md`).
- **Show results in the chat:** `show_run_results` after every stage with images and after the final render.
- **Video quiz always asks the model and quality,** with prices, time and pros and cons.
- **Never describe or grade a result you haven't seen.** "I couldn't listen" is no reason to skip the sound: measure it (`lyra-result-check`).
- **Don't recommend an angle the brand already has:** read its workflows first; the recommended option is the strongest angle not made yet.
- **Look at the brand's uploads yourself** (open each file's `browser_url`) before asking the user to send screens or a logo.
- **Format skills:** a story of 30 s or longer (drama, cartoon, animated story, mini-series) → `lyra-short-drama`, then `lyra-short-drama-staging` for the build; UGC → `lyra-ugc-video`; hooks → `lyra-video-hooks`; a competitor's ad → `lyra-copy-competitor-ad`; fixing a finished ad → `lyra-fix`.
- **Only two kinds of link:** the workflow link and the file's `browser_url`; never signed file links.
- **Done means rendered and checked:** the final render (or the picked images) exists and `lyra-result-check` ran on it. A turn never ends on a half-built ad in silence: anything left (a render not run, a fix not made, a reply that broke off) is the first line of the next message, with the next step.
- **Back to main:** work in a new variation ends with `switch_variation` back to the original, and the report names both variations. The node tools only edit the main variation, so say which one is open while working.
- **The price is honest:** the plan gives the estimate and what a second try adds; every extra run is said with its credits before it runs; the report gives the real spend next to the estimate and lists the extras. Never raise resolution or count without asking.
- **Read skill files one at a time:** reads sent together have come back empty.
- **Iterate on the same node:** a retry, a tweak or a "warmer, please" is `update_node` and a rerun of that node, never a new node next to it. A new version (another look, a 2D vs 3D test, another price) goes into a variation. One concept per workflow; canvases that grew a node per try (200+ nodes, a third of them unconnected) became too scary to touch.
- **A build that stops leaves a STATUS note:** when a build halts before the final render (credits, a failure, the user stopping it, the chat running out), add a note on the canvas (`create_note_node`, title "STATUS") with what ran, what didn't, and the next step, and say the same in the chat.
- **Brand Kit images are looked at, not guessed from file names:** open each one's `browser_url` before the plan and say which files you will use where. If you can't see them, say so plainly and ask the user. Never analyse an image with a Text Generation node; the Creative Analysis node is only for references the user sends.

## Reference files

| File | Read when |
|---|---|
| `references/quiz.md` | Step 1: the three rounds of questions, the script's yes |
| `references/context.md` | Step 1: the Brand Kit, the app card, the quiz form, files and the logo in |
| `references/plan-and-approval.md` | Steps 2, 3, 6: the concept, explaining it in plain words, the plan table, approval, credits |
| `references/build-and-run.md` | Steps 4, 5, 7, 8: build, variations, the pre-run check, run, picking results, links, report, follow-ups, failures |
| `references/two-people.md` | any ad with a generated person: two different people A and B, connections and switching |
| `references/prompt-rules-and-mistakes.md` | writing any prompt; the common mistakes before a run |
