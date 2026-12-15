# Lyra UGC templates: picking and adapting

Each format profile names the templates that fit it (`references/formats/*.md`).

`list_templates` with tags ["UGC", "Talking Head"]; offer up to 3 that fit (title + one line why + preview link); always re-check the list. Picked → `get_template`, `use_template`, then adapt as in `../lyra-video-hooks/references/hook-templates.md`, plus for UGC:

- The video model becomes **Seedance 2.5**, references only, 720p by default (1080p on the user's choice), sound on (several templates use Kling 3.0 or Seedance 2.0 at other settings); say it once and follow the user's choice.
- Rewrite the script node with this skill's speech (problem first, the persona's words), replace every "[App Name]" and "[main benefit]".
- Replace the template's persona with a character card from the audience; remove "flawless skin", "Vogue editorial", "4K" style tags (UGC is phone-real).
- Remove on-screen text, stickers and "link in bio" from prompts; captions and the on-screen hook text go in the Video Editor.
- The template's ending is replaced by the standard end card (or native, by the quiz).
- The image and character nodes keep their prompts' idea; switch to Nano Banana Pro for finals unless the user wants the template's model.
