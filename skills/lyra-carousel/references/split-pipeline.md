# One script, Text Split, cards

## The split pipeline: one script → Text Split → cards

### What the Text Split node does

Lyra's **Text Split** node (action `text_split`, model `openai/gpt-5-structured`) receives a text and returns it as an array of parts. Its own system prompt, word for word in effect:
1. It must split into multiple parts, never one.
2. It splits at every major structural boundary: headings ("##"), scene breaks, chapter markers, dividers ("---").
3. Each part is a complete section; it never splits mid-sentence or mid-paragraph.
4. It **drops the dividers** ("---"); they are separators, not content.
5. It **copies the text exactly** into each part: no rewriting, summarising or adding.
6. At least 2 parts.
7. **A target part count written before the text** makes it aim for about that many parts, still respecting the boundaries.

Two consequences shape everything below: **whatever sits between two dividers becomes one card's prompt, exactly as written**, and **anything before the first card becomes its own part** (and shifts every card by one).

### Writing the carousel script for the splitter

The script is a user text node "Carousel script", written by Claude, connected to the Text Split node.

1. **The target count goes in the Text Split node, not in the script.** Rule 7 reads a count "provided before the text": when the canvas node has a field for it (a part count or a prompt), set it to N there. Don't write "Target: 5 parts" as the first line of the script: the splitter copies text exactly, so the line can end up inside card 1 and be printed on the image. The dividers already make N parts.
2. **The script is the cards only.** No title, no intro, no Story Bible section, no notes: they would become parts. The Story Bible lives in its own note node.
3. **Cards separated by a line with only `---`.** N cards = N − 1 dividers. No `---` and no `##` anywhere inside a card.
4. **No markdown headings on the cards.** A heading is copied into the part and the image model may print it ("Card 1", "Hook"). Each card starts with its format line instead: `Static app ad, carousel card 1 of 5, vertical 4:5, …`.
5. **Every card is a complete, self-contained image prompt** (base Prompt rules, static ad): format and ratio in words → each reference's job → the **anchor lines word for word** (character, world, camera and light, palette, type system, layout grid, continuity devices) → this card's role, moment and allowed changes → the layout top to bottom with every text in quotes → the screen "exactly as supplied" + its key texts, if any → "The only text in the image is …" → a short "Avoid …" line. 100 to 220 words per card.
6. **References are named the same way in every card** ([Image1] = the persona, [Image2] = the style reference, [Image3] = the screenshot of this card), and each card's image node gets the same inputs in the same order, so the names stay true.
7. **One paragraph per card** where possible (the splitter never cuts inside a paragraph; one paragraph per card makes a wrong cut impossible).

**Pattern: carousel script (fictional pet care app Pawly, POV time arc, 5 cards; cards 2 to 4 shortened here with […] for space, written in full in a real script).**

