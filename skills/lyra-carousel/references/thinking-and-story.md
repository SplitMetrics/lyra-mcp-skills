# How to think about a carousel, the Story Bible, story arcs

## How to think about a carousel

**What it is.** A swipeable set of 2 to 10 cards (Meta), up to 35 slides (TikTok photo mode), all in one ratio. The feed shows card 1 and a glimpse of card 2; everything else is earned by swipes. So a carousel is a **sequence of promises**: each card pays off the last one and gives a reason to see the next.

**Three jobs, in order.**
1. **Card 1 stops the scroll and opens a loop.** It must work alone (many people see only card 1), and it **teases, not completes**: a question, a number of steps, a "before", a pain moment, an unfinished story. A card 1 that tells the whole message gives no reason to swipe.
2. **Middle cards carry one idea each**: proof, mechanism, one step, one feature, one reason. Two ideas on one card lower the swipe rate.
3. **The last card closes.** It resolves the loop and asks for one action. No new information: it sees only a fraction of the people who saw card 1.

**How many cards.** Default **5** for a story (hook, pain or proof, mechanism, payoff, CTA). **3** when the idea is simple (hook, value, CTA: the "sweet spot" for installs). 6 to 7 for step by step or listicles that need it; past 8, drop off is steep. More cards are never a goal; every card must earn the next swipe.

**Story or showcase.** Decide this first, because it changes the build and the Meta setup:

| | **Story carousel** (default for this skill) | **Showcase carousel** |
|---|---|---|
| What it is | one arc, card order matters (hook → … → CTA) | independent cards, each a complete mini ad (a feature, a persona, a use case) |
| Card 1 | an open loop | the strongest single card |
| Consistency | one person, one world, one voice across cards | one visual system (palette, type, grid); people and scenes may differ |
| Meta setting | **"show best performing cards first" off**, order locked | the auto-ordering may stay on |
| Split | the script is the story | the script is a list of cards |

**Final test for every carousel:** would the right person stop at card 1, feel a reason to swipe, understand one idea per card, and reach the last card knowing what the app does for them and what to do next? And does the whole set look like one carousel at thumbnail size, not five different ads?

---

## Consistent storytelling: the Story Bible

Consistency in a carousel has two layers: **what the viewer sees** and **what the viewer reads**. Both are fixed once, in a Story Bible, before any card is written. The Story Bible lives in a user text node "Story Bible" (a note for the user, connected to nothing) and its anchors are **copied word for word into every card** of the script.

