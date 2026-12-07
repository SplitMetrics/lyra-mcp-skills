# Step 3: the Brand Kit standard

## Step 3. The Brand Kit standard

Lyra's Brand Kit has these fields: **Brand Name**, **Website**, **Brand Description** (one free text field, Markdown works, "write as much as you can"), **Color Palette** (hex + label per color), **Main logo**, **Logo variations** (light, dark, white, black, custom), **Brand Assets** (reference files for the team and the generators).

Almost everything the skills need goes into **Brand Description**, written in this order with these exact headings (the team's existing kits use them, and every skill looks for them). Bold headings, short paragraphs, one fact per line; no fluff.

```
Category: {store category}
Demo brand: fictional, all details invented   ← only for demo brands

**Slogan**
*{one line}*

**One-liner**
{App} helps {who} {do what / get what} by {how}.

**Marketing Description / Positioning**
What the app is and what it is not (vs the category). The core belief. The level: mass, premium, wellness, playful, expert. 4 to 6 sentences.

**Target Audience & Pain Points**
**{Segment 1 name}**
Who: age range, situation, daily life, where and when the problem shows up.
Main pain point: in their words; what they already tried and why it failed.
What they actually want: the outcome and the identity ("someone who…").
Objections: why they hesitate to install or pay.
Customer words: 2 to 4 short real phrases from reviews (only real ones).
(repeat for 2 to 4 segments)

**Psychological Triggers**
**{Trigger name}**
What it is and how an ad uses it, in 1 to 2 lines. (3 to 5 triggers)

**USP Options**
Option 1: … Option 2: … Option 3: …

**Key Features / Value Proposition**
**{Feature name exactly as in the app}**
What it does for the user, in one line. (4 to 6 features; mark the hero feature)

**Proof & Approved Claims**
Real ratings, number of ratings, downloads, users, awards, press, partners, studies, with the source. "None approved" if none.

**Forbidden Claims**
What ads must never say or show. Category rules (health: no diagnosis, no cure, no body before/after; finance: no guaranteed returns; kids: no child in distress). "None stated" if none, never left out.

**Offer & CTA**
Trial, price, discount per market; the CTA lines the brand uses.

**End card / packshot**
The client's own end card or packshot, if there is one: which file (in Brand Assets), its length, what it shows. Otherwise what goes on ours (`lyra-ad-standard` template): the logo or icon version for dark and light backgrounds, the end card line (the offer or USP), the stores and the badge language. "None supplied" if none.

**Tone of Voice**
3 to 5 adjectives; we are / we are not; 2 rewrites: off brand "…" → on brand "…".

**Visual Identity**
Colors with roles and hex; the usage ratio if known. Fonts (names only from the brand). Photo or illustration style, the look of the people, the polish level (raw UGC, elevated, stylized). Logo rules. Mascot, if the brand has one (never invent one).

**Markets & Languages**
Countries, store languages, ad languages; market-specific names or offers.

**Must Include / Must Exclude**
Disclaimers, mandatory phrases, words the brand never uses, topics to avoid, AI disclosure rule.

**Template Hooks**   ← only when the brand gives its own hooks or proven ones exist
The brand's lines word for word; proven winners marked.

**Core Product Narrative**
How every ad tells the brand: the familiar moment → the turn → the after-state; the tone; what the proof is and what the point is. 4 to 6 sentences.

**Links**
Store links, website, socials.
```

**Writing rules:**
- **Facts only.** Every claim, number, rating, price, review line and award comes from a source or the user. A gap stays a gap ("None approved", "None stated") rather than a plausible guess.
- **Hypotheses** may sit in Target Audience, Psychological Triggers and USP Options, marked "(hypothesis)", until the user confirms them; confirmed → the mark is removed. Never in Proof, Forbidden Claims, Offer or Features.
- **Pains in the audience's words**, concrete moments, not categories ("snaps at her partner over nothing", not "stress").
- **Feature names exactly as in the app** (from the screenshots or store page): the skills put them on screen and in VO.
- **Length:** as much as is true. The existing team kits run about 5,000 to 9,000 characters. If the field rejects a long paste, shorten Customer words and Psychological Triggers first, never Forbidden Claims.
- The **Color Palette** field gets every brand color with a label (Primary, Accent / CTA, Background, Text, Secondary); the same hex codes and roles are repeated in Visual Identity, because skills read the text.
- **Logo and assets:** the main logo in Main logo; light / dark / white / black versions in Logo variations; the app icon, key screenshots, screen recordings, the end card or packshot, product photos, mascot sheets, the brand book PDF in Brand Assets.
