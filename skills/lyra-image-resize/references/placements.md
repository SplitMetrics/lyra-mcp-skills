# Placements: which ratio, which safe zone

## Placements: which ratio, which safe zone

Plan by **placement**, not by ratio: the placement decides the ratio, the pixel size and the safe zone. Specs change: check the platform's current guide before export. Numbers below are directional (Oct 2026).

| Placement | Ratio in Lyra | Export size | Keep key content | Layout note |
|---|---|---|---|---|
| **Meta Feed** (Facebook, Instagram) | **4:5** | 1080×1350 (or 1440×1800) | the full frame is safe; ~5% margins | the master for most statics |
| Meta Feed, square | **1:1** | 1080×1080 | center-weighted, ~5% margins | balanced on all sides |
| **Meta Stories** | **9:16** | 1080×1920 (or 1440×2560) | below the top ~14–15%, above the bottom ~20% | the node's center 65% |
| **Meta Reels** | **9:16** | 1080×1920 (or 1440×2560) | below the top ~14%; headline and hero above the bottom ~20%; **CTA and any small text above the bottom ~30–35%** (the caption overlay grows); ~6% clear on each side | one 9:16 can serve Stories and Reels when it follows the Reels zones |
| Meta link ad, right column, Audience Network | **1.91:1** (not in Lyra) | 1200×628 | build **16:9** and keep the top and bottom ~4% free of key content: the crop from 16:9 to 1.91:1 removes ~7% of the height | the product and headline first, the CTA visible |
| **TikTok** In-Feed | **9:16** | 1080×1920 | below the top ~8–10%, above the bottom ~20–25%, clear of the right ~12% (the action buttons) | check TikTok's safe-zone overlay files |
| **Google App campaigns** (and Demand Gen) | **1:1**, **4:5**, **1.91:1** (via 16:9) | 1200×1200 · 1200×1500 · 1200×628 | Google may crop or assemble the asset: keep text minimal and inside the central area | give all three; a text-free version helps where text gets cropped |
| Pinterest | **2:3** | 1000×1500 | the full frame, ~5% margins | like 4:5 with more height |
| Display banner 300×250 | **5:4** (nearest to 6:5) | 300×250 | ~5% margins | designer trims to the exact pixels |
| Display banner 728×90 | **8:1** | 728×90 | everything readable at 90 px height | Extreme strip rules |
| Mobile banner 320×50 | **8:1** (nearest to 6.4:1) or **4:1** | 320×50 | hero + 2–4 words + CTA only | Extreme strip rules; often a designer job |
| Skyscraper 160×600 | **1:4** | 160×600 | stacked, the CTA at the bottom | Extreme strip rules |
| App Store / Google Play screenshots | exact pixels (1290×2796, 1080×1920) | per store | per store rules | `lyra-ui-motion-video`, Store screenshot sets |

**The default full Meta set** from a 4:5 master: **9:16** (Stories and Reels) + **1:1**; from a 9:16 master: **4:5** + **1:1**. Add **1.91:1** only when link ads, Audience Network or Google run the ad.

**Pixels.** Lyra gives a ratio and a resolution class (1K / 2K / 4K), not exact pixels. 2K comfortably covers 1080-wide exports; the user's designer or the export step scales to the platform's size. Say once that exact pixel sizes are set at export.
