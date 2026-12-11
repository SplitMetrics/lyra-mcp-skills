# Models, how to think about UI motion, lifehacks

## Which model for UI

**Two models, chosen by who leads the shot:**

- **The screen leads → Seedance 2.0.** Lyra's own model for UI/UX and moving text; it takes images as **frames** (kept exactly). Use it for UI motion, floating phones, cards, demos, UI inserts and the end card.
- **A person leads → Seedance 2.5.** When the video is mostly a realistic person (UGC, talking head, lifestyle, a scene with a lot of human action), the main clip is **Seedance 2.5** with references: the character image and the phone shot (character + screenshot). Seedance 2.5 is the best model for people and also handles a phone moment well.

**Person + UI: the two-step method.**
1. Make the person's clip on **Seedance 2.5** with the phone shot as a reference, and **check how the UI behaves** in it with the user: the screen identical to the screenshot through the whole moment (first, middle, last frame), no morphing text, the tap in the right place.
2. **If the UI breaks** (or the UI moment is long or important, so plan it from the start): make a **separate UI-only clip on Seedance 2.0** with the phone shot (or the screenshot) as **frame**, a few seconds of the screen with a finger tap or a small move, and lay it over that moment in the Video Editor (layer above the main clip, trimmed to the moment). The person's acting stays from 2.5, the exact UI comes from 2.0.

| Situation | Model | How images connect | Clip |
|---|---|---|---|
| **The screen leads** (UI motion, floating phone, cards, demo) | **Seedance 2.0** | **frames** (first, + last for a state change) | 4 to 6 s, one screen or one state |
| **A separate screen or UI insert** to lay over the main video in the Video Editor | **Seedance 2.0** | **frames, never references** | 3 to 5 s, trimmed to the moment |
| **A video mostly with a realistic person**, UI in it (UGC, talking head, lifestyle) | **Seedance 2.5** for the main clip | references only (character image + phone shot) | as the scene; **check the UI**; if it breaks, a separate **Seedance 2.0 UI-only clip with frames** laid over that moment |
| **A short phone moment where the screen matters more than the person** | **Seedance 2.0** | frames | 3 to 5 s, cut into the person's video |
| **A lot of UI** (several screens, many small texts, a flow) | **Seedance 2.0** | frames | **split**: one clip per screen or state, 4 to 6 s each, joined in the Video Editor |
| An exact change from state A to state B (tap, toggle, result appears) | **Seedance 2.0** | first frame = A, last frame = B | 4 to 5 s, one tap |
| The end card coming alive | **Seedance 2.0** | frame | 3 to 4 s |
| Brand motion background behind layered UI | Seedance 2.0 | prompt only (no text) | 8 to 10 s |

Never: an image as first/last frame on Seedance 2.5 (error) · frames and references mixed in one node · one long busy clip carrying the whole UI story · 1080p without the user choosing it (720p by default; Seedance 2.0 Fast and Mini can't do 1080p).

**How much UI is "a lot".** Split when a clip would show more than one screen, more than one state change, a scroll through a list, or small text the viewer is supposed to read. Keep it in one clip when the UI is a single screen glimpsed for 1 to 3 s inside a bigger scene.

---

## How to think about UI motion

**What it is.** A short ad where the app is shown as designed objects in motion: a phone with the real screen floating in a brand-colored space, screens sliding in as cards, a button pulsing, a finger tapping and the result appearing, the icon bouncing into the end card, a headline landing between screens. It sells by showing **what the app looks like and what it does**, cleanly and fast. It works for apps whose UI is attractive or whose result is visible on the screen (a plan, a chart, a scan, a finished edit, a balance).

**Motion that keeps text safe vs motion that breaks it:**

| Safe (default) | Risky (only with frames and a check, or as a layer) | Breaks text (avoid on anything with text) |
|---|---|---|
| locked camera · slow push-in or pull-out · gentle float or drift · fade · slide in from an edge and stop · small scale from center · light sweep or glow across the glass · soft shadow and depth · button pulse · small icon bounce · one finger tap · a card lifting a little off the screen · background motion behind the UI | A → B with first + last frame · a short scroll of a few rows · a card fanning out of a stack · the screen expanding to fill the frame · a toggle or check mark switching | rotation, flips, orbits around the phone · deep 3D perspective · heavy bounce or elastic stretch · one screen morphing into another without both states given · letter-by-letter typing · counting numbers · several text elements moving at once · long fast scrolls · whip pans across UI · the phone turning so the screen goes out of view and back |

**Principles:**

- **Real screens, not redrawn ones.** Real screens build trust and show what the viewer will actually get.
- **One product moment per video.** One key screen or one "aha" (the plan appears, the chart fills, the scan finds it), not a walkthrough. A second feature is a second video.
- **One primary movement + one supporting movement per shot.** Everything else is still, and the prompt says so.
- **Describe stillness as much as motion.** What isn't mentioned gets guessed: "the screen content and all text stay perfectly still and sharp" is as important as the motion line.
- **Let the screen rest.** A screen that must be read stays still for at least 1.5 to 2 s.
- **One look.** Light or dark, not both; flat 2D or 2.5D depth over heavy 3D (3D only when it shows a real object); the brand palette; glass, glow and gradients only if they match the brand.

---

## Lifehacks for UI in AI video and images

What practitioners and Lyra's own templates do to keep UI exact (2026):

1. **Start from the sharpest possible source.** Full-resolution PNG screenshots of the current version; small type blurs and shifts first, so the screen should take a large part of the frame (about half the frame height or more for a read moment).
2. **Clean the screenshot before anything else:** no personal data, notifications, carrier names, debug bars or placeholder text; full battery and signal icons. Ask the user for a clean one rather than letting a model "fix" it.
3. **Crop and compose at the video's ratio** (9:16) with margin around anything that will move, so the model never has to extend the picture by inventing content.
4. **Give every image one job, and say it.** "[the first frame] is the exact start of the clip; [the last frame] is the exact end"; "[Image2] is the phone screen; reproduce it exactly". An image without a stated job leaks or gets redrawn.
5. **Name the anchors, briefly.** "keep the layout, every text, icon and color exactly as in the image"; then list the 3 to 5 most important visible texts in quotes so the model and the checker know them.
6. **Lock the camera, then add one move.** Test in steps: first the UI still with only light moving; then one slow push-in; then one small action (a tap). If the UI drifts, reduce motion before changing anything else.
7. **Use a carrier.** Let one stable element (the phone outline, the logo, a light source) persist through the shot; viewers track it and small artifacts hide.
8. **Hard change → two passes.** For a big transformation, generate a stable midpoint first (A → mid, then mid → B with first + last frame) and cut them together, instead of one clip that morphs.
9. **Short beats long.** UI clips around 4 s (Lyra's own tip); a 4 to 6 s clip is trimmed to the 1.5 to 3 s that look perfect.
10. **Overlay what must be exact.** Generated footage carries the scene, motion and light; the exact screenshot, logo, price or legal line goes on top as a layer for the moment it must be read (the phone static or nearly static under it).
11. **Change one variable per rerun** (motion, wording, or the frame), never several, and never rerun an unchanged prompt.
12. **Check three frames of every clip:** the first, the middle and the last. Text that is right at the ends can still wobble in the middle.
13. **End every prompt with "no new text, no captions, no subtitles, no watermark, no UI redesign".**
