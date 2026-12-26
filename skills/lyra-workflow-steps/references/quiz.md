# The quiz: three rounds of cards before any plan

The user decides the ad, Claude proposes. A brief, however detailed, starts the quiz; it never replaces it. **Known failure:** the user describes the ad in a few sentences, Claude sends back a finished concept and script and asks only about the model and the seconds. That is a fail even when the script is good: the user never chose the story.

## Rules

1. **Order is fixed:** round 1 The idea → round 2 The script → round 3 Production → the plan with its cost. No concept, script or price is presented as decided before round 2 is answered. The model and the length are never the first questions.
2. **Each round is its own message with cards** (up to 4 questions a card; two cards when needed), 2–4 options, the recommended first with one line why, plus the user's own answer. Wait for the answers: round 2 is written from the answers to round 1.
3. **How many:** video 10–14 questions over the three rounds; statics and carousels 6–8 over rounds 1 and 2, with production in the same card as round 2. Resize, translation, a fix or a free edit: only the questions that skill names.
4. **What the brief already says becomes the first option, not a skipped question:** "From your brief: a mom at the kitchen table (recommended)" next to one or two stronger or different options. Only hard facts are taken without asking, listed in one line above the card: the app, language, market, format size, exact length, legal wording, words the user wants said exactly.
5. **A script from the user** still gets round 2: their script is option one, kept word for word; the questions offer a sharper hook, a clearer product moment, another ending.
6. **Options are concrete and come from the Brand Kit,** the reviews and the brief: a hook is written out in full, a story turn is one sentence you can picture. Never "emotional / funny / informative" alone. Options in one question differ in idea, not in wording.
7. **An unclear answer** ("ok", "whatever") to a question about the idea, the hook, the person or the screens → ask that one again with the options. "You decide" on a question → take the recommended one and say so in the plan.
8. **Skip rounds only on the user's own words** ("don't ask, just do it", "surprise me"). Then the plan lists every choice made for them, one line each. A long brief, a hurry or an existing workflow is not a reason.

## Round 1. The idea

| Question | Options |
|---|---|
| **The pain or desire that leads** (always) | 2–3 real ones from the Brand Kit or reviews, in the audience's own words |
| **The concept** (always) | 2–3 different stories on it, one sentence each, the first not made for this brand yet |
| **Who is on screen** (always for video) | 2–3 people from the audience (age, life, mood, place) · a mascot or animation · no person |
| **The format** (unless the user named it) | UGC to camera · a story with scenes · animated · app screens in motion · a song |
| Who it is for, when the audience is broad | 2–3 segments |

## Round 2. The script

Sent only after round 1, about the chosen concept.

| Question | Options |
|---|---|
| **The hook** (always) | 3 hooks written in full: what is seen, what is said, the on-screen text; scored by `lyra-video-hooks` when that skill is used |
| **How the story goes** (always for video) | 2–3 versions of the middle: what goes wrong, what turns it, how it ends |
| **The product moment** (always) | which feature solves it and how it is shown: the screen in the hand, an insert, only the result |
| **How it sounds** (always with speech or lyrics) | the same line written in 2–3 tones, so the user hears the difference |
| **The CTA and offer** | the Brand Kit's offer · a plain line · the user's own |
| **The ending** (always for video) | the standard end card · native, on the person · both for an A/B |
| Must be said, must not be said, when the kit is silent | claims to avoid · a phrase to include · nothing special |

**Then the script itself, for a yes, before the plan:** a table with second · what is seen · what is said or sung (word for word) · on-screen text, and a translation when the user writes in another language. Its card: "The script works" · "Another hook" · "Change the story" · "Change the tone". Changes are made and shown again. Only an approved script goes to round 3.

For a static: the headline, the visual idea and the layout take the place of the story, and the card copy is approved the same way. For a carousel: the text of every card.

## Round 3. Production

| Question | Options |
|---|---|
| **App screens** (always when the ad shows the app) | found on the official store page · the user sends them · already in Lyra · no screen |
| **Length and placement** (unless given) | the length this script needs, first, with shorter or longer around it |
| Voice and language, when not clear | 2–3 voices or accents |
| Music | 2–3 moods that fit · none |
| Captions | yes · no |
| **Model** (always for video) | four options with prices (`../../lyra-video-ad-generation/references/models.md` → Model choice) |
| **Quality** (always for video) | 720p · 1080p, each with its price |

## Check before sending the plan

- [ ] The user picked the pain, the concept, the person, the hook, the story and the ending from cards, or told you to decide.
- [ ] The script was shown word for word and got a yes.
- [ ] The plan starts with one line "Your choices: …" that lists them.

Any box empty → go back to that round; don't send the plan.
