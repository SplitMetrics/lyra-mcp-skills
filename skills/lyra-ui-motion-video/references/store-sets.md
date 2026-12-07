# Store screenshot sets and store requirements

## Store screenshot sets (App Store / Google Play)

Static images, not video: a set of store screenshots built around the app's real screens, plus variants to test. Same fidelity rules; here the screenshot is the product.

**Specs (check App Store Connect and Play Console before export; they change):**

| | App Store (iPhone) | Google Play (phone) |
|---|---|---|
| Size | 6.9" base: **1320 × 2868** or **1290 × 2796** px portrait (6.5": 1284 × 2778); exact pixels required | **9:16**, at least **1080 × 1920** for recommendation eligibility; any side 320 to 3840 px, long side ≤ 2× short side |
| Count | up to **10** per localization | **2 to 8** per device type (at least 4 for large-format eligibility) |
| Format | PNG (best for UI text) or JPEG, RGB, no transparency | JPEG or 24-bit PNG, no alpha |
| Content | must show the real in-app UI; device frames optional but must not misrepresent the UI; no "#1" / "best", no "Download now", no mention of other platforms, no URLs or QR codes | the real in-app experience; text ≤ 20% of the image, no small text; **no** "Best", "#1", "Top", "New", "Discount", "Sale", "Million downloads"; **no** "Download now", "Try now"; **no** store badges, device imagery or third-party logos; clean status bar |

**What a good set does:** the first 2 to 3 screenshots carry the main value (most visitors never scroll); one message per screenshot: one short caption (2 to 6 words, large, high contrast) + one UI focus; the set tells a story from the main benefit to supporting features; one consistent style (background, type, caption position); localized per market from localized app screenshots.

**How to build it in Lyra:**
1. Plan the set in a text node "Store set": per slot, the screenshot file, the caption word for word, the background, device or no device (Google Play: no device frame).
2. One Image Generation node per slot (Nano Banana Pro, the screenshot connected, the tallest ratio `list_node_configs` offers for the App Store, 9:16 for Google Play, the highest resolution): "Place the supplied app screen exactly as supplied, unchanged, [in a modern phone / as a flat screen with rounded corners] on a [brand background]. Caption at the top, exactly: '…'. No other text." The caption is the only text the image model writes; everything on the screen comes from the screenshot.
3. **Check every slot with the user**: the screen identical to the screenshot, the caption spelled right. Rerun what fails, naming the wrong text.
4. Exact pixel sizes: adapt with the Image Resize node (`lyra-image-resize`) where it gives the target ratio; for exact App Store pixels the final crop or canvas is set in a design tool by the user's designer. Say this up front.
5. Never use the Image Translation node on screenshots with UI: it would translate the interface. Other languages = the localized app's screenshots + the caption written in that language.

**Variants to test** (Apple Product Page Optimization, Google Play store listing experiments): change one thing per variant: the **first screenshot** (which screen leads) · the **caption angle** (outcome "Finish what matters" vs feature "Daily Top 3 planner") · the **style** (light vs dark, device vs flat screen) · the **order** of the set. Different ideas = different nodes; more takes of one idea = `count`.

## Store requirements

Store requirements (sizes, counts, content rules) change: check them in App Store Connect and Google Play Console before export.
