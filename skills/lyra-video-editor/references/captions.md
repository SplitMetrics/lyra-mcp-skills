# Captions

- **Ask first, never by default.** Captions yes or no is the user's choice, in the one approval message. Recommend yes for any ad with speech (most people watch muted).
- **House style: no box.** White text with a thin outline (`styleId: "outline"`), the spoken word in colour (`animation: activeWordColor`). A box (`blackBox`, or `activeWordHighlight`, which puts a box behind the spoken word) only when the user asks for one, or when the text can't be read without it (a busy, bright background), said in the plan.
- **The colour is never Lyra's default yellow.** Set `highlightColor` (and the box colour, if there is a box) to fit the video: the Brand Kit's accent colour or the logo's colour first; no Brand Kit → a colour taken from the video itself (its key object, UI, light) or a neutral (white, light grey, a soft tint of the video's palette). Yellow only when it is the brand's or the video's own colour. It must read clearly on the frames where captions sit; check it in the edit check. Say the colour and where it comes from in the plan ("captions white, spoken word light blue from the Windows title bar").
- **Made only by the Captions button** (Step 3). Only on speech.
- **Size 80** on 1080×1920 (Lyra creates 115). Max 2 lines.
- **Lines break at meaning:** each caption is a whole phrase or clause ("Yellow leaves on my monstera."), never one that ends on an article, preposition or half a phrase ("Yellow leaves on my"). Check the cut points in `words` and merge the pieces Lyra split badly.
- **Not over an app insert:** while a phone or screen insert is on, the captions move below it or the insert moves up.
- **At 75% of the height** (the house default): caption track `position {x: 540, y: 1440}` (0.75 × height on other canvases). Lyra's own default is lower (~88%), so always set it. On close-ups this lands under the mouth, on wide shots at chest level. Never over a face or the mouth: if a face sits there, move the captions lower (y ≈ 1530, at most 1650). If the user wants them elsewhere, place them there. Don't pull them up into the red Reels frame.
- **Word check against the script, every time**, in the Edit tab or in the composition's `words`: the app name, names, numbers, punctuation, ellipses, and missing lines (whispers and quiet speech drop whole phrases). Missing words are added with their timing from the script pace.
- The first word visible from its first frame (an entrance animation can hide it).
- After any change to the VO or the clips, captions are made again and checked again.
