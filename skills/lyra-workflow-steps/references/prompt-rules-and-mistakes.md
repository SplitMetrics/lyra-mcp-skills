# Prompt rules and common mistakes (every skill)

## Base prompt rules
You write every prompt, and each lives in its node's prompt field, where the user reads, edits and reruns it. Write for the model and for the person.
- Self-contained: no "same as above", no references to the chat.
- Concrete and renderable: things the model can show or say, not marketing concepts.
- The user's own words for the subject and anything they specified stay as given.
- Settings (ratio, duration, resolution, voice, audio) go in node settings, not in the prose.
- English, unless text must appear or be spoken in another language. Exact on-image or spoken text in quotes.
- No placeholders, alternatives or "if" branches in a final prompt.

## Common mistakes (every skill)
| Mistake | Prevention |
|---|---|
| Builds or runs before concept and plan are approved | Steps 1–3 first, always |
| Asks about the price or the run as a separate question | Cost goes into the one approval message; the yes starts the run (Steps 3, 6) |
| run_node on a running node | Poll get_run_results |
| Plan without a cost, or a run without reading the nodes' credits | The base skill's credit prices in the plan; node `credits` before the run |
| Runs with lost connections, or over the user's canvas edits | Step 5 pre-run check before every run |
| Runs before the canvas is laid out (nodes outside sections, no STEP notes) | Step 4 lays it out by `lyra-workflow-layout`; the Step 5 pre-run check blocks the first run until it is |
| Sends the user to tick a result in Lyra | Step 7: set the picked result yourself |
| A new workflow for a new version of the same ad | Create variation of the same workflow, delete what this version doesn't need (Variations) |
| Only file links, or no workflow link | Step 7 links |
| Invents app features, UI, numbers or reviews | Only the app card; without screenshots keep the screen out of view |
| Swaps the user's explicit choice for a default | Instruction order; mention the trade-off once |
| On-screen text or captions in video prompts | Text in the script, marked for post |
| Leaves connections for later, so "run all" breaks | Connect the full graph in Step 4 |
| Splits a short ad into many nodes | One clip or one image by default; split only for the base skill's reasons |
| Values the model doesn't list | Copy from list_node_configs |
| Nodes for takes of one idea, or count for different ideas | Ideas → nodes; takes → count |
| Prompts that point back to the chat | Self-contained prompts |
| Reruns an unchanged prompt as a fix | Change prompt or model; say what changed |
| Describes or grades results it can't see | Ask the user with the stage checklist |
| A forbidden claim from the Brand Kit, a political line or a dig at a competitor | Brand safety: forbidden claims enforced absolutely |
