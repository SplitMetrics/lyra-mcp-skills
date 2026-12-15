# Fit, scripts and direction

## Fit, scripts and direction

**Fonts per script.** The source's type style may not exist in the target script (many display fonts have no Cyrillic, Greek, Vietnamese, Arabic or CJK). In Routes B and C describe the style **for that script**: "a heavy rounded sans-serif, Cyrillic", "a bold Japanese gothic (sans-serif) typeface", "a bold modern Arabic sans-serif, right-aligned". If the Brand Kit has a font per script, name it (the model may not match it exactly: say so once). Check the result for mixed fonts (one word in another style) and missing diacritics (ä ö ü ß, é è à ç, ą ę ł ś ż, ă ș ț, đ ơ ư and Vietnamese tone marks, ё й).

**RTL (Arabic, Hebrew, Farsi, Urdu).**
- The text reads right to left and is right-aligned; numbers and Latin brand names stay left to right inside the line.
- The **reading order of the layout** flips when it carries meaning: chat bubbles (the user's bubble moves to the left, the app's to the right), arrows and "→ swipe" cues, progress counters, a CTA corner, before / after (before on the right). A photo with a headline usually doesn't need mirroring; a layout with an order does (Route C, the layout map mirrored in words). Never mirror a photo with text, a logo, a phone or a face (it looks wrong).
- Check every RTL output with a native reader: models often reverse letter order, break the joins between Arabic letters, or put the punctuation on the wrong side.

**CJK (Japanese, Chinese, Korean).** Fewer characters, so lines get short and the zone can look empty: keep the size feel and the zone, not the line count. Vertical text only if the source is vertical. Simplified vs Traditional Chinese are different scripts and audiences (`zh-CN` mainland and Singapore, `zh-TW` Taiwan; Hong Kong uses Traditional with Cantonese wording). Japanese mixes kanji, kana and Latin: the app name often stays in Latin or uses the app's own katakana name.

**Complex Indic scripts and Thai.** Highest risk of broken letters in generation. Keep the text short, large, on a clean zone; check with a native reader; after one failed fix go to Route D for that block.

**Text over the picture.** A longer line can grow over a face, the phone or the product. The safe zones and clean zones of the base skill (layout map) still hold in every language; if the text no longer fits its clean zone, it's Route C (the zone re-planned), not a smaller font.
