# Cast and consistency

A 60 s film is about 3–6 takes on Seedance 2.5 (more on Seedance 2.0), and a longer film scales the same way (`takes.md`); holding the same faces through all of them is the hardest technical part. Consistency comes only from images connected as references and the fixed details repeated in prompts (`../lyra-video-ad-generation/references/consistency.md`), never from a text node.

**Character card.** For every character, written once in the script node and repeated word for word in every prompt where they appear:

> Mia (hero) · 29 · junior designer · warm olive skin, a few freckles, dark curly hair in a low ponytail, small gold hoop earrings · sage-green overshirt over a white tee, dark jeans, white sneakers · expressive, clumsy, kind · voice: young woman, late 20s, warm American accent, a little breathless when stressed

**Signature outfit.** One outfit per character for the whole film (cartoon logic, and it helps the model hold identity). Change it only when the story needs it (pyjamas at night), and then make a second character image from the first.

**Cast size.** As the story set it (`../lyra-short-drama/references/people.md`): up to 60 s the hero plus 2–3 people, a long film the hero plus 3–5; a crowd only as 3–4 faces. Pets and mascots count as characters and get their own sheet. A witness who appears once can stay unnamed but still gets a one-line card ("the neighbour: woman, 70s, grey bob, lilac cardigan, slippers").

**Character sheet images (stage 1):** one Nano Banana Pro image per character, 9:16, 2K, two sheets per character, A and B (`../lyra-workflow-steps/references/two-people.md`: two clearly different people, or the same described person in different outfits; count 1 each). **Show both sheets of every person in the chat** (`show_run_results`), say which you recommend, and let the user pick before anything is built on them; set the pick yourself on every node that uses it. full body, front three-quarter view, neutral pose, plain soft background, the style anchor and the card word for word. For the hero of a long film, a second sheet with a close-up of the face (and, for realistic drama, a profile) helps hold identity across angles. These are the references for every keyframe and clip.

**Location keyframes:** one image per scene, made **with the character sheets as input images** ("Use the exact characters from the reference images… new scene: …"), so face, outfit and style carry over (as Lyra's own story templates chain their scene images). One keyframe per place is enough when several scenes happen there; mirror scenes in the payoff reuse the pain chain's keyframe, changed by light and props ("the same hallway, morning sun, the puddle gone, the dog sitting calmly").

**References per take:** a small, purposeful set: the people in the take + the place image(s), usually 2 to 4, never the neighbouring take's frame. Assign each in the prompt: "[Image1] is Mia… [Image2] is Leo… [Image3] is the kitchen at night". Never connect the whole cast to every clip.

**Voices:** one voice anchor per character in the card, word for word in every clip where they speak; one narrator voice for the whole film.

**What hides drift between takes:** the seams (`seams.md`), time cards, cuts on action, a cut to a reaction or a detail, and a stylized look.

## The phone and the app on screen

**The phone moment.** At the turn and in the ask, the phone screen shows the **app icon / logo screen** (the user's logo on the brand color) or the user's real screenshot, made as a phone image with the logo or screenshot connected as reference, in the film's style (`../lyra-video-ad-generation/references/app-ui.md`). **One phone image per phone that appears** (the messenger's, the hero's), each connected as a reference to the clip where it appears. No notifications, lock screens or OS UI. Check every screen letter by letter; if it breaks, turn the screen away in the clip and lay a short UI insert or the logo screen over it in the Video Editor.
- **No logo and no screenshots:** the screen stays turned away, the app is named in the line and in the caption, and the end card waits for the logo (ask for it before the final run).
- **Never invented UI,** never a full walkthrough; one screen or the logo is enough in a drama. An AI tutor or chat on a screen is shown only from real screenshots, or as a voice the hero answers with the screen turned away.
- **The feature is shown by what the hero does,** never by a card with its name or a line reading the screen.
