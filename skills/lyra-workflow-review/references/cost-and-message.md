# Steps 4 and 5: what a rerun costs, the review message

## Step 4. What a rerun costs

Prices come from `credits` on the nodes (one run of the node; an Image Resize with two ratios already counts both). Never guess; a paid node with `credits: null` is priced "unknown until {setting} is set". A video on adaptive or auto length (`adaptive`, `-1`) is priced at the model's longest length (Seedance 2.5: 30 s, ≈ 1 180 credits at 720p, Dec 2026): say "up to".

**Text nodes in a rerun.** Rerunning a text generation node (Video Script, Voiceover Script, Music Brief…) writes a **new** text, so everything after it can change, not only the picture. Price "everything" both ways when the workflow has text generation nodes: with the texts rewritten, and keeping the texts (only the media nodes). Keeping them is the default for "rerun the same ad".

1. **Everything.** The sum of `credits` of every node that generates (images, video, audio, resize, translation), without the text generation nodes by default (above), plus a second line with them. Skip: frames (a Section's `credits` is already the sum of its nodes; counting both doubles it), notes, uploads, user text, the Video Editor (free).
2. **By section.** The Section's `credits`, or the sum of its nodes when there are no sections, per step.
3. **From a node on.** For the parts the user is likely to redo (each clip, the character, the music): that node plus every node downstream of it along the edges, the Video Editor last. This is the price `lyra-fix` will quote, so the user sees it before they ask.
4. **Only what has no result yet** — when some nodes were never run: the price to finish the workflow.
5. **Time:** add up `estimated_generation_time` along the longest chain of nodes (nodes of the same stage run side by side), min to max. A Section's time is its slowest node, not the time of the whole section.
6. **Balance** of the right workspace (Step 1.3), and whether the full rerun fits.

> | Rerun | Nodes | Credits |
> |---|---|---|
> | Everything, same script | Heroine 23 · Frame 2 23 · Video 504 · Music 13 | **563** |
> | Everything, new script | + Video Script 1 | 564 |
> | From the heroine on | Heroine → Frame 2 → Video → Video Editor | 550 |
> | Only the video | Video → Video Editor | 504 |
> | Only the music | Music → Video Editor | 13 |
> Balance {X} in {workspace} · the full run takes about 3.5–6 min (heroine → frame 2 → video).

---

## Step 5. The review message

One message, in the user's language, in this order:

1. **The workflow:** name, link `https://app.lyra.splitmetrics.com/workflows/{uuid}`, the variation, the Brand Kit (or "none").
2. **What it does** (Step 2).
3. **Problems** (Step 3), heaviest first: Blocks → Wastes credits → Confusing. One line each with its fix. Nothing found → say so in one line ("No broken connections, no invalid or empty nodes"), and what wasn't checked ("results not checked: no browser").
4. **Costs** (Step 4).
5. **One question** with the offers, each with its cost and where it goes (in place or a variation):
   > Want me to fix it? I can: (1) put your logo into the empty "Upload Image" (it's the template's logo slot) or leave it as it is, (2) replace "[App Name]" in the script with Lull, (3) tidy the canvas by the Lyra template style in a variation, so your version stays as it is. The fixes are free; after (2) the script and the video need a rerun, 505 credits. Which ones?

No changes in this message. Several problems of the same kind → one line ("4 upload nodes with no file: …").
