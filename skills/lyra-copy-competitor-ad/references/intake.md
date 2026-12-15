# Intake: the reference and the request

## Step 1 additions: the reference and the request

1. **The reference video.** Ask for it if missing. Accepted sources:
   - a video file in the chat or a public direct link to the file → `create_upload` ({url} for a link) → `attach_upload` into the workflow. Lyra takes MP4, WebM, MOV up to 200 MB, 1 minute and 4K;
   - a Meta Ad Library, TikTok or Instagram page link: usually a web page, not a file, so it can't be fetched. Ask the user to download the video and send the file, or upload it in Lyra (`open_upload_widget`). Don't retry the page link;
   - a **static ad** (one image or carousel cards) → hand over to `lyra-copy-competitor-static`;
   - several references for one idea: one teardown per reference, then say what they share (the shared part is the mechanism).
   Check `list_uploads` first: the user may have uploaded it already.
2. **Why this ad.** Ask in the same message, one line each, all optional: what do you like in it (the hook, the format, the pacing, the humour)? How long has it been running, and is it a known winner? Whose ad is it (the competitor's app, so we keep their name out of everything)? The ad copy, if they have it (title, caption, body, description from Meta Ad Library): it helps the analysis fill gaps. The mode question comes later, in Step 1c, once Claude knows the reference and the Brand Kit.
3. **The request.** What the user wants changed or kept ("same but for students", "in Portuguese", "30 s instead of 15", "our mascot instead of a person"). The user's request wins over the reference.

**Defaults (state, don't ask):** mode recommended by Claude, user picks · same length, ratio and platform as the reference (9:16, Reels / TikTok if unclear) · English, or the language the user asks for · models as the base skill (Seedance 2.5 for people, Seedance 2.0 for stylized or UI-led, 720p by default (1080p on the user's choice), sound on) · Nano Banana Pro for every image · no video reference connected to generation (`references/build.md` → Video reference) · the standard end card (1.5 to 3 s with sound), a native ending only when the user picks it in Step 1c · CTA inside the video, before the end card · competitor's name only inside the "Reference teardown" note.

**Recommended first run:** A. Images first (character and keyframes), as in the base skill. The analysis itself runs before the plan.
