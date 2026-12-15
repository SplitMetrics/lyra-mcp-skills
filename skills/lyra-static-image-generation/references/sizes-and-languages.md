# Sizes and languages (Reference H)
- Other ratios: **recompose, don't crop.** Simple layouts with text far from the edges → Image Resize node (Nano Banana 2, one output per ratio). Layouts where text or the hero must move, or Pro-level realism must hold → a Pro recompose node (`edits.md`). Check headline, CTA and hero inside the new safe zones.
- Other languages: ads without UI → Image Translation node (Nano Banana 2, one output per language); check every word with a speaker of that language if possible and check length (translations run longer; the layout may need a shorter line). Ads with UI → localized screenshots + the text written in that language, new Pro node.
- **Each size and each language goes in its own Lyra variation** (`create_variation` copied from the original); the main variation keeps only the master.
- Every adapted image is checked again: text, cropping, safe zones.
