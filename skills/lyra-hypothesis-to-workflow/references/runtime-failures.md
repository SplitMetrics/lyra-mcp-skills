# Runtime failures in a hypothesis-built workflow (SKILL.md, last section)

Base Reference G covers model errors in general. What's specific here is a run failing with a bare **"Internal error, something went wrong"** — no `validation_error`, on a node that was `is_valid: true`; seen on text-generation and voiceover nodes.

| # | Do | Why |
|---|---|---|
| 1 | `audio_voiceover_generation`? Check `voice` **first**; not set → Step 4's voice fix, rerun | three blank failures in a row across two models, fixed first try by the voice alone |
| 2 | Any node: `get_workflow`, read the actual prompt or content. Empty, or not this ad's? Fix and rerun | a node can be valid and still have nothing — or the wrong thing — to work from |
| 3 | Still failing → **one** retry with a different `model_name` from `list_node_configs` for that action; say which and its credits in the same message | observed once: a text node failed on one vendor's models and ran first time on another's — a fact about one deployment on one day, **not** a rule; re-test it, never hard-code "never use X" |
| 4 | **Two failed tries on the same node → stop.** One message: what was tried, what it has cost, and 2-3 ways on (another model, a simpler prompt, drop that element and rebuild the edit without it, leave it to the user) | `lyra-fix`'s stop rule — never loop through the model list unasked |

Every failed try spends credits; put the running spend in the same message (base Step 6).
