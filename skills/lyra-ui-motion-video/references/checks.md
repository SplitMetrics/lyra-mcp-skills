# Truth, mistakes, quality gates, naming, after the test

## Truth and fidelity

- UI only from real, current screenshots; no screen, feature, number, result or badge the app doesn't have. The ad promise matches the store page.
- Ratings, review counts, awards, "#1", user counts: only real, from the Brand Kit or the user, and only on the end card or as editor text.
- Store badges: only the official files; no OS system UI copies; no third-party logos or real phone brand marks.
- **Ads, not store previews.** A generated motion video is a paid ad. Apple's App Store preview videos must use real screen captures of the app; Google Play's preview video should show the real in-app experience. If the user wants a store preview video, say so and suggest a cut from real captures.
- **Brand safety** (Lyra's System Preamble, `../lyra-video-ad-generation/references/brief-and-script.md`): no profanity, no political statements, no unsubstantiated health claims, no competitor disparagement. The Brand Kit's **forbidden claims are enforced absolutely**, in every headline, caption, end card, visual and VO; if the user asks for one, say once that it is on the kit's forbidden list and leave it out unless the user confirms the kit is outdated.

## Common mistakes (UI)

| Mistake | Prevention |
|---|---|
| The model "fixes", simplifies or redraws the UI | Screenshots only; "exactly as supplied" in every prompt; check before clips |
| A UI video planned without asking which screens, in what order, where to tap | Screen questions first (Screens: ask first) |
| The next screen or a new state invented when there is only one screenshot | One screenshot → one-screen video; ask for the after-screenshot |
| More screens pushed after the user said one is enough | One screen, done well |
| A blurry or compressed screenshot used as is | Ask for better originals, or improve in Nano Banana Pro and check word by word |
| Pixel-perfect UI promised in a moving shot | Say once that UI is hard; aim for the first or second run; fix only the broken piece |
| A wrong letter in the phone shot carried into the video | Word-by-word check of every combined image before any clip |
| Text morphs during the motion | Seedance 2.0 frames, smaller motion, shorter clip, or a layer for the read |
| Subtitles, headlines, price or CTA written into a video prompt | Video Editor only |
| Seedance 2.5 or references used for a UI insert | Seedance 2.0 with frames |
| Seedance 2.0 forced on a person-led video | Person leads → Seedance 2.5; UI fixed with a 2.0 insert if needed |
| UI in a 2.5 person clip not checked | Check the screen on the first, middle and last frame with the user before the edit |
| Image connected as a frame on Seedance 2.5 (error) | 2.5 = references only |
| One long clip carrying the whole UI story | One screen or state per clip, 4 to 6 s, joined in the Video Editor |
| Screen-to-screen morph with only one state given | First + last frame, one tap as the cause |
| Rotation, orbit or deep 3D around a readable screen | Push-in, drift, slide, glow |
| Store badge, rating or review count generated or invented | Official badge files as layers; real numbers or none |
| No end card, a drawn install button, or the CTA only on the end card | The standard end card on every ad (1.5 to 3 s, sound to the end); the CTA said or shown before it |
| Image Translation used on UI screenshots | Localized app screenshots; only captions are written per language |
| Store screenshot with "Download now", "#1", badges (Google Play) | The store rules table |
| 1080p without the user choosing it | 720p by default; 1080p on Seedance 2.0 when the user picks it |

## Quality gates (UI)

- **Stage 0 (concept, Claude checks before sending):** screens, order and tap points confirmed with the user, and nothing planned beyond the screenshots received? Screenshot quality checked (better originals asked for, or improved and checked)? The "UI is hard" line said once? One product moment? Every element on the lowest rung it can live on? Seedance 2.0 with frames for every screen-led shot and insert, Seedance 2.5 for person-led clips with a UI check planned? A lot of UI split into short clips? No text in any video prompt except the "keep exactly" lines? Every editor text line written word for word? End card planned?
- **Stage 1 (design frames, phone shots, end card):** every word, number and icon on the screen identical to the screenshot? Nothing added, nothing missing? Screen large and legible at phone size? End card texts spelled right, rating real or absent? Look on brand?
- **Stage 2 (clips):** pause on the first, middle and last frame: does any letter, number or icon change? Only the planned elements move? Smooth, no flicker or warping? State changes match the after-screenshot? Ends held on the planned frame?
- **Stage 3 (final):** first frame moving and readable? One product moment clear in one watch? Readable screens rest long enough? Editor text one line at a time, in the safe zone, the same words as the VO? End card 1.5 to 3 s, sound to the last frame, the right badge per platform? CTA before it? Music under VO, no clip music? 9:16, planned resolution (720p by default), planned length? Named with its code?
- **Store sets:** every screen identical to its screenshot? Captions spelled right and within the store rules? Sizes exact for each store? First 3 slots carry the main value?

## Deliverable and naming

1. A "Fidelity map" text node.
2. Design frames, phone shots, the end card (iOS / Android), clips and the Video Editor.
3. One finished video per concept; or a store set per platform and variant.

Videos by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`), with the style and platform after the format: `Lumo_ADHDPlannersOverwhelmed_PlanInOneTap_UIMotion-HeroPhone-iOS_H1_9x16_EN_v1`. Store sets: `Store-{iOS|GP}-{locale}-V{variant}`, e.g. `Store-GP-en-V2`.

## After the test

Read it as in `lyra-video-hooks` (After the test). The style, the product moment and the end card are hypotheses: say which won. Store sets: judge by store conversion (page view → install) in Product Page Optimization or store listing experiments. Then offer: the winning style on another feature, a UGC version of the same moment (`lyra-ugc-video`), new hooks on the winner, other sizes (recompose 4:5 or 1:1, don't crop) or languages (localized screenshots, new editor text).
