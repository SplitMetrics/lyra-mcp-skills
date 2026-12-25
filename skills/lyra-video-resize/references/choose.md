# Choosing the way per ratio, and the card

## Read the master first

1. `get_workflow` on the master's workflow: the final Video Editor ("FINAL · …"), its composition, the clip nodes, their model, ratio and resolution.
2. For each clip, where the action sits in the frame (the face, the hands, the phone, the product), from the keyframes or a look at the render in the browser. This decides whether a crop keeps it.
3. The text layers, the captions' position and the end card: they will be laid again for the new frame.

## Canvas sizes

| Ratio | Canvas | Typical placement |
|---|---|---|
| 9:16 | 1080×1920 | Stories, Reels, TikTok (the master) |
| 4:5 | 1080×1350 | Feed (Meta) |
| 3:4 | 1080×1440 | Feed, some placements that take 3:4 |
| 1:1 | 1080×1080 | Feed, square placements |
| 16:9 | 1920×1080 | YouTube, landscape placements |

Safe zones per placement: `../../lyra-image-resize/references/placements.md`.

## Which way to recommend

- **9:16 to 4:5, 3:4 or 1:1, action in the middle of the frame in every shot** → A first (identical, free).
- **9:16 to 16:9** → B first: a crop keeps less than a third of the width.
- **16:9 to 9:16 or 4:5** (a landscape master) → B first; A only when every shot has its action in a narrow middle band, with a position per shot.
- **Any ratio where a crop cuts a face, a hand, the phone screen or burned-in text** in at least one shot → B first for that ratio, and say which shot.
- **The user wants it identical** (a test where only the size may change) → A, even if some edge is lost; say what is lost.
- **Unsure** → offer both for that ratio, each in its own variation, and compare.

## The card

One card per request, the recommendation first, with the price of each way:

"How should I make the 4:5 version? · A. Crop the finished video (identical motion, 0 credits, the top and bottom edges are lost) · B. Generate it again in 4:5 with the master as a reference (recomposed, close but not identical motion, ≈ 380 credits) · Both, to compare (≈ 380)"

Several ratios: one line per ratio in the message, one card for all ("4:5 crop, 16:9 regenerate · Both ways for every ratio · …"). Price B from the clips' price in `../../lyra-video-ad-generation/references/models.md` (same duration, the master's resolution, unless the user picks a cheaper look first). The card is the approval: its yes builds and runs.
