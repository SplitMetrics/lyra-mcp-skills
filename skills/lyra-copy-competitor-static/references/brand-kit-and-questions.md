# The Brand Kit and the questions to the user

**Brand Kit at every step.** The kit is not one step at the start; it is checked at every step:

| Step | What the Brand Kit decides |
|---|---|
| 1. Context | which kit (chat → the workflow's kit → the workspace's kits → ask); `assign_brand_kit` on the workflow so every Lyra node works with it |
| 1a. Analysis | nothing yet: the teardown describes only the reference, so their facts never mix with ours; the kit comes right after |
| 1b. Brand Kit sheet | every field read and written down; gaps marked as hypotheses to confirm |
| 1c. Questions | every mode and variation told with the kit's name, audience, pain, feature and offer |
| 2. Transfer map | every cell in the "Ours" column has its **kit source** (the field, or "user, in chat"); no source → it doesn't go into the ad |
| 2. New texts | tone of voice, customer words, approved claims; forbidden claims and must exclude checked line by line |
| 2. Prompt | palette (kit hex), type style (kit fonts), logo, icon and screenshots from the kit's assets, positioning → polish level, must include |
| 4. Build | the kit assigned to the workflow (and to every Lyra variation made for a variant) |
| 8. Quality | trace check: every word, number, color, claim and asset on the static traced to the kit or the user |
| Variants | other segments, markets and languages come from the kit |

## Step 1b: the Brand Kit (always, in both modes)

Right after the teardown, before a single line is rewritten. The reference says **how** the static works, the Brand Kit says **what** the new static is about and **who** it talks to. Nothing is taken from the competitor's brand, and nothing is invented to fill a gap.

**Which Brand Kit** (`lyra-brand-kit`):
1. A Brand Kit given in the chat → use it.
2. Otherwise `get_workflow` (the kit assigned to the workflow) and `list_brand_kits` (the kits in the workspace).
3. **Exactly one** candidate → confirm in one line: "I'll make it for {kit name}, right?"
4. **More than one** → ask which, with their names. Never mix two kits in one ad.
5. **None** → ask once: send it here, or should I check and connect one of the workspace's kits? Or type the essentials: app name, what it does, audience, pains, the feature to show, approved claims, forbidden claims, offer, tone, colors (hex), logo, icon and screenshots.
6. Once chosen, `assign_brand_kit` on the workflow if it isn't assigned yet.

**Brand Kit sheet** (top of the "Transfer map" note), one line per field: app name exactly as written · what it does · audience and segments · pains in their words · desires · objections · features (mark the one that answers the reference's pain) · approved claims and proof (real reviews, real ratings, real numbers) · forbidden claims · offer and CTA · tone of voice · positioning (sets the polish level) · colors (hex) and fonts · mascot, if the brand has one · assets (logo, icon, screenshots, product photos, store badges) · markets and languages · must include / must exclude.

**Gaps.** A missing pain → 3 to 5 pain hypotheses in the audience's words, to confirm. Missing screenshots → look on the app's store pages and official site first, then ask for screenshots (a frame from the user's screen recording works too); nothing comes → no screen in the static. No approved claim → no claim. No real review → no review card. No mascot → a persona, an object or an original spot illustration, never a mascot invented to look like theirs. A gap is never filled from the competitor's ad.

**Conflicts.** The user's words win over the kit; name the conflict in one line. If the reference's mechanism clashes with the kit (a meme template for a premium finance brand, a body before/after for a health app, a must exclude), say so and propose the version that keeps the mechanism inside the brand's rules.

## Step 1c: ask the user, and offer variations

One message, after the teardown and the Brand Kit sheet, before any build. Every option is written with the Brand Kit's real name, audience, pain, feature and offer, so the user sees their own static.

1. **The reference in 3 to 4 lines:** the bet, the hook (`hook_type`, the hook text), the layout and look (`composition`, `visual_subject`, `visual_production`), why it works (`key_claims`). Several references: the shared pattern.
2. **The two modes**, told in Brand Kit terms, one recommended:
   - **A. Close remake:** "the same layout zone by zone, but it's {app name}: {pain from the kit}, {feature}, {subject}, {CTA}, in your colors."
   - **B. Free adaptation:** "the same idea and hook, retold for {audience} in {tone}, as {another subject or production style}, ending on {CTA}."
   - **Both as an A/B** (one remake + one adaptation from the same teardown).
3. **2 to 3 variations**, one line each, each built on the Brand Kit, one recommended. Ways to vary (pick what fits):
   - another pain or segment from the kit (the same layout for "students" and for "people who just moved abroad");
   - another subject (a person in the pain moment instead of a mascot, the real app screen instead of a chat, a result card);
   - another production level (vector → phone-real photo for cold traffic, raw → elevated for premium);
   - another headline on the same pain and layout (question → statement → stat from the kit);
   - another layout from the base layout library with the same bet;
   - another medium: the static as a short animated version (first frame of a video), or a carousel of the same concept.
4. **The CTA and the app** (`lyra-ad-standard`: in a single static, hook, product and CTA sit in one frame). The CTA is a short line with the kit's offer in the reference's CTA zone. **For the Meta feed no button is drawn** (Meta shows its own button): a small official logo or icon instead, never generated. A drawn button only for a placement without a platform button (a web banner) or when the user asks. A carousel's last card is the end card by the standard's template. Ask only whether the real app screen goes in (from a screenshot).
5. **Only the questions still open**, in the same message: missing kit fields, screenshots, language, ratio, number of cards.

Each variation the user picks becomes its own concept (`C1`, `C2`…) with its own transfer map and node; more takes of one concept are `count`, not new nodes (base rule).

**Example (short, fictional language app Parla, reference R1 = the fasting chat static in Reference L).**
> Reference: a pink vector static, a chat where the user asks "Why does nothing work for me?" and the app answers warmly, then a plan headline, a personal stats row and a green plan button. It works because the self-blame question is the viewer's own thought, and the answer removes the blame.
> Brand Kit: Parla, the only kit in this workspace. Make it for Parla, right?
> A. Close remake: the same chat layout, but it's Parla: "Why can't I just speak already?" answered by "Because you never practise out loud.", then "here's your 5-MINUTE SPEAKING DRILL", a row with the real texts of your drill screen, the CTA line "Start today →" in coral and your small icon in the corner (no drawn button: Meta adds its own). Teal, coral and cream, our own small paper-plane illustration instead of their raccoon.
> B. Free adaptation: the same question and warm answer as two stylised bubbles over a phone-real photo of Leo, 24, on a crowded morning train; CTA "Try it today".
> Variations: V1 both as an A/B (recommended: proven layout plus a native photo version) · V2 the remake for the kit's second segment, people who just moved abroad ("Why can't I talk to my new colleagues?") · V3 the adaptation as a 3-card carousel (question → the drill screen → end card).
> Open: the drill screenshot (for the row and V3), and 4:5 Feed or 9:16 Stories?
