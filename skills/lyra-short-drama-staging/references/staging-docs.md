# The staging plan and the build sheet

## Who owns what

| | The staging skill | The user |
|---|---|---|
| Splitting into takes, their length, the take cards | decides | can overrule |
| Direction, framing, shot sizes, rooms and light from the action, the frame chain | decides | can overrule |
| New takes, hooks, details, a different approach, new lines | proposes with a recommendation, marked "proposal" | decides |
| The drop, the app's entry, the ending, approved lines, cast and references, claims, music | leaves as they are | decides any change |

Holes in the story go into **Decisions** with a recommendation, never patched in silence and never ignored: the hero not set up before the blow, a take whose hope score doesn't move, the app arriving before the drop, no threshold or deadline, an ending with no returning line, a timeline the brief forbids, a feature read off a screen. When the user chooses a story fix, make it in the beat sheet by `lyra-short-drama`, reread it, and rebuild the takes it touches. A line that sits the app beside a result someone might read as promised (health, money, appearance, how soon) is checked against the policy; with no policy available, mark it "not checked".

## The staging plan (for approval, in the team's language)

```
<Title> — staging plan v1
App <…> in <category> · for <platform> · vertical · runs <m:ss> · <N> takes · dated <…>
One-line story · where it stands: approved or still open · built from: story sheet vN, the author's script, or a synopsis

## Cast            | # | Person | Age | Role | What the role may not do | Fixed details | Takes |
                   Clothes by state: <person: before → after, shoes, by day>
## Places          | Code | INT/EXT | Place | Zones | Light and time | Takes |
## Props           | Code | Prop | What it means | Takes | How generation breaks it |
## Frame chain     | Take | Opening frame | Held frame | What carries the seam |
## Screen budget   | Take | Type | s | Why | Story day | Who | Words/s | Hope |
                   screen seconds · generated seconds · which takes are loaded and why
## Takes
T1 — <place, the part of it, time of day> — <title> — 20 s — story day 1 — <no words?> — from beats 1–2
<Opening frame, key visual facts in CAPS> · <the take card> · lines word for word, (live) or (V.O.), acting notes only · <held frame> · cast · props · sound · words/s · on-screen text for the editor · what it hands to the next take
T1→T2 seam line
## Decisions       Closed: question → decision; set-ups and payoffs · Open: question · options · recommendation · cost in seconds and generations (or "none open")
```

**Before sending the plan:** every take against the checklist and the audits (`frame-grammar.md`), the seams read on their own, line 9 of the story scorecard (can Lyra build it). Two neighbouring takes in one place that fit together under the limit → merge them or say why not. Fix things in the plan, not in the message. Send it with the runtime, the number of takes, the generated seconds, the credit estimate, the proposals and the open decisions.

**Storyboards** (only on request): first a shot list per take: a code like T3 shot 7, the shot size (wide, medium, two-shot, over-the-shoulder, close, extreme close, insert), the angle, lens move, one sentence of action, sound, seconds. The seconds add up; each carrying face has a close-up; no more than a third wide shots; any take over 5 s has at least one shot off eye level. A single image per take doesn't make a storyboard.

## The build sheet (after "ok", always in English)

Everything the prompt writer needs to get each take right on the first generation, and nothing about the drama behind it.

```
<Title> — build sheet v1
vertical · <m:ss> · <N> generations, one per take · model <…> with a <30 s> limit · world <country · era · setting>, avoid non-<market> markers · plan <approved <date> / not approved>
One row = one whole generation; split only at BREAK and only if the model can't hold the length. Lines word for word, nothing added.
## Cast   | # | Person | Age | Look and clothes by state | Fixed details | Takes |
## Takes  | Take | Time | Place · light | References | Staging | Lines |
## Seams  | From → To | out | in | carried by | reject if |
## Inserts (none unless a reason is written) · ## Open decisions
```

A take row's Staging cell, in this order: TYPE and seconds → OPEN (lens position, what's visible, side of movement) → numbered shots, each carrying face with its named close-up → OTHER (the other person's action; alone: COST) → HOLD (last action, stillness) → TELLS (two) → DON'TS (printed text, extra voices, repeated lines, looks into the lens) → BREAK (for takes at the limit). Speakers in caps. References listed for every take, even for someone who only lies on a sofa. Music cues and time cards get their own rows.

Check before sending: OPEN, HOLD and TELLS in every row; close-ups at least as many as carrying faces; OTHER is an action; seams = takes − 1; seconds match the plan; no take split for any reason but a new place or the limit. Tell the user how many generations there are, which are at the limit, and where they'd break.

The build sheet waits for "ok" on the plan. If the user asked for everything at once, do both and mark the sheet "plan not approved".
