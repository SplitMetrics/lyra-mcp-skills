# The Brand Kit and the questions to the user

## Step 1b: the Brand Kit (always, in both modes)

Right after the teardown, before a single line is rewritten, Claude goes to the Brand Kit. This step is never skipped, in the remake as much as in the adaptation: the reference says **how** the ad works, the Brand Kit says **what** the new ad is about and **who** it talks to. Nothing is taken from the competitor's brand, and nothing is invented to fill a gap.

**Which Brand Kit** (`lyra-brand-kit`):
1. A Brand Kit given in the chat → use it.
2. Otherwise check what the workflow has: `get_workflow` (the kit assigned to the workflow) and `list_brand_kits` (the kits in the workspace).
3. **Exactly one** candidate → confirm in one line: "I'll make it for {kit name}, right?"
4. **More than one** (several kits on the workflow, or none assigned and several in the workspace) → ask which one, with their names. Never mix two kits in one ad. Two apps wanted → two separate builds, one kit each.
5. **None** → ask once: send it here, or should I check and connect one of the workspace's kits? Or type the essentials: app name, what it does, audience, pains, the feature to show, approved claims, offer, tone, logo and screenshots.
6. Once chosen, `assign_brand_kit` on the workflow if it isn't assigned yet.

**Read it fully and fill the Brand Kit sheet** (top of the "Transfer map" note), one line per field:
app name exactly as written, and how it's pronounced · what it does · audience and segments · pains in their words · desires · objections · features (mark the one that answers the reference's pain) · approved claims and proof · forbidden claims · offer and CTA · tone of voice · positioning (sets the polish level) · colors and fonts · assets (logo, icon, screenshots, end card, store badges) · markets and languages · must include / must exclude.

**Gaps.** A missing pain → 3 to 5 pain hypotheses in the audience's words, to confirm (as in `lyra-video-hooks` Step 1). Missing screenshots → look on the app's store pages and official site first, then ask for screenshots or a screen recording; nothing comes → the screen stays hidden. No approved claim → no claim. A gap is never filled from the competitor's ad.

**Conflicts.** The user's words in the chat win over the kit; name the conflict in one line. If the reference's mechanism clashes with the kit (a chaotic brainrot ad for a premium finance brand, a body before/after for a health app, a must exclude), say so and propose the adaptation that keeps the mechanism inside the brand's rules.

## Step 1c: ask the user, and offer variations

One message, after the teardown and the Brand Kit sheet, before any build. Every option in it is written with the Brand Kit's real name, audience, pain, feature and offer, so the user sees their own ad, not an abstract plan.

1. **The reference in 3 to 4 lines**, from both layers: the bet, the hook (`hook_type`, the hook line), the arc (`narrative_arc`), the format and look (`presenter_type`, `video_production`), why it works (`key_claims`).
2. **The mode question**, both options told in Brand Kit terms, with a recommendation:
   - **A. Close remake:** "the same ad beat for beat, but it's {app name}: {pain from the kit}, {feature}, {persona from the kit's audience}, {offer}, ending on {app ending}."
   - **B. Free adaptation:** "the same idea and hook, retold for {audience from the kit} in {tone from the kit}, with our own scenes and an ending with {app name}."
3. **2 to 3 variations of how to present the reference our way**, one line each, each built on the Brand Kit, one recommended. Ways to vary (pick what fits the reference and the kit):
   - another pain or segment from the kit (the same body for "students" and for "freelancers with uneven pay");
   - another persona or place (a different archetype from the audience, the pain moment in another spot);
   - problem first vs app first (the app named in the first 2 to 3 s);
   - another format for the same mechanism (UGC → UI motion, split screen, talking object);
   - another hook on the same body (`lyra-video-hooks`, mode A);
   - another medium: a static ad from the video's key moment, one concept tested across placements (built by `lyra-copy-competitor-static`);
   - another ending (see 4).
4. **The ending.** By default the standard end card (`lyra-ad-standard`: logo, line, Download, arrow, store badge, 1.5 to 3 s with sound to the last frame), built from the kit's official icon and logo. A native ending instead (a phone moment with a real screenshot or the user's screen recording, or the person with the result and the app name in the caption) only when the user picks it here. Whatever the ending, the **CTA is said or shown inside the video, before the end card**; "Download" on the end card is not the CTA. If the reference ends on their product in a way the user wants to keep, keep the moment and put our app in it.
5. **Only the questions still open**, in the same message: missing kit fields, screenshots or a screen recording, language, length.

Each variation the user picks becomes its own concept (`C1`, `C2`…) with its own transfer map, script and Video Editor; more takes of one variation are `count`, not new concepts (base rule).

**Example (short, fictional budgeting app Coinly).**
> Reference: 15 s UGC storytime, a tired confession on the sofa at the end of the month, three failed budgeting hacks, the app as the last try, a soft CTA. It works because the pain lands in 2 s in her own words.
> Brand Kit: Coinly, the only kit in this workspace. Make it for Coinly, right?
> A. Close remake: the same five beats and timing, but it's Coinly: Mia, 21, a student whose money is gone by the 20th, tries a coin jar, a spreadsheet, a no-spend week, then the 20-second daily check-in; ends on the Coinly end card "Know where it went · Download".
> B. Free adaptation: the same confession hook, retold as a walk and talk on payday, "I still have money left", ending on the phone with your real check-in screen.
> Variations: V1 the remake above (recommended: proven format, same audience) · V2 the same body for the kit's second segment, freelancers with uneven pay · V3 app first: she opens Coinly in the first 2 s, then the confession.
> Ending: the Coinly end card by default (CTA "try it this week" in her speech before it), or a native ending on the phone with your check-in screen? Send the check-in screenshot or a screen recording if the screen should be seen.
