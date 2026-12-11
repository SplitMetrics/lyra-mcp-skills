# What to look for in the frames

## Step 5. What to look for in the frames

Look only at what is in the frame; compare with the script, the screenshots and the planned text, not with taste.

**Faces**
- the same person in every scene (face shape, hair, age, skin tone) · eyes aligned and alive, looking where the shot says · teeth and mouth natural, not melted · skin real, not waxy · no extra or half faces in the background.

**Hands and fingers**
- five fingers on each visible hand · no merged, extra or missing fingers · the hand touches what it holds (no floating phone or mug) · one phone in one hand, held the way a person holds it (POV inserts: her own hand from the bottom of the frame, nobody opposite).
- **Every frame with a hand and a phone, at full size, one by one.** Ask how the phone is physically held: which side of the hand faces the camera, where the thumb and the fingers are. A thumb on the screen with the back of the hand towards the camera, or fingers on the front of a screen that faces the viewer, is a blocker even when the fingers count is right. "Hands look clean" is written only after this check.

**Phone screen and logo**
- screen text word by word against the user's screenshot or screen recording: app name, headings, buttons, numbers · no invented screens or UI that changes between frames of the same shot · the insert is the bare app screen, not a store promo frame with its headline and background · what the screen shows fits the story (the same plant, product or name as the hero) · the logo and icon exactly as uploaded: shape, colors, letters, not warped or redrawn · a store badge only as the official file.

**Captions**
- never over a face or the mouth (house default under the faces, ~75% of the height; `lyra-video-editor`) · size 80 on 1080×1920, max 2 lines · first word visible at frame 0 · words against the script: the app name, names, numbers, punctuation and ellipses · inside the platform's safe zone.

**Text on images and on screen**
- every letter and number as planned, the app name exactly · no warped, melted or mirrored letters, no gibberish in the background (signs, books, packaging) · nothing extra the plan didn't have · text inside the safe zone, readable at phone size · no fake system buttons (a play button, a close cross, a fake notification or pop-up): platforms reject ads with them; a store-style install button on the end card is fine.

**Safe zones on 9:16 (1080×1920)** for the hook text, the headline, the CTA, the logo and the end card (captions follow the house place in `lyra-video-editor`, not these):
- Reels and Stories (Meta): keep the top ~14% (~270 px) and the sides ~6% (~65 px) clear; the bottom ~35% (~670 px) on Reels, ~14% on Stories.
- TikTok: keep ~130 px top, ~485 px bottom, ~45 px left and ~140 px right clear (the right side holds the like and share buttons).
- These figures change; when in doubt, use the overlay in the Video Editor or the platform's own template.

**Motion: nothing freezes**
- Measure it, don't guess from stills: draw the video every 0.25 s into a small canvas (e.g. 160×284) and take the mean pixel difference between neighbouring frames. A run of 1 s or more with almost no difference (the person, a hand or the whole frame stopped) outside the end card is a freeze: report its timecode as **noticeable**, with the fix: cut it in the edit (free) or make the clip again with an action to its last second.
- Typical places: the last seconds of a clip after the spoken line ends; a hand that stops in the air; a phone insert that holds one screen with no motion at all.

**Cuts and the edit**
- no black or empty frame · no jump of person, outfit, accessories (jewellery, glasses, a bag), props, light or place where the script has one continuous scene · the CTA said or shown before the end card · the end card complete by the template (`lyra-ad-standard`), 1.5 to 3 s, the official logo and badge, the real offer from the Brand Kit, no drawn install button.

**Severity**, for every problem found:
- **Blocker:** an ad shouldn't run with it (six fingers in a close-up, a wrong app name, a warped logo, captions over the mouth, a wrong price, the voice cut off).
- **Visible:** a viewer may notice (a face drifts between two cuts, bracelets vanish after a cut, a background sign with gibberish, music close to the voice).
- **Minor:** only on a paused frame (a blurry finger in a fast move at the edge).

Unsure whether it is a defect → report it as "please look at 0:07", not as a problem and not as fine.
