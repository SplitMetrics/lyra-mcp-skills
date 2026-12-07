# Steps 4 to 6: approve, fill it into Lyra, the starter workflow, report, updating a kit

## Step 4. Approve

Send the user, in one message:
1. The full Brand Description as it will be pasted (in the kit's language).
2. The palette (hex, role), the logo and asset files that will be uploaded.
3. **Open questions:** each hypothesis to confirm, each gap that matters, in one short list.
4. The plan for Step 5 and 6 in two lines.

Nothing is filled into Lyra before the user's yes, unless the user said "just do it": then fill it, and still list the hypotheses and gaps in the report.

## Step 5. Fill it into Lyra

**Lyra facts (Oct 2026).** The Lyra MCP tools can **list** brand kits (`list_brand_kits`: uuid, name, description, website, logo URL, palette), **assign** one to a workflow (`assign_brand_kit`, replaces any assigned one, on the workflow's main variation) and **unassign** it. They can't create or edit a kit yet. Check the tool list at the start of every build: when a create or update brand kit tool appears, it is Route 1 and this paragraph is out of date.

Pick the route by what the session can do:

| Route | When | How |
|---|---|---|
| **1. MCP tool** | a create / update brand kit tool is in the Lyra tools | create the kit with name, website, description, palette; upload the logo and assets as the tool asks; then check |
| **2. Browser** | Claude can drive a browser where the user is signed in to Lyra | fill the Brand Kit page (below) |
| **3. User pastes** | neither | give the user copy-ready blocks per field and short steps; the user fills and says "done"; then check |

**Route 2, the Brand Kit page** (app.lyra.splitmetrics.com → sidebar **Brand Kits**):
1. **Update, don't duplicate.** `list_brand_kits` with `search` = the brand name first. A kit exists → open it and edit, after the user's yes.
2. **Create brand kit** (top right) creates the kit **at once**, named after the workspace, and opens it; the page **autosaves** ("Saved" top right), there is no Save button. Click it **once**; a second click makes a second empty kit.
3. **Brand Name:** replace the default name first. **Website:** the site or store link.
4. **Brand Description** is a rich text editor (TipTap with a Markdown extension), not a plain textarea: form-fill tools fail on it, and typing Markdown character by character leaves literal asterisks. Set it in one go from the page: `document.querySelector('.tiptap').editor.commands.setContent(md, {contentType: 'markdown', emitUpdate: true})` with the approved Markdown as a template string (check it has no backticks or `${`), then click outside the editor, wait for "Saved", and read it back with `list_brand_kits`: Lyra stores it as Markdown (bold headings come back as `**Heading**`). No script access → paste the text by hand from the copy-ready block.
5. **Color Palette:** **Add color** adds a swatch at #000000 → select the hex text field (triple click), type the hex, Tab → click **Label**, type the role, Tab. Add all swatches first, then fill them in order. **Presets** offers ready palettes: not for real brands.
6. **Main logo** (one image), **Logo variations** (several images) and **Brand Assets** (any files, several) are file inputs: with a browser file-upload tool, upload straight into each input (no click on the box: that opens the system file picker). Brand Assets takes the brand book PDF, the brand sheet, screenshots, product photos, mascot sheets. Without such a tool, tell the user exactly which file goes in which box and wait.
7. Never delete a kit or a file in it; if something was created by mistake, tell the user which one and let them delete it (or reuse an empty kit created by mistake for this brand).

**Route 3, copy-ready blocks:** one block per field, in the order of the page (Brand Name · Website · Brand Description · colors as "hex · label" lines · which file goes to Main logo, Logo variations, Brand Assets), plus: "Lyra → Brand Kits → Create brand kit (once, it saves itself) → rename it → paste each block → Add color per line → upload the files". Ask the user to say "done" and the kit's name.

**Check (every route):** `list_brand_kits` with `search` = the name → the uuid; the name exact, the description complete (start and end match), the palette hex codes and labels, the logo URL present. A difference → fix it (Route 2) or tell the user exactly what to fix (Route 3).

## Step 6. The starter workflow

The first workflow is a ready canvas for every next skill. It generates nothing and spends no credits.

1. `create_workflow` titled "{Brand} · Start".
2. `assign_brand_kit` with the kit's uuid. Check the result shows the `brand_kit_uuid`.
3. **Assets on the canvas:** `list_uploads` first (the user may have uploaded them); otherwise `create_upload` (a public link, or the file posted with the upload descriptor), `complete_upload` with the returned file id, then `attach_upload` for each. Lyra media links (the kit's logo URL) don't work as `{url}` sources: they need a sign-in. If the shell can't reach the upload host (a proxy refuses it) but Claude drives a browser signed in to Lyra, post the file from the Lyra page itself: `fetch` the file (a Lyra media URL of the kit's logo or asset works there), build the FormData with every field of the descriptor, POST it with the descriptor's Authorization header, then `complete_upload`. No way to send it → `open_upload_widget`, or ask the user to drop the files on the canvas. Label each node: "Logo", "Logo · white", "App icon", "Screenshot 1 · {screen name}", "Product photo", "Past ad · {name}". Screenshots, logo and icon are what the image and video skills connect as references.
4. **Notes** (`create_user_text_node`, notes for the user and the next skills; they feed nothing yet):
   - **"App card"**: the one-paragraph card every skill keeps (format in `references/using-a-kit.md`).
   - **"Pain map"**: per segment: pains in their words, desires, objections, the moment where the pain shows up, the feature that answers it; marked (hypothesis) where not confirmed.
   - **"Open questions"**: gaps and hypotheses still waiting for the user, if any.
5. `create_frame_node` around the assets: "STEP 1 · Brand assets — your logo, icon, screenshots and end card" (pink); around the notes: "NOTES · Brand Kit notes" (slate). STEP notes, colors and placement follow `lyra-workflow-layout`.
6. `get_workflow` to check: the kit assigned, every node present and labelled.
7. If the user has the workflow open in a browser while it's being edited through the tools, the canvas may not refresh: ask them to reload it, or reopen it for them when you drive the browser.

**Then offer the first ads** (no build without a yes): 3 to 4 ideas, one line each, each tied to a segment and a pain from the pain map and to the skill that would build it, one recommended:
- "UGC, {segment}, {pain moment} → `lyra-ugc-video`"
- "4 hooks on {pain} → `lyra-video-hooks`"
- "A static, {layout} on {feature} → `lyra-static-image-generation`"
- "Animate the {screen} screen → `lyra-ui-motion-video`"
- "A 90 s story, {hero} → `lyra-short-drama`"
- "Copy a competitor's ad you like → `lyra-copy-competitor-ad` / `-static`"

## Report

One short message: the kit's name and what it holds (segments, features, claims status, colors), the route used and anything the user still has to do (files to upload, a stray kit to delete), the starter workflow's name and what's on it, the open questions, and the first ad ideas.

## Updating a kit

"Update the brand kit", new materials, a new market, a rebrand: `list_brand_kits` → read the current kit → show a short diff (what is added, changed, removed, with the source) → the user's yes → fill it in (Step 5 route) → check. A rebrand or a new market with different claims or offers → ask whether to edit this kit or make a new one; workflows already assigned keep the old kit until reassigned.