| Anchor | What is fixed | Example (fictional pet care app Pawly) |
|---|---|---|
| **Narrator and voice** | who speaks (I / you / the app / a friend), tense, tone, word budget per card | first person, Mia speaking, present tense, short and honest, ≤ 12 words per card |
| **Character** | the character card (`../lyra-static-image-generation/references/persona.md`): age, face, hair, skin, outfit, accessories | "Mia · 21 · student · light brown skin, freckles, dark curly hair in a loose bun · no makeup, slight dark circles · oversized grey hoodie, thin silver hoops" |
| **World** | the place, its 2 to 3 lived-in details, the time of day and its progression | her small flat: wooden kitchen floor, a steel water bowl, a green leash on a hook; Biscuit, a tan mixed-breed dog with one floppy ear and a red collar; morning at card 1, evening at card 5 |
| **Camera and light** | phone-real or camera-real, lens feel, the main light source and how it changes with time | phone-real, 24mm, deep focus; soft window daylight in the morning, a warm lamp in the evening |
| **Palette** | hex codes from the design sources (the client's images and screenshots → Brand Kit → the option the client picked), each with its role and source | forest green #1F4D3A backgrounds and text bands, orange #F28C28 accents and CTA, cream #FFF8EE type |
| **Type system** | headline style, body style, size feel, case, color, position; from the client's references, screenshots or the kit's fonts | headline: heavy rounded sans, cream, very large, left-aligned in the top band; body: regular rounded sans, small |
| **Layout grid** | the same zones on every card, at the same shares of the frame | top 22% text band · middle 63% scene · bottom 15% footer with a small arrow (no counter: Instagram and TikTok show their own dots); the last card is the end card |
| **Continuity devices** | what tells the eye "this goes on" | a small arrow "→" bottom-right on cards 1 to 4 (no "1/5" counter: the platform shows dots), the green leash on its hook in every card |
| **Device** | the phone and how the screen appears | a generic modern phone in an orange case, screen front-facing, the user's screenshots exactly as supplied |

**Rules for the anchors.**
- **Images over words.** The character comes from a persona image connected as a reference to every card with the person; the look of the set can come from the approved card 1, connected to cards 2 to N as a style reference with its job stated ("[Image2] is a style reference only: copy its palette, type style, light, grain and frame; not its text, not its pose"). Words alone never guarantee the same face.
- **Word for word.** The anchor lines are pasted identically into every card of the script, never paraphrased. Claude checks this with a diff before building.
- **What may change, card to card, is planned.** Time of day, the expression, the action, the camera distance, the screen shown: write it in the card ("allowed to change") so the change reads as story, not as drift.
- **One voice.** The narrator and the tense stay the same; a carousel that starts with "I" and ends with "Your…" breaks the story unless the switch is the payoff.

**Story devices that make people swipe:**
- **Open loop:** card 1 asks or shows something unfinished; the answer arrives later (never left open).
- **Numbered promise:** "3 things…", "5 steps…" with the step number in the headline; people swipe to finish the list.
- **Time arc:** 2 am → 7 am, day 1 → day 7, before → after, the change visible on the same person in the same place.
- **Cliffhanger per card:** each card ends on a small question the next one answers ("So I tried one thing." → next card).
- **Continuity across the edge:** a shape, a line or an object that runs off the right edge of a card and continues on the next (a string of lights, a desk, a road). It invites the swipe; build it with the panorama option (Best way to build it) or keep it to a simple band that repeats.
- **Payoff:** the last card closes the loop with the app as the reason. It is the end card by the template in `lyra-ad-standard`: the official logo or app icon, a line that closes the hook's pain, "Download" on its own line, an arrow down to the platform's button, the store badge. No drawn button (Meta shows its own).

---

## Story arcs for app carousels

A reference, not a menu. Each arc with its card roles (5 cards unless stated) and when it fits. The concept picks one and adapts it.

| Arc | Cards | Works for | Notes |
|---|---|---|---|
| **Hook → proof → mechanism → stack → CTA** (default) | 1 hook (claim or outcome, ≤ 8 words) · 2 proof (a real screen, a result) · 3 how it works (the feature) · 4 a second proof or three variants to pick from · 5 CTA with a fallback line (offer from the kit) | most apps, cold traffic | the proof is a real screen or a real number from the kit, never a fake review |
| **Problem → agitate → solution → result → CTA** | 1 the pain moment on the person · 2 why it keeps happening · 3 the app as the fix (real screen) · 4 the change, same person, same place · 5 CTA | problem aware audiences | the agitate card never shames the viewer |
| **POV story / time arc** | 1 "7:40. He's scratching again." · 2 what she tried · 3 she opens the app (real screen) · 4 that evening · 5 end card | sleep, habits, wellbeing, learning | one person, one place, time moves; strongest consistency test |
| **Step by step** (Nubank pattern) | 1 "Your card in 5 steps" · 2 to 5 one step each on a real screen, numbered · last CTA | fintech, onboarding-heavy apps, anything that feels hard to start | shows the process before the click; lowers the trust barrier |
| **Feature walkthrough / use cases** (Notion pattern) | 1 a pain or outcome hook (not a logo header) · 2 to 4 one use case each on a real screen · 5 "Start free" | multi-feature apps | every middle card can stand alone; replace a branded header card 1 with a real hook |
| **Problem / solution stack** (Linear pattern) | 1 headline · 2 to 3 pain vs fix side by side, same frame · 4 offer | apps replacing a habit or an old tool | never name or mock a competitor (brand safety) |
| **Before / after** | 1 before (the situation, not a body) · 2 to 3 the change · 4 after · 5 CTA | organising, finance, learning, home, productivity | no body before/after for health or weight-loss apps |
| **Listicle / reasons why** | 1 "3 reasons nurses switched…" · 2 to 4 one reason each · 5 CTA | feature-rich apps, considered decisions | reasons from the kit's features and approved claims only |
| **Myth vs fact** | 1 the myth · 2 why people believe it · 3 the fact (from the kit) · 4 what the app does about it · 5 CTA | education, health habits, finance | the fact is a real, approved claim, or a common-sense one |
| **Persona gallery** (showcase) | 1 "Who it's for" · 2 to 4 one segment each with its use · 5 CTA | apps with several clear segments | showcase: auto-ordering can stay on |
| **Photo dump / UGC deck** | 4 to 7 phone-real photos of one person's day, short captions in their voice, the app in one or two of them, CTA last | Gen Z, lifestyle, habits; TikTok photo mode | looks like a real person's post; never presented as a real user |
| **Chat story** | 1 the first message (the pain in the user's words) · 2 to 4 the conversation · 5 the answer and the CTA | coaching, learning, AI companions | stylised generic bubbles; a fictional chat is never shown as real |
| **Comic / illustrated story** | 4 to 6 panels with one character in the brand's style | brands with a mascot, kids and family, casual apps | the brand's own mascot or an original character, described fully |
