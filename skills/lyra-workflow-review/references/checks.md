# Common mistakes and quality gates

## Common mistakes (review)

| Mistake | Prevention |
|---|---|
| Deletes an "empty" node in someone's workflow without asking | Hands-off rule: list it, fix only on a yes |
| Tidies the canvas because it looked messy | The tidy-up is an offer; in a variation by default |
| Explains in node order | Run order from the edges |
| Reports every clip of a copied edit as a broken link | One line: the edit came with the template |
| Offers to delete an empty upload that is an optional slot | Offer to fill it or leave it |
| Trusts `is_valid: true` | Check uploads (`files`), prompts and every setting against `list_node_configs` |
| Reviews ten creatives in one wall of text | A short list first, then full reviews of the picked ones |
| Reviews half of a big canvas | Read the whole saved output |
| "Rerun everything" rewrites the scripts unasked | Price it with the texts kept and with new texts |
| Switches a variation without saying it renames the workflow | Say it first; offer to switch back |
| Pastes long prompts into the explanation | A few words per step |
| "No result" on a node Claude never saw | "Not checked"; look in the browser or ask |
| Runs a node to see if it works | Never run during a review |
| Counts a Section and its nodes, doubling the total | Skip frames in the sum |
| Prices a rerun from memory or an old table | `credits` on the nodes now |
| A problem without a fix | Every problem: where, what, why, fix |
| A list of 20 small things | Group the same kind into one line; heaviest first |
| Judges the idea or the pictures unasked | Only on request, separately |
| Changes more than the yes covered | Each change named before it's made; check with `get_workflow` after |
| Edits while the workflow page is open | Tab off the workflow first |

---

## Quality gates (review)

- **Before sending the review:** read with `get_workflow` now? The final output named? Steps in run order, in plain words? Every check in Step 3 done, "not checked" where Claude couldn't see? Each problem has where, what, why, fix and weight? The costs from `credits`, sections not double counted, the balance next to them? One question, no change made? A canvas with several creatives: the short list first?
- **After fixes:** only the agreed changes made · everything else the same (prompts, settings, connections, picked results, positions unless a tidy-up was agreed) · every fixed node valid · the old version kept where it was a variation · the workflow opened again for the user.
