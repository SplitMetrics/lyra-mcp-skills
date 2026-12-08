# Two different people, every time

Video skills call them Character A and B, image skills Persona A and B: the same rule.

Any ad with a person gets **two different characters to choose from, Character A and Character B**: two image nodes with two different prompts, count 1 each. This is the default on every build, the first one too, even when nobody asked for a choice. Two takes of one description (count 2) come back as the same face in a slightly different pose, and the user has nothing to choose from.

- **How different.** Write both cards side by side. They differ on **at least 4** of: age band (10+ years apart) · gender (when the audience allows) · skin tone and ethnicity · hair (colour, length, texture) · build · style and wardrobe, colours included · energy and archetype (a quiet student vs a confident professional). Test: could a stranger mix them up at thumbnail size? Then rewrite B.
- **Both from the audience.** Both are believable people from the Brand Kit's audience. A persona type picked in the quiz ("a student 18–25") is not an exact description: A and B are two very different people of that type.
- **One exact person** (the user described the look in detail, or said "this character"): the same person in both, with a clearly different outfit, colours, accessories and setting, and hair styling if the user didn't fix it.
- **Only one character** when: the user uploads the person (photo, character sheet) or reuses one from an earlier ad, says "one character" or "no options", or the ad has no person. A mascot fixed by the Brand Kit: B is the same mascot in another pose or outfit, if the kit allows.
- **Say it everywhere.** The plan table has two rows, "Character A · …" and "Character B · …"; the approval message says in one line how they differ and that the run stops once for the user to pick one.
- **The user picks, in the chat.** Run A and B first (stage 1, a few credits), then `show_run_results` so both pictures appear in the chat, and ask with a card: "Character A (recommended) · Character B · make two new ones". Nothing that uses the person (phone shots, keyframes, clips) runs before the answer. This is the one planned stop after the approval yes; say it in the approval message ("first the two characters, you pick, then the rest runs"). Skip the stop only when the user said "just do it", "no options" or picked the person already.
- **Self-check before the run.** Count the character nodes. One node, or two whose cards differ only in pose, expression or one detail → stop and rewrite B before spending credits.
- **Any choice is a real choice.** The same for every set of options Claude offers (hooks, keyframes, concepts, ads, end cards): different ideas, compositions or people, as different prompts. Count 2 or 3 is only for extra takes of one exact image.

## Connections and switching

- **Connections:** A (the recommended one) is connected at build time to every node that shows the person; B is built and run, connected to nothing. The user picks B at the stop (or later) → on every node that uses the character, `disconnect_nodes` A and `connect_nodes` B with the same role, pre-run check (Step 5), rerun what depends on it, its credits in the same message.
- **Why never count 2 for a choice:** count 2 on one node runs the same prompt twice and returns the same person from a slightly different angle, so there is nothing to choose. Count 2 stays only for more takes of one exact image (a keyframe, an ad).
