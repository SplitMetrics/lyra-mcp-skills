# Common mistakes and quality gates

## Common mistakes

| Mistake | Prevention |
|---|---|
| A plausible number, rating or review written into the kit | Facts only, each with its source; "None approved" when nothing is |
| Hypotheses saved as facts | "(hypothesis)" until the user confirms; never in Proof, Forbidden Claims, Offer, Features |
| Forbidden Claims left out because nobody mentioned them | Always ask; "None stated" written explicitly; category rules added |
| Generic pains ("stress", "no time") | Concrete moments in the audience's words; review research |
| Feature names paraphrased | Exact names from the app's screens or store page |
| Colors guessed | Hex from the brand book or measured from the logo and screenshots, with roles |
| Two empty kits from two clicks on Create brand kit | Click once; rename first; check `list_brand_kits` |
| A new kit made while one already exists | Search by name first; update instead |
| Long description cut on paste, nobody noticed | Read it back; compare start and end |
| Description pasted with literal asterisks | Set it through the editor's Markdown command, never typed character by character |
| Starter workflow without the kit assigned | `assign_brand_kit`, then `get_workflow` to check |
| A skill wrote ads from the first lines of the kit | Read it fully every time; Forbidden Claims and Must Exclude are at the end |
| Two kits mixed in one ad | One kit per ad; ask which |
| A kit changed or a forbidden claim removed without asking | Diff and the user's yes, always |

## Quality gates

- **Stage 0 (before showing the kit):** every source read? Every fact with a source? Every heading of the standard present (gaps written as such)? Pains concrete, in the audience's words? Feature names exact? Proof, Forbidden Claims, Offer free of hypotheses? Colors with hex and roles? Real or demo stated?
- **Stage 1 (after filling):** `list_brand_kits` shows the exact name, the full description, every color with its label, the logo? No duplicate kit?
- **Stage 2 (starter workflow):** the kit assigned? Logo, icon, screenshots on the canvas and labelled? App card, Pain map, Open questions notes in place? Frames? First ad ideas offered, each tied to a pain and a skill?
