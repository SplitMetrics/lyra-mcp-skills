# Statics: concept, layout, text, realism, styles
## Description
Creates static ads and images for mobile app paid ads in Lyra, SplitMetrics' node-based creative canvas, leaving a generated, reusable workflow on the canvas.
Use when the user asks for "a static ad", "an image ad / banner", "statics to test", "a carousel", "a realistic photo of…", "a persona / character image", "a product or phone shot", "an illustration in our style", or hands over a layout, a sketch or a reference image.
Works from a Lyra brand kit or app details in chat, app screenshots, logo and icon, product photos, a reference static (through `lyra-copy-competitor-static`), or an existing workflow.
Not for: other sizes or languages of a finished image (`lyra-image-resize` and `lyra-image-translation`, rules from `references/sizes-and-languages.md`) · App Store / Google Play screenshot sets and video end cards (`lyra-ui-motion-video`) · copying a competitor's static (`lyra-copy-competitor-static`, which builds on this skill) · the same image for another audience (`lyra-audience-variations`) · video (`lyra-video-ad-generation`).

## Quality bar
Reads in half a second at phone size (one focal point, one promise, a short headline), stops the scroll because it looks native and specific, shows only real app features and the user's real screens, every letter and number exactly right, one CTA, on brand, and no AI look: when the brief asks for a photo, it looks **taken by a camera, not generated**.