```
Static app ad, carousel card 1 of 5, vertical 4:5, UGC phone-photo style. [Image1] is Mia: use her face, curly hair in a loose bun and grey hoodie exactly. Mia, 21, light brown skin, freckles, dark curly hair in a loose bun, no makeup, oversized grey hoodie, thin silver hoops. Biscuit, a medium tan mixed-breed dog with one floppy ear and a red collar. Her small flat's kitchen: wooden floor, a steel water bowl, a green leash on a hook by the door. Shot on a 24mm phone camera, deep focus, soft morning window light from the left, natural skin texture, visible pores. Moment: 7:40 am, she kneels on the kitchen floor next to Biscuit, who scratches his ear with a back paw, she watches him, worried. Layout from top to bottom: top 22%: a forest green #1F4D3A band with the headline "7:40. He's scratching again." in a heavy rounded sans-serif, cream #FFF8EE, very large, left-aligned · middle 63%: Mia and Biscuit on the kitchen floor, the green leash on its hook at the right edge of the frame · bottom 15%: green band, a small orange #F28C28 arrow "→" bottom-right. The only text in the image is the headline and the arrow. Avoid: beauty filter, studio lighting, extra text, logos.
---
Static app ad, carousel card 2 of 5, vertical 4:5, UGC phone-photo style. [Image1] is Mia: […same anchor lines word for word…] Moment: 8:15 am, she sits at the kitchen table scrolling a forum on her phone, Biscuit under the chair, the room the same. Layout from top to bottom: top 22%: green band, headline "Forum tab number nine." […] bottom 15%: arrow "→". The only text in the image is the headline and the arrow. Avoid: […]
---
Static app ad, carousel card 3 of 5, […] [Image3] is the app screen. Moment: she photographs Biscuit's ear, then turns the phone to us, the screen displays [Image3] exactly as supplied […] visible on screen: "Ear check", "Watch for 3 days", "Call your vet if it spreads". Headline "So I took one photo." […] arrow "→" […]
---
Static app ad, carousel card 4 of 5, […] Moment: evening, warm lamp light, she sits on the sofa with a book, Biscuit asleep on her feet, calm, a small smile. Headline "Not an emergency. Just a plan." […] arrow "→" […]
---
Static app ad, carousel card 5 of 5, […] Moment: evening, she holds the phone toward us with the ear check screen [Image3], Biscuit asleep. [Image4] is the app icon, [Image5] is the App Store badge. Layout: the whole scene softly blurred and darkened, a forest green #1F4D3A panel over the lower half · upper half, centered: the app icon from [Image4], exactly as supplied · under it the line "Know when to worry." in cream · below, on its own line, "Download" · a small cream arrow pointing down · bottom, above the lowest 20%: the badge from [Image5], exactly as supplied No drawn button. The only text in the image is the line, "Download" and the badge. Avoid: […]
```

**Check before building (Claude, Stage 0):** the script starts directly with card 1; count the dividers (N − 1); no `##`, no title, no notes in the script; the anchor lines identical in every card (diff them); every card ends with "The only text in the image is …"; every quoted text matches the concept; total length of each card 100 to 220 words.

### Connecting it in Lyra

`Carousel script` (user text) → `Text Split` (`text_split`, `openai/gpt-5-structured`) → `Card 1` … `Card N` (Image Generation, Nano Banana Pro). The persona, the style reference and the uploads (screenshots, logo) connect to the cards that use them, in the same order on every card.

**What the MCP tools can and can't do (Oct 2026).** `list_node_configs` lists `text_split` with `openai/gpt-5-structured` as its preferred model, but there is **no create tool for it** (as with Creative Analysis). So:
1. `get_workflow`: a Text Split node already on the canvas (the user added it, or a template has it) → `update_node` its model and settings if needed, `connect_nodes` script → split → cards, read its price next to Run.
2. No Text Split node → ask the user once to add one from Lyra's node menu (one click on the canvas), then continue. Don't wait in silence: build everything else meanwhile.
3. **How the parts reach the cards must be checked on the first build** (which part goes to which image node, whether a connected text replaces or joins the image node's own prompt). Until the team has confirmed it, every card's image node **also gets its full card prompt in its own prompt field** (the same text as its part), so the carousel runs correctly either way. Write down what the first run shows in the project notes, so the next build skips this check.
4. Connect the split's outputs to the cards **in card order**, left to right on the canvas.

**Two modes, said in the plan:**
- **A. Split driven (recommended once confirmed):** the script is the source; the user edits the story in "Carousel script", reruns the split, reruns the cards. Best for iterating the story, changing N, testing new hook cards.
- **B. Direct (fallback):** the script stays as a note; each card's prompt lives in its image node. Use when no Text Split node is available or the routing isn't confirmed yet.

### The user's own text as the source

The split also turns **text the user already has** into a carousel: a blog post, a video script, a list of features, real reviews from the Brand Kit, a story, a lesson. Claude:
1. reads it and finds the arc in it (the hook, the beats, the payoff), proposes N cards and the arc in plain words;
2. restructures it into cards: the user's own words stay where they are the on-image text (the base rule: the user's words stay as given), shortened only with the user's yes; the anchors and the layout are added around them;
3. writes it as a carousel script (rules above), never feeding the raw text to the splitter: raw text would be cut at its own paragraph breaks and give cards without anchors, layout or the "only text" line.
