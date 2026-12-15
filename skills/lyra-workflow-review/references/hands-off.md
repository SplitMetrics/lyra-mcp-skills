# The hands-off rule

## The hands-off rule

A review **reads**. It does not change the workflow.

- **A workflow Claude did not build in this chat** (the user's own, a teammate's, a template copy, an older one): nothing is deleted, moved, renamed, reconnected, rerun or tidied without the user's yes to that exact change. Not even an empty upload node, not even a typo in a note.
- **A workflow Claude built in this chat:** Claude may fix its own leftovers (an empty node, a lost connection) and say so in one line; anything the user touched stays as they left it.
- **A yes covers what was listed,** nothing more. "Fix the connections" is not a yes to tidy the layout.
- **Big changes go into a variation** (`create_variation` "{name} · review fixes", `switch_variation`) so the original stays as it was: a tidy-up of the whole canvas, deleting nodes, changing many prompts. Offer it in the same message; small fixes (one setting, one connection) can go in place.
- **What the tools do behind the scenes** (say it before the yes, not after):
  - `switch_variation` makes that variation the one Lyra shows and runs **and renames the whole workflow after it**. After the work, say which variation is now main and offer to switch back.
  - `delete_node` **cannot be undone** and also clears every frame or reference setting that used the node. Content is never deleted without a yes naming the node; when in doubt, disconnect instead of deleting.
  - `disconnect_nodes` clears the target's frame or reference settings that used the source: name them in the plan.
  - `update_node` keeps old results; nothing is lost by changing a setting, but the old prompt is overwritten: quote old → new in the report.
- **Never run nodes to check them.** A run costs credits; a review costs nothing.
