# Consistency between scenes (Reference E)

- **Anchors** defined once and repeated word for word in every prompt: character (age, face, hair, skin, outfit, accessories), environment (place, time of day, light direction and color), style (palette from the Brand Kit, grading, look, lens), product/phone (device, case, screen from the screenshot).
- Per scene: **source scene** (earliest that set the element) · **must match** · **allowed to change**.
- One image model for all keyframes, **one video model for the whole ad**, one ratio and resolution.
- **Character first, connected everywhere:** the character image is generated in stage 1 and **connected at build time as a reference to every image and video node that shows the person**, so the graph stays consistent even with "run all". A choice of character is two different characters, A and B (next point). A text brief alone never makes images consistent. Two characters for an A/B test: one script, two character images, two videos.
- **Two different characters to choose from, never count 2:** `../lyra-workflow-steps/references/two-people.md` (how different, connections, switching).
- **By model:** Seedance 2.5 references (roles per [ImageN]); Seedance 2.0 frame for exactness / UI, reference for looser.
- Frames pin to the **selected** result; reconnect after regenerating a keyframe.
- **Hand-off:** write each clip's end state; the next scene starts from it; keep motion direction across cuts; match cuts, whip pans and cuts on action hide small differences.
- **Style lock:** the style anchor (look, medium, palette, light, lens) is one block, written once and pasted word for word into every image and video prompt. A style change is a change of that block in every node that shows the style, never in one scene; after it, rerun and check every scene (evals on the frames before the clips), because a fix in one scene that leaves the next on the old look, or a 2D scene inside a 3D film, is a fail. A new look to compare (2D vs 3D) goes into a variation, not onto the same canvas.
- **When it breaks:** strengthen the reference and move the anchor earlier, shorten the prompt, reduce motion; a reference leaking light or framing → state its job or drop it; two failed tries → simplify the scene in the script.
