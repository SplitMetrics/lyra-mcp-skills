# The phone shot and the end card

## The phone shot: screenshot + character or scene in one image

Whenever the screenshot is combined with a person, a hand, a phone on a backdrop or a place (`../lyra-video-ad-generation/references/app-ui.md`, UGC phone moments, screen to world), the combining happens in **one Image Generation node** (Nano Banana Pro) with the character or scene image and the screenshot connected:

- The prompt gives each input its job: "[Image1] is the woman: face, hair, hoodie, room and light. [Image2] is the app screen: display it on the phone exactly as supplied."
- Fidelity line, always: "Preserve the screen exactly: the same layout, typography, spacing, icons, colors and every word and number. Do not redesign, simplify, translate or add anything to the interface."
- Then list the key visible texts in quotes ("Today", "Top 3", "Plan my day").
- Phone almost front-facing to camera (tilt up to about 15°), the screen large, no fingers or reflections covering text, a generic modern phone without a brand logo.
- **Check with the user before any clip:** "Compare the phone screen with your screenshot word by word: titles, buttons, numbers, small labels, icons, colors. Anything different?" Even one wrong character → rerun the image (cheap), with the wrong text named in the prompt ("the button reads exactly 'Start', not 'Stat'").
- After two failed reruns: make the screen larger in the frame and simplify the pose; if it still fails, keep the screen turned away in the person's shot and show the UI as a separate Seedance 2.0 frame insert or as the screenshot layer.

## The end card

The template and its sources live in `../lyra-ad-standard/references/end-card.md`: the client's own end card first (the Brand Kit field "End card / packshot"); otherwise built from the official logo or icon (found on the store pages and the official site when not in the kit, never generated); the background is the video's last frame blurred or darkened with a brand-color panel over it; the line that closes the hook's pain (the offer or USP from the kit); "Download" on its own line; an arrow down to the platform's own button; the official store badge; nothing important in the bottom ~20% and right ~15%; **1.5 to 3 s, music or VO to the last frame**. The ending type (end card, native, or both for an A/B) is picked in the quiz. This skill adds how to build it without losing a letter.

**Platform versions.** An **iOS version** (App Store badge) and an **Android version** (Google Play badge) when the campaign runs on both; everything else identical. No drawn install button: the arrow points to the platform's own. A store-page look (rating, review count) only when the user asks for it and the numbers are real; never fake numbers, fake reviews or the OS system UI.

**How to build it:**
1. **The client's end card file** → an image layer for the last 1.5 to 3 s (rung 1); for a little life, the same file as **first frame on Seedance 2.0**, 3 to 4 s: "the app icon bounces in slightly and settles; every text and the layout stay exactly as in the image", trimmed in the Video Editor, then the original file as a layer for the final hold if any letter drifted.
2. **No end card** → design it by the template as an image (Nano Banana Pro, 9:16): the video's last frame connected as the background to blur or darken, the official icon or logo connected, the line and "Download" written in quotes, an arrow down, brand colors, generous space; the store badge left out of the image and added as a layer. **Check every letter with the user**; then animate it as above.
3. Text the end card needs that isn't in the image (a price, a disclaimer) → Video Editor text, never generated.
