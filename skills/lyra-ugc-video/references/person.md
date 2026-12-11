# Person: casting from the audience

**Who talks.** Pick the archetype from the audience and the pain, then make it specific:

| Archetype | The viewer thinks | Works best for |
|---|---|---|
| **Mirror** (default for cold traffic) | "that's me" | most apps; same age, life stage, situation, problem |
| **Friend who figured it out** | "she's like me, a few steps ahead" | habits, productivity, money, learning |
| **Converted skeptic** | "she doubted it too" | categories with trust issues, objection-led ads |
| **Insider** (works in the field, no claimed credentials) | "she knows how this works" | finance, learning, career; never a fake doctor, lawyer or advisor, no white coat or titles |
| **Two people** (friends, couple, coworkers, interviewer + stranger) | "that's a real conversation" | skits, street interview, social and dating apps |
| **Parent / partner / roommate** | "that's my house" | family, home, health habits, shared money |

**Character card.** Write it once, in the script text node, and repeat it word for word in every image and video prompt (it is the character anchor, `../lyra-video-ad-generation/references/consistency.md`):

> Character: Dana · 31 · office worker · warm brown skin, short natural curls under a black headband, light freckles · no makeup, a little flushed · faded black running jacket over a grey tee, cheap white earbuds · energy: self-ironic, dry humour, a bit out of breath · voice: woman, early 30s, soft American accent, slightly breathy, relaxed pace

**Realism rules for the person:**

- Real, not pretty: natural skin texture, visible pores, small asymmetries, real hair, everyday clothes from the audience's life. Attractive is fine; model-perfect reads as an ad.
- Age, look and style match the segment and the market (a Lisbon student, a Texas mom, a Tokyo office worker look and dress differently). Diverse casting across variants, never stereotypes.
- Expression fits the moment of the pain (tired, annoyed, embarrassed, relieved), not a constant smile.
- One person in focus; a second person only in two-person formats.
- Never a real person, celebrity, known creator or a lookalike; never a real creator's voice; no third-party brand clothing logos.
- An AI person is never presented as a real customer, a verified user or a real review. First-person stories are creative scenes.

**Images: Nano Banana Pro, high quality, phone-real.** Every UGC person, keyframe and moment image is made with **Nano Banana Pro** (`google/nano-banana-pro`), the finals model (`../lyra-video-ad-generation/references/models.md`): it holds faces, skin, hands and real rooms best. Nano Banana 2 only for quick drafts, then the winner is rerun on Pro.

- **Settings:** aspect ratio **9:16** (the video's ratio, `../lyra-video-ad-generation/references/consistency.md`) · resolution **2K** by default, **4K** for close-up selfies where skin and eyes fill the frame · count 1 everywhere; the character comes as two nodes, A and B, two clearly different people (or, when the user fixed the person, two different outfits), `../lyra-video-ad-generation/references/consistency.md` → Two different characters. Read the values from `list_node_configs`.
- **High quality is not polish.** High resolution is there so the details survive into the video: visible pores, fine hair, fabric texture, the small objects of the room. The look stays phone-real (natural light, deep focus, no beauty filter, no editorial styling). Seedance 2.5 copies what the reference shows, so a plastic or blurry image becomes a plastic or blurry video.
- **Skin:** "natural skin texture, visible pores, fine lines, subtle redness, slight unevenness, a few blemishes, no makeup airbrushing, no beauty filter", sized to the persona (a tired student, a busy mom). Never "flawless", "perfect", "porcelain", "glowing".
- **Setting:** the real place of the pain moment with 2 to 3 lived-in details, motivated light, sharp readable background (`place-and-camera.md`). Never an empty, minimalist or showroom room.
- **Check before any video** (stage 1 gate): does the skin look like a real person filmed on a phone, and does the room look lived in? If not, rerun the image (cheap) with a stronger realism line; never spend video credits on a plastic image.

**Two personas for an A/B test.** One script, two character cards (different age, look or archetype), same place, same speech; two character images, two clips, two videos. The persona is the hypothesis ("students trust a peer more than an older sister type"). The performer decides as much as the script: the same text with another person can turn a loser into a winner. A hypothesis worth testing, not a rule: an older audience may respond best to a character younger than them (people want to see themselves as they feel).
