# Persona and consistency (Reference E)
**Persona (Lyra's Character Generation and Character Brief rules).** If the canvas has a Character Generation or Character Brief node, `update_node` its prompt; otherwise a Pro Image Generation node written to the same rules:
- Exact identifiers: age range, gender, ethnicity, hair (color, length, style), face details with small imperfections, build, distinctive marks. Clothing is the main consistency anchor.
- Natural, not model-like; slightly imperfect; looks directly into the camera (selfie or front POV) unless the scene needs otherwise; in a believable real place tied to the product context; feels like a real person from Stories or TikTok.
- Framing by shot: full body (lifestyle, action, with footwear) · waist up (conversational, product holding, testimonial) · close-up (emotional hooks, reactions). Framing by ratio: 9:16 person in the central 65% with space for text top and bottom · 4:5 and 1:1 waist up, centered · 16:9 off-center on the thirds.
- Expression by the moment: caught or excited for a hook, tired or annoyed for the problem, relieved for the solution.
- No text in the persona image. No stereotypes, no real people or lookalikes; adults only as the speaking or main persona.
- Character card written once, repeated word for word: "Mia · 21 · student · light brown skin, freckles, dark curly hair in a loose bun · no makeup, slight dark circles · oversized grey hoodie, thin silver hoops".

- **Two different personas, A and B, every time:** `../lyra-workflow-steps/references/two-people.md` (how different, one exact person, connections and switching). Image skills call them Persona A and B.

**Across a series:** the persona image connected as reference to every image with the person ("[Image1] is Mia: use her face, hair and hoodie"); the place, light and style anchors repeated word for word; the same model and ratio. **When it drifts:** move the identity line to the start, shorten the prompt, simplify the pose; a reference leaking light or framing → state its job or drop it; after two fails, regenerate the persona with a clearer front view and reconnect.
