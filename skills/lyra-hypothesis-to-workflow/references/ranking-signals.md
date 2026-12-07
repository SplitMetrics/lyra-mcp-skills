# Ranking signals (SKILL.md, Step 1.4)

Call `get_creative_metrics` first, for every hypothesis with evidence worth comparing — pass each one's evidence `ad_asset_id`s and its own `ad_account_id`; an id the lake has no data for is absent from the result, not zero. Then read these signals, in no fixed priority order, and say which you weighed:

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
