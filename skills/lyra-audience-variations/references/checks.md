# Truth, naming, mistakes, checks

## Truth, casting and brand safety

- An AI person is a creative performance, never a real customer, user or reviewer (`lyra-ugc-video`, Truth and disclosure). Remind the user once to turn on the AI-generated label.
- **Claims stay identical across versions.** A new person, car or room never brings a new claim or result ("as a nurse I now run 5k every morning"); everything comes from the Brand Kit.
- No real people, creators, celebrities or lookalikes; no cloned voices.
- No stereotypes or caricatures of age, gender, ethnicity, body, religion or class; no accent or status as a joke; speaking persons are adults.
- No third-party brands: no logos on clothes, cars, laptops or mugs, no car badges or plates, no readable signs, no real employers on uniforms, no landmarks used as brands.
- No personal-attribute callouts to the viewer (Meta's personal attributes policy); the person speaks about their own life.
- Health, fitness and weight-loss apps: the person's body is never the result; no body before/after.
- **Brand safety** (Lyra's System Preamble, `../lyra-video-ad-generation/references/brief-and-script.md`): no profanity, no political statements, no unsubstantiated health claims, no competitor disparagement. The Brand Kit's **forbidden claims are enforced absolutely**, in every version's line, caption, visual and VO; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.

---

## Deliverable and naming

1. "Variation map" and "Variation sheet" text nodes.
2. One variation per version (named with its code, what changed, segment and language), with the changed images, clips and its own Video Editor; the original untouched as Main, the control.

Name every final by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`). The original keeps its name and counts as V1, the control. A version adds `V{n}{Layer}` after the format; in mode B the concept's segment part changes and a market version gets its own language code: `Stride_OfficeWorkersNeverStart_Storytime_UGC-V2Person_H3_9x16_EN_v1` (mode A, person) · `…_UGC-V3Setting_H3_9x16_EN_v1` · `Stride_NursesNeverStart_Storytime_UGC-V4Bundle_H3_9x16_EN_v1` (mode B, nurses) · `Stride_OfficeWorkersNeverStart_Storytime_UGC-V5Bundle-BR_H3_9x16_PT_v1` (Brazil). Node label: "Final: C1H3 · V4 nurses".

---

## Common mistakes (audience variations)

| Mistake | Prevention |
|---|---|
| Versions invented without reading the Brand Kit's audience | Variation map from the kit's segments; hypotheses to confirm when the kit has none |
| A version as a demographic label ("woman 35") | Start from the segment's life, derive every layer from it |
| Several layers changed in a "test" | Mode A: one layer; more is a mode B version, named as one |
| The message or angle changed "while we're at it" | Line audit; more than identity-bound words → the multiplier |
| The nurse still says "between lectures" | Line audit in mode B |
| A student in a premium car, a 55-year-old with a young voice | One-story test across all layers |
| A change too small to read (a shirt color) | The tested difference reads at thumbnail size in the first second |
| The original edited instead of a variation | Original untouched as Main, the control; `create_variation` per version |
| A variation copied from another version | Always copy from the original |
| Everything rerun, credits spent on unchanged nodes | Layer map: rerun only the nodes that carry the changed layer |
| One node left with the old person, outfit or room | `get_workflow` on the variation and search every prompt for the old value |
| Traces of the old face, room or car in a swapped frame | Portrait first; "change only…" at the start; bleed check |
| Portrait posed, glossy, looking away, or with text | Character Generation rules |
| Logos on the car, hoodie or laptop; readable signs | No third-party brands; generic objects, no text |
| The phone screen changed with the world | The screen is always the user's screenshot or screen recording, identical in every version (a market version: the localized app's) |
| A new version brings a new claim | Claims identical across versions, from the Brand Kit only |
| Stereotype, caricature, accent or status as a joke, a minor speaking | Casting and brand safety rules |
| "Are you over 40?" in the hook | First person about their own life; situation callouts only |
| A competitor's video used as the source | `lyra-copy-competitor-ad` |

## Quality gates (audience variations)

- **Stage 0 (variation map and sheet; Claude checks before sending):** every version tied to a segment from the Brand Kit (or a confirmed hypothesis) and a one-line hypothesis? Mode and layers named per version, one layer in mode A? World cards complete, voice anchors included? Lock list written? Line audit done for mode B and new languages, only identity-bound words changed, word counts within about ±10%, same claims? One-story test passed? No personal-attribute callouts, no brands, casting respectful?
- **Stage 1 (images):** the tested difference reads in one glance at thumbnail size? Everything else the same as the original (mode A)? The person and world read as the segment (mode B)? Portraits natural, imperfect, looking into the camera, no text? No bleed? Hands, phone and screen right (the screen identical to the screenshot)? No logos or readable text? Phone-real, not glossier than V1?
- **Stage 2 (clips):** voice fits the face, age and market? Lip-sync right, app name pronounced right? Beats and timing match the original (about ±0.5 s)? Same camera behaviour? Person and world stable through the cuts? If [Video1] was used: no trace of the old person or place?
- **Stage 3 (finals), side by side with the original:** only the intended differences visible? Captions match the new words? Same music, CTA and end card? 9:16, the original's resolution, planned length? Named with its V code? AI label reminder given?

## After the test

- Launch the control and the versions the same day, with the same setup and budget, so only the visible world differs.
- Read: hook rate first (the visible world decides the first second; above 30% good, below 20% weak, as in `lyra-video-hooks`), then hold rate, CTR, cost per trial and payers. Then the age, gender and country breakdowns in Ads Manager: did each version pull the segment it was made for? A version that wins its segment but loses overall is still a result: a segment ad.
- The learning is the layer: person, wardrobe, setting, prop, time, market or voice. The next round pushes the winning layer further, combines winning layers into one audience version, or keeps the winning world and tests new hooks (`lyra-video-hooks`) or new angles (`lyra-ad-concept-multiplier`) in it. A winning person can become the campaign's recurring face.
- Save to the project's creative repository: version, layers changed, segment, hypothesis, result.
