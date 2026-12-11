# The end card

Every ad ends by one standard. Don't build the ending from scratch each time.

## Where the end card comes from

1. **The client's own end card.** The Brand Kit field "End card / packshot", asked for at onboarding. Most apps already have one: if it exists, use it as is.
2. **No ready end card:** build it by the template below from the client's logo or app icon. Logo and icon are never generated, only official files.
3. **Not in the Brand Kit:** find them yourself before asking the user. The app icon and screenshots from the app's App Store and Google Play pages; the logo from the app's or company's official website (press kit, brand or media page). Upload the file by its link (`create_upload` with `{url}`), say in the plan where each asset came from, and let the user confirm it.
4. **Nothing official found:** ask for it before generation. Without a logo only on the user's explicit yes, written in the plan as a risk.

## Template

| Element | Rule |
|---|---|
| Background | The last frame of the video, blurred or darkened; a panel in the brand colours slides over it, not a hard cut to another background |
| Logo or app icon | Upper half of the frame, centred; the client's file only. An icon that already carries the name → no separate name line under it |
| Line | Closes the hook's pain. Priority: the offer from the kit → the USP or slogan from the kit → the line of this brand's earlier end cards (read them; one brand, one line) → 2–3 options to choose from in the quiz. Offer and price are never invented |
| "Download" | Its own line below the benefit line, not in one phrase with it |
| Arrow | Down, to the platform's native button (Install / Download) |
| Store badge | App Store and / or Google Play by the targeted platform; official badge files only, never generated |
| Safe zones | Nothing important in the bottom ~20% and the right ~15% of a 9:16 frame (TikTok / Reels UI) |
| Length and sound | 1.5–3 s; music or voice to the last frame; no black frame and no silence at the end. An ad without music still gets sound here: the clip's room tone carried on unlooped at its normal level, or a 2–3 s soft sting (a music node, priced in the plan). Measure the last 2 s: quieter than about −45 dB is a fail |
| Never | A flat card on a plain background with no last frame under it; "Free to download" said three times (once in the speech or CTA panel is enough); the same words on a panel and in the captions at once |

## Store badges

- **Where:** not in the Brand Kit → download the official artwork yourself: the App Store badge from Apple's marketing tools (developer.apple.com/app-store/marketing/guidelines), the Google Play badge from Google's badge generator (play.google.com/intl/en_us/badges). Pick the badge in the ad's language.
- **Apple:** one App Store badge per layout or video, in a subordinate position to the main message; never modified, angled or animated; when other store badges appear, the App Store badge comes first.
- **Google Play:** the same size as the other badges or larger; clear space around it equal to a quarter of its height; never recoloured or rearranged.
- Badges are never generated or redrawn: the official file, laid as a still layer in the Video Editor.
- **Lyra takes PNG, not SVG.** Apple's marketing tools offer the badge as PNG too; take the PNG (or convert the official SVG to PNG without changing it). Once uploaded, add it to the brand's library (`create_assets`) so the next ads reuse it, and look there first (`list_assets`).
- **No badge file at all:** the end card says "on the App Store" in text only when the user agreed in the plan; otherwise ask for the file before the render.

## Ending type: a choice in the quiz

- **End card** (default): as above.
- **Native:** the video ends on the person, to look like organic content (often in UGC). Then the CTA in the speech is required, and the app icon or name appears at least as a small panel in the last 2 s.
- **Both, for an A/B test:** one video, two endings in the edit. Free, because the generation is the same.

## Statics and carousels

The last card of a carousel is an end card by the same template. In a static for the Meta feed, no button is drawn (Meta has its own CTA button): a small logo or icon instead.
