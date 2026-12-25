# Intake, the concept, the style library

## Step 1 additions: assets and fidelity map

1. **Brand Kit** as in `lyra-brand-kit`, plus what UI work needs most: brand colors (hex), positioning, the offer and CTA, store links, the real store rating if one may be shown, must include / must exclude, forbidden claims.
2. **Ask for the assets in one message** (screenshots only), together with the screen questions above (which screens, order, where to tap, what appears after):
   - **2 to 5 clean screenshots** of the key screens, current version, full resolution (PNG).
   - For a state change (button pressed, toggle, result appears): **two screenshots, before and after**.
   - For other markets: **screenshots of the localized app**, one set per language (UI is never machine-translated).
   - **Logo** (transparent PNG), **app icon**, the **end card** if they have one, the brand font name.
   - **Official store badges** ("Download on the App Store", "Get it on Google Play") as files, if the end card uses them; never generated.
3. **Fidelity map** (a user text node "Fidelity map"): for every element, one line: element · source file · rung · model · allowed motion · the exact texts on it. Example:
   > Hero screen "Today · Top 3" · screenshot 2 · frame · seedance-2.0 · float + slow push-in · texts: "Today", "Top 3", "Plan my day"
   > Button "Start" pressed · screenshots 2 → 3 · first + last frame · seedance-2.0 · one tap · texts: "Start" → "Breathing", "5:00"
   > End card · end-card.png (the client's, from the Brand Kit) · frame, then layer · seedance-2.0 · icon bounce · texts: "Tasko", "Finish what matters", "Download"
   > Logo · logo.png · layer · none
4. **Defaults (state, don't ask):** Reels / TikTok · 9:16 · **length suggested from the idea and asked** (`../../lyra-video-ad-generation/references/video-steps.md`, quiz) · English · no person on camera unless the concept needs one · voiceover on, or music-led with captions added in the Video Editor · music on, instrumental · **Seedance 2.0 with frames, 720p** (1080p on the user's choice), sound on · Nano Banana Pro for every design frame, 9:16, 2K · clips 4 to 6 s joined in the Video Editor · on-screen text on frame 1 is a second hook of 8 to 14 words, not a caption of the VO · the CTA said in the VO or shown as editor text before the end card · **the standard end card** 1.5 to 3 s at the end, sound to the last frame (a native ending only when the quiz picks it).

**Recommended first run:** A. Design frames (every frame the clips start or end on, the phone shots and the end card; cheap, and they decide whether the UI is right).

## Step 2 addition: the concept

Per video: **product moment** (one screen or result) · **style** (style library) · **look** (light / dark, palette, depth) · **shot list** with timing, each shot's element, rung, model and motion · **text plan** (every headline, caption and CTA line word for word, all marked "Video Editor") · **audio** (VO words counted, or music-led) · **end card** (iOS, Android or both).

> C1 · floating hero phone · Tasko (fictional planner app) · off-white, cobalt glow, 2.5D · 0 to 2 s: the phone already drifting up into frame, screen "Today · Top 3" (frame, 2.0) · 2 to 6 s: slow push-in, a finger taps "Plan my day", the screen switches to "3 of 3 planned" (first + last frame, 2.0) · 6 to 9 s: the Top 3 card lifts slightly off the screen (frame, 2.0) · 9 to 12 s: brand motion background, three lines land one by one in the Video Editor: "Top 3 only", "No ads", "Works offline" · 11 to 12.5 s: the CTA "Plan tomorrow in a minute" in the VO and as editor text · 12.5 to 15 s: the standard end card, icon bounce, "Finish what matters", "Download", arrow down (frame, 2.0; badge as a layer), music to the last frame · VO 30 words · music: bright electronic, 110 BPM, hit on the tap.

The first frame is already moving and reads as a thumbnail. For a test with several openings, take hooks from `lyra-video-hooks`.

---

## Style library

A reference, not a menu. Combine and adapt.

| Style | What it looks like | Good for | Build note |
|---|---|---|---|
| **Floating hero phone** (default) | a phone with the real screen in a clean brand-colored space, slow push-in, light sweep on the glass | any app with one strong screen | design frame → Seedance 2.0 first frame, 5 s, micro-motion |
| **Hand or robotic hand showcase** | a hand holds the phone to camera, only micro-movements, the screen stays front-facing | premium, tech | Lyra template "Robotic Hand Showcase"; the hand barely moves |
| **Tap-through micro-demo** | a finger taps one button, the screen changes to the result | the core action | screenshot A and B as first + last frame; one tap; 4 to 5 s |
| **Card stack / fan-out** | several screens as floating cards in depth, sliding in one after another | several features at a glance, one per card | one clip per card (frames), or cards as layers over a brand motion background |
| **UI pop-out** | one element (a card, a chart, a badge) lifts out of the screen toward camera | the "aha" result | first frame flat, last frame with the element lifted; small distance; its text checked |
| **Kinetic type + UI** | short bold headlines land between screens or beside the phone | a big idea, sound-off viewing | headlines in the Video Editor; screens as frame clips; one line at a time |
| **Brand motion background** | gradients, waves, shapes, particles in brand colors behind layered UI and logo | end cards, transitions, budget builds | the only prompt-only clip; no text, no logo; everything readable laid on top |
| **Screen to world** | the UI expands from the phone onto a billboard, a wall, a sky screen | launches, scale | the screenshot placed into the scene with Nano Banana Pro ("replace the image on the billboard with the second reference image"); Lyra template "Global Billboard Swipe" |
| **Person + phone moment** | a realistic person uses the phone, the screen is the hero for a moment | when a human reaction sells it | `lyra-ugc-video` for the person; the phone shot and UI insert by this skill |
| **End card** | the closing 1.5 to 3 s by the standard template: logo or icon, line, "Download", arrow, store badge | **the end of almost every app ad** | `references/phone-shot-and-end-card.md` |

**Lyra templates that fit** (re-check `list_templates`; search by title): **Robotic Hand Showcase** · **Phone Screen Reveal** · **Global Billboard Swipe** · **Billboard App Reveal** · **Swipe Away the Chaos**. When adapting: keep 720p by default, 1080p on the user's choice (some run at 720p), switch UI clips to Seedance 2.0 with frames, replace the template's uploads with the user's screenshots and logo, remove stacks like "8K, hyper-detailed", keep the fidelity lines.
