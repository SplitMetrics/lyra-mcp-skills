# UI fidelity: the rules, the screens, the ladder

## UI fidelity rules (hard)

1. **Never invent or change anything in the UI.** No new screens, buttons, labels, numbers, icons, colors, fonts or layout; no "cleaning up", simplifying, translating or modernising the app. If it isn't in the user's screenshots, it isn't on screen.
2. **Every text that appears on a screen is identical to the user's screenshot**, letter for letter, number for number, including small labels, tab names, prices and dates. Maximum accuracy, every frame.
3. **Screenshots by default, a screen recording when the user has one.** Ask for screenshots. A screen recording the user gives goes in as it is, as a layer in the Video Editor (trim, zoom, speed): it is the most exact UI there is (`lyra-ad-standard`), and any frame of it works as a screenshot. Nothing for a moment → the screen faces away, is dark, or is blurred.
4. **No text generated into a video.** No subtitles, captions, headlines, stickers, price tags or overlays in a video prompt. Any text the ad needs (headline, caption, CTA, offer) is added **in the Video Editor** on top of the finished clips. The only text a video model may show is the UI text already inside the frame image it animates, and the prompt tells it to keep that text unchanged.
5. **Every image that combines the screenshot with something else** (the character holding the phone, a phone on a backdrop, an end card, a store screenshot) **is checked against the screenshot before any video is made from it**: every word, number and icon. A wrong letter in a frame becomes a wrong letter in the whole video.
6. **The more UI, the shorter and simpler the clip.** A lot of UI is split into several small clips (one screen or one state each), joined in the Video Editor.
7. **When in doubt, lay the real file on top.** Anything that must be read word for word and keeps failing in generation goes into the Video Editor as the original screenshot, logo or end card image.

## Screens: ask first, then work with what you get

**Always ask about the screens before planning a UI video**, in one message (with the other Step 1 questions):
- Which screens should be in the video, and how many? Please send a screenshot of each (a screen recording of the flow works too).
- In what order should they appear?
- What should happen on screen: **where to tap** (which button or element), what scrolls, what opens, what appears after the tap? For every action, a screenshot of the screen **after** it.
- Anything on the screens that must not be shown (personal data, unreleased features)?

**Work with exactly what the user gives. Never invent.**
- **One screenshot → one-screen video.** Build it on that screen alone: float, slow push-in, light sweep, button glow, card lift, the end card. A tap only as a press effect on the same screen; **no next screen, no new state, no new element** that isn't in the screenshot. Say once in the plan that more screenshots (with the after-state) would allow a tap-through demo; if the user says one screen is enough, do one screen, without pushing.
- **The user says "only one screen"** → one screen, done well.
- **Several screens** → help the user get the best result with all of them: order them as a story (the pain or the start → the action → the result), one clip per screen or state, a tap as the cause between two states (first + last frame), every frame checked.
- **An action without its after-screenshot** → ask for it; if there is none, show only the start state (the tap lands, nothing new appears) or cut away from the screen.

**Check the screenshot quality as soon as they arrive.** Look (when you can see them) or ask: is the resolution enough (ideally the short side about 1080 px or more), is it sharp, without heavy compression, cropped edges, personal data, notifications or a cluttered status bar?
- Not good enough → ask once: "Do you have sharper originals? A PNG export straight from the phone or from the design file (Figma) works best."
- No better ones → **improve the screenshot in Nano Banana Pro** before using it: an Image Generation node with the screenshot connected, same ratio, the highest resolution: "Upscale and sharpen this app screenshot. Keep it exactly as supplied: the same layout, every word, number, icon and color. Do not redesign, translate, add or remove anything; only remove blur, noise and compression artifacts." Then **check the improved version word by word against the original with the user**; it becomes the source only after that check. It never "fixes" content; anything unreadable in the original stays as it is or is asked for.

## Setting expectations: UI is hard for AI video

Say it once, in the plan, in plain words: **an app screen is one of the hardest things for AI video.** When the screen moves, small letters and numbers can drift or change for a moment. That's why the build is careful: clean sharp screenshots, checked frames, Seedance 2.0 frames for screen shots, small motion, short clips, and a check of every result. The aim is a **good result on the first or second run**; when a letter still drifts, only that piece is fixed (rerun with less motion, a Seedance 2.0 insert, or the exact screenshot laid on top), not the whole video. Never promise pixel-perfect UI in a moving shot; pixel-perfect is what layers in the Video Editor give.

## The fidelity ladder

Put every element on the lowest rung it can live on:

| Rung | How the element gets into the video | Exactness | Motion | Use for |
|---|---|---|---|---|
| **1. Layer** | the original file (screenshot, screen recording, logo, icon, end card, text card) as a **layer in the Video Editor** (position, size, duration; a recording also trimmed, zoomed or sped up) | pixel-perfect, no model touches it | none on a still layer; a recording keeps its own motion; the rest comes from the clip under it and from the cut | logo, CTA, offer, store badges, headlines, a screen recording, any screen that must be read word for word |
| **2. Frame** | the screenshot or a checked design frame as **first frame**, and a second exact state as **last frame** if the screen changes, on **Seedance 2.0** | the picture is kept; small drift possible | small: glow, pulse, float, slow push-in, a tap, a short slide | **the default for UI**: hero screens, UI inserts, state changes, the end card coming alive |
| **3. Reference** | the screenshot or phone image as a **reference** on Seedance 2.5 (or 2.0) | layout kept, small text can drift | free | the phone moment inside a person-led video on Seedance 2.5 (checked; fixed with a 2.0 frame insert if needed); screens that are small or supporting |
| **4. Prompt only** | the model draws it from text | none | free | only abstract brand motion: gradients, light, shapes, particles in brand colors. **Never** UI, text or a logo |

**Rule of thumb:** the more readable text an element carries, the less it moves and the lower its rung.
