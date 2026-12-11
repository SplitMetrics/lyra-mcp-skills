# Mode B: new reasons


### Concept DNA: the mechanism, not the content

Every element of the original ad is either **mechanism** (why it works; reusable with any pain) or **content** (what it happens to be about this time). The test for each element: **would it still work if the pain were different?** Yes → mechanism, locked. No → content, it changes with the reason.

Example: the "Mealwise" concept C1, a 15 s UGC storytime for a meal-planning app (fictional): tired people who order takeout every night because cooking feels like one more job.

| Element | Mechanism (locked) | Content (changes with the reason) |
|---|---|---|
| Format | storytime confession, selfie at arm's length, quiet honest voice | where she is and why |
| Hook | combined: a physical drop at frame 0 + a confession line in the shape "I tried every…" | what she drops onto, the words |
| Structure | hook → old way (three failed tries in fast cuts, closer each time) → the app as the last try → result on the person → soft spoken CTA | the three tries, the feature, the result |
| Timing and pacing | beats 0 to 2.5 / 2.5 to 6 / 6 to 10 / 10 to 13 / 13 to 15 s; a cut about every 2.5 s | none |
| Camera | handheld front camera at arm's length; one B-roll shot for the result | the place it's filmed in |
| Person | Nina, 28 (the same face in every new ad) | her outfit and state follow the situation |
| Look | raw UGC, motivated practical light, brand palette | the light source of the new place |
| Audio role | native speech, no music, room tone | the room tone of the new place |
| App moment | screen turned toward her, then the result shown on the person | which feature, which screen |
| CTA and end card | soft spoken tip + the standard end card | none |
| Emotional tone | tired, honest, a bit ironic | none |

Write the DNA from the original's own evidence (the workflow's prompts and Video Editor timings, the video's frames and transcript), never from a memory of what the ad was "about". If `lyra-copy-competitor-ad` Reference K is filled for the original, its `hook_type` and `narrative_arc` usually name the angle's mechanism (Authority figure, POV, Before/After).

**From Lyra's Creative Analysis (Pattern Import) output.** When the original was run through the node, its Creative Anatomy fills most of the DNA; sort its fields like this:

| Creative Anatomy field | In the DNA |
|---|---|
| Format · Layout · Text placement · Narrative structure · Hook mechanism · Motion · Pacing · Image style · Emotional register · Typography | mechanism (locked) |
| Key elements · Hook text · Objection handling | content (changes with the reason); the person in Key elements stays in mode B |
| Value proposition · Offer · CTA | the Pocket (stays), unless the reason is another feature |
| Dominant colors | the look (stays) |
| Concept summary | the original's one-line idea: rewrite it per reason for its brief |
| Notable techniques | the first candidates for "why it works" |
| Additional observations | flags for review (compliance, claims) |

The node works from frames about every second plus the transcript; anything it didn't see is a gap to fill from the workflow's prompts or to ask about, never to guess.

**Why it works** in 2 to 3 lines: what every new reason must keep alive ("the pain lands in 2 s in her own words; the three failed tries are the viewer's own history; the result is shown on the person, no screen needed"). If nobody can say why it works, ask the user for the numbers and what they think won.

### The reason: a new reason to care

A reason is why this viewer should care now. One reason per ad. Every reason comes from the Brand Kit (the pain map, `lyra-brand-kit`), best organised per segment as **motivation layers**: what they fear, what frustrates them, what they want. A real feature answers it.

| Reason type | What it answers | Example (Mealwise, tired office workers) | Watch out |
|---|---|---|---|
| **Another pain** | another problem the app solves | takeout eats half the pay | one pain per ad |
| **Another moment** | the same need at a new trigger moment that makes a new story | Sunday evening, an empty fridge and a full week ahead | a new story, not the old one re-dressed (that is audience variations) |
| **Outcome / desire** | the result they want | a real dinner at the table on a Wednesday | the result shown on the person; no invented numbers |
| **Identity / future self** | who they want to be | "the friend who brings food to the party, not chips" | aspiration, never shame |
| **Through other people** | a partner, roommate, kids or boss notice | the roommate: "you cooked? on a Tuesday?" | others never mock |
| **Objection** | why they hesitate | "I thought meal apps were recipes for people who already cook" | the body answers the doubt with the real feature |
| **Old way / alternative** | what they do now and why it fails | a Sunday prep that rots by Thursday, a cookbook, frozen veg nobody opens | generic objects only; never a competitor or a brand |
| **Another feature** | a second real feature and the pain it answers | the shopping list it builds from the week's plan | a new screenshot; one feature per ad |
| **Cost of the problem** | what it costs to keep the pain | "fourth delivery this week and still hungry at 10 pm" | real stakes, no fear-mongering |
| **Occasion / season** | a calendar moment that sharpens the pain | the first week back after holidays, a new job, the New Year reset | fits the launch window; dated reasons expire |
| **A belief to break** | a belief that keeps them stuck | "cooking every night takes an hour" | true, no pseudo-science (close to the Myth-busting angle, but in mode B it only changes the reason, not the wrapper) |
| **Awareness shift** | the same wrapper for another awareness level | unaware: a relatable 9 pm fridge stare with no pitch; product aware: objection first | the awareness table in `lyra-video-hooks` |

### The situation: where the new reason happens

A new reason usually needs a new situation: the place and moment where **that** pain happens (`lyra-ugc-video`, Place). Derive it from the reason, never pick a place because it looks good. The situation fills the concept's slots: the hook's physical beat happens in the new place (she drops onto the sofa next to a delivery bag → she drops her head onto the office kitchen table next to a sad sandwich), the old-way beat gets the new reason's own tries (prep boxes, a cookbook, frozen veg → a banking app at 50% spent, a coupon, a cheaper delivery app), the result happens in the new place.

| Distance | What changes | What reruns | Use when |
|---|---|---|---|
| **1. Re-word** | the words and the app moment; the same place and person | clip(s) + VO; usually no new images | the cheapest test; the original place also fits the new reason |
| **2. Re-situate** (default) | the reason + its situation: new place, moment, props, light; the same person | scene image(s) + clip(s) + VO | the new pain lives somewhere else |
| **3. Re-story** | the reason + a new plot inside the same structure (another cause, another turning point, a second person in a skit) | as 2, plus a second character if needed | story formats: skit, micro-drama, interview, talking object series |

**Distance 1 is the riskiest for delivery.** The same person, place, shots and rhythm with new words can read to the platform as the same ad (Meta groups near-identical creatives), and Lyra's own rule for new videos is that "a talking head about fees after five talking heads about fees is not new". Use distance 1 to test the message itself; for a round that must also refresh delivery, prefer distance 2 or 3, so the first frames look different.

### The same person, by default

In mode B the person stays: the face is part of the proven wrapper, and changing it too would mix two tests (reason and person). Their outfit, state and props follow the new situation (the one-story test). Change the person only when the new reason really belongs to another segment's life; then name it a reason + audience version, or run the reason with the same person first and the person later with `lyra-audience-variations`. A recurring face across reasons also turns the concept into a series the audience recognises. (When the new person *is* the point, that is mode A.)

**The sibling test (mode B):** muted, with the faces blurred, is it obviously the same concept as the original (same rhythm, same shot types, same format)? Read as transcripts, are they obviously two different ads? Is every word true for the app?