## Inputs and defaults
**Required (ask if missing):** the app (brand kit or app card) · the idea or the angle, if the user has one · app screenshots, if the ad shows the app · the logo file, if the ad shows the logo.
**Defaults (don't ask; state them in the plan):** Meta (Facebook / Instagram) · **4:5** master for Feed (9:16 when the user says Stories / Reels; 1:1 when asked) · other ratios as a follow-up, **recomposed, not cropped** · English · **photo-real** style unless the brand or the brief says otherwise · **Nano Banana Pro** for every final (`google/nano-banana-pro`) · **2K** (4K when the image carries small text, a UI screen to read, or a close-up face) · count 1 (2 for the hero or the persona when the user wants a choice) · one CTA · headline 2–8 words · text on ≤ ~20% of the canvas.
**In the plan, always say which model and resolution you recommend and why, and ask whether the user prefers another.**
**Run:** everything after the one yes, in stage order (Step 6).

## Image types: what we make

| Type | What it is | Default build |
|---|---|---|
| **Static ad** (the main job) | one finished ad: visual + headline + CTA (+ logo, UI) | one Pro node, the whole layout in the prompt, references connected |
| **Carousel** | 2–10 cards that read as one story, card 1 carries the hook | one Pro node per card, the same anchors in every prompt; persona / style reference shared |
| **Persona / character** | a person (or mascot) reused across ads, a carousel or a later video | Pro, front-facing or three-quarter, the pain place; two different personas A and B to choose from, never count 2 (`persona.md`) |
| **Product or phone shot** | the user's screenshot on a phone in a hand or on a backdrop; the app icon; a physical product from the user's photos | Pro with the screenshot / photo connected, fidelity line (`app-ui.md`) |
| **Scene / background plate** | a place or backdrop with a clean zone, no text, for the user's designer or for other images | Pro, "clean empty area for text in the upper third" |
| **Keyframe for video** | the first (or last) frame of a clip | built here for realism, at the video's ratio; its role follows the video skill |
| **Illustration / mascot / 3D** | a non-photo style: vector, hand-drawn, watercolor, kawaii, clay 3D | Pro (style described fully) or the style model of `models.md`; the brand's own mascot only |
| **Typographic / text card** | type is the hero: a question, a statement, a list, a quote from a real review | Pro, every line in quotes with its style; Ideogram 3.0 as an alternative to test |
| **Cutout / sticker / icon-like element** | an object on a transparent background for a designer | GPT Image 2 with `background: transparent` (only 1:1, 3:2, 2:3) |
| **Edit of an existing image** | change one element, swap the person, change the light, remove a thing | Pro with the image connected, "change only…" (`edits.md`, edit pattern) |

## Concept and layout

A static has no time: the concept and the layout must be clear in one look. Every concept is written as a **concept card** before any prompt:

> **C1 · Pain POV · 4:5** (fictional budgeting app Coinly). We believe students whose money is gone by the 20th will start a trial because they want to reach payday without dreading their balance, told through a relatable day-20 phone photo where the daily check-in works. **Visual:** Mia, 21, sitting cross-legged on her bed in the evening next to an instant-noodle cup, holding the phone toward us with the real check-in screen. **Layout (top → bottom):** top 22%: headline "Day 20. Money's gone." white bold sans, left-aligned · middle 60%: Mia and the phone, screen large and front-facing · bottom 18%: CTA line "Try it this week →" in lime #C6F432, the app icon bottom-right small, no drawn button. **Style:** UGC phone photo, lamp light, deep focus. **Palette:** deep green #0F3D2E evening, warm lamp, lime CTA. **Text total:** 8 words.

**What makes a static concept work:**
- **One promise, one focal point.** One pain or one benefit, one hero (a face, a phone, a result, a big line). A second idea is a second ad.
- **The hook is the picture plus the headline.** They say one idea together (the tired face + "Day 20. Money's gone."). A picture and a headline that say different things fight; pick one.
- **Specific beats generic.** An exact moment, an exact object, the audience's own words. Stock-photo lifestyle reads as an ad and gets scrolled.
- **Native beats designed.** For cold traffic, a believable phone photo, an in-app proof shot or an apparent post usually beats a glossy billboard layout. Polished brand design is for premium or warm audiences.
- **Show the app only from real screens.** One key screen, large and readable, or no screen at all.
- **CTA names the action** ("Try it tonight", "Start free"), one per ad.
- **Hypothesis is a whole concept**, not one cosmetic change (Lyra's Creative Brief rule): "before/after + 7-day trial addresses doubt", not "a green button". Every concept connects to a testable idea and says **why** it should work: the user is trying to learn what works and why (System Preamble).

**Layout map rules** (written for every concept, copied into the prompt):
- Zones from top to bottom (and left to right), each with what's in it, roughly what share of the frame it takes, and its exact text.
- One reading order: the eye goes 1 → 2 → 3 (usually visual or headline → proof → CTA).
- Text in clean zones with enough contrast (sky, wall, a solid band, a darkened area), never over faces, hands or the screen.
- Safe zones: 9:16 keeps the top ~14% and bottom ~20% free of key content (platform UI); 4:5 and 1:1 keep ~5% margins. The hero sits in the central 65%.
- **Logo or icon and the CTA** (`lyra-ad-standard`: in a single static, hook, product and CTA sit in one frame). The official logo or app icon small (about 8–12% of the height), in a corner, never the hero. **For the Meta feed no button is drawn** (Meta shows its own): the CTA is a short line ("Try it tonight →"). A drawn button only for a placement without a platform button (a web banner) or on request.

The **layout library** (`layouts.md`) has the formats that work for apps, each with zones and a build note. The concept picks one and adapts it.

## On-image text

Unlike video, a static carries its text in the image, and Nano Banana Pro renders text well when it is told exactly.
- Every text block in **quotes**, with its zone, size feel (huge / large / small), weight, case, color (hex or name) and alignment: `headline at the top, left-aligned: "Day 20. Money's gone." in a heavy white sans-serif, very large`.
- **Few words:** headline 2–8 words, subline ≤ 10, CTA 1–4. Up to 3 text blocks per ad. Text on ≤ ~20% of the canvas (Meta no longer rejects more, but text-heavy statics deliver worse).
- Say what text is **not** there: "The only text in the image is: …". Otherwise the model adds signs, labels and fake brand names.
- Another language: the prompt in English, the text in quotes in that language, written by you (not machine-translated word for word).
- Numbers, prices, ratings, offers: only from the Brand Kit or the user.
- **Check every letter with the user** after the run. One wrong letter → rerun naming the right spelling ("the CTA reads exactly 'Try it tonight'"). Two failed reruns → generate the image with that zone left clean and tell the user to set the text in their design tool (Figma), or move the text to a typography-led model (`models.md`).
- Fonts: describe the style ("heavy geometric sans-serif", "handwritten marker"); the brand font name helps when the Brand Kit has one, but exact font matching isn't guaranteed: say so once if the user expects pixel-exact brand type.

## Realism (Nano Banana Pro)

**Nano Banana Pro is our model for the most realistic images.** Every photo-real final (people, rooms, hands, phones, products) is made on Pro at 2K or 4K. Drafts on Nano Banana 2 or Nano Banana are fine for direction, but realism and text are judged only on Pro.

**Realism is coherence, not detail.** Light explains form, materials react to light, the pose obeys anatomy, the camera matches the distance and the composition. "Photorealistic", "ultra realistic", "8K" only state intent; describe the **observable signs of a photograph** instead. When everything serves one scene, the image starts to feel like a real frame.

**Decide first: what camera "took" this photo?** Two families, never mixed:
- **Phone-real (UGC, native, most app ads):** "shot on a 24mm smartphone camera", deep focus with a sharp, readable background, the light that is really there (lamp, window, phone screen, car daylight), slight noise in low light, casual off-center framing, no grading. Portrait bokeh reads as a camera ad, not a phone.
- **Camera-real (lifestyle, editorial, product, campaign):** a lens and its perspective (35mm environmental, 50mm natural, 85mm portrait, macro for detail), controlled depth of field with a reason, one main light with a named source, restrained grading, subtle grain.

**The formula** (in this order): scene and action → appearance and styling → location → composition → camera → light → materials → color and finish → mood → targeted exclusions.

**What makes it real (short):**
- **Skin:** natural tone variation, fine pores, soft texture, natural creases, real asymmetry, live expression; makeup named separately (bare skin, sheer, editorial). Highlights on raised areas, shadows in hollows, no lacquer. Never "flawless", "perfect", "porcelain", "glowing".
- **Light:** one main source with a direction and a reason ("soft overcast daylight from a window at camera left"); shadows and reflections on clothes and background follow it; contact shadows under chin, feet, objects and folds. Don't mix sources without saying where each comes from.
- **Optics:** the lens fits the distance (no wide lens for a close portrait); shallow depth only on purpose; natural focus falloff, natural bokeh, mild optical imperfection.
- **Materials:** name the substance and how it behaves: silk (long soft highlights), cotton (matte, visible weave, creases), leather (uneven sheen, bends), metal (clean reflections), glass (thickness, refraction, edge highlights), concrete and stone (pores, wear, color variation). Pick 2–4 materials that will be visible.
- **Physics:** one phase of one action ("mid-stride, weight shifting onto the front foot, the coat hem swinging"); hair, fabric and objects obey the same movement; a hand visibly touches what it holds.
- **Places:** lived-in, 2–3 specific details that tell the story; never a showroom or an empty minimalist room (unless that is the concept).
- **Edges of the frame:** no randomly cut hands, feet or objects; the crop looks chosen.

**Exclusions:** the Lyra image node has no negative field, so describe the wanted state first ("natural skin texture, subtle pores" rather than only "no plastic skin"), then one short, scene-specific "Avoid …" line at the end. Only the risks of this scene, not the whole list.

The full realism toolkit (skin, light setups, lens table, materials, phrase bank, fixes table, worked prompts, checklist): `realism.md`.

## Styles

The style comes from the brief and the Brand Kit, not from habit. Choose **one leading style + at most one supporting influence**, and describe it in words (if you name an artist or a director, also describe the look; the model needs the description, and the name can be refused). Full table with cues and risks: `styles.md`.

| Family | Styles | Default model |
|---|---|---|
| **Photo-real** | UGC phone photo · lifestyle candid · documentary / street · studio product · commercial lifestyle · editorial / fashion · cinematic still · analog film | Nano Banana Pro |
| **Designed** | in-app proof shot · typographic · collage / mixed media · infographic / data · apparent screenshot / native post · retro (Y2K, office-core, 90s print) | Nano Banana Pro (Ideogram 3.0 to test for type-led) |
| **Illustrated** | flat vector · hand-drawn / doodle · watercolor · kawaii · comic / anime-inspired (original characters) · clay / soft 3D · 3D render | Nano Banana Pro; Flux 2 / Wan 2.7 Pro as alternatives to test |
| **Surreal / metaphor** | minimal surrealism · hyperbole (giant notification, tiny person in an inbox) · impossible scale | Nano Banana Pro, photo-real execution |
