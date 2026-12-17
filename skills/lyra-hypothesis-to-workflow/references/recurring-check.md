# Recurring check (SKILL.md, Step 1.5)

Offer once per conversation, on every entry path, only if nothing already checks this account's backlog daily. Create it only on the user's agreement.

**Cadence: daily.** The backlog only refreshes once a day (`refreshed_at`, "the daily run"), so anything tighter finds nothing new.

**How to set it up is host-specific.** A scheduling skill or slash command, a Tasks/routines feature, or none at all — use whatever the current client exposes for recurring or scheduled work. If it's genuinely unclear whether one exists, ask once rather than silently skipping the offer or inventing a mechanism that isn't there.

**The schedule's recurring prompt — literal, not paraphrased:**

> Call `get_hypotheses_summary`, and if it names an account, follow `lyra-hypothesis-to-workflow` from Step 1 for that account.

That keeps a later, unattended fire from skipping brief approval or the Step 4 audit: the schedule re-enters this same skill, it never shortcuts it.
