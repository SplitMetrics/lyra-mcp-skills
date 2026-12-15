# Errors (Reference I)
| Problem | Fix |
|---|---|
| `validation_error` on a node | update_node with values from list_node_configs (ratio and resolution differ by model) |
| Ratio not available on the model | Pick a listed ratio or a model that has it (GPT Image 2: only 1:1, 3:2, 2:3; Nano Banana: no resolution) |
| Text garbled or misspelled | Fewer words, quotes, size and position, "the only text is…"; rerun naming the right spelling; clean zone after two fails |
| Extra text, fake signs, fake brand names | "The only text in the image is…"; blank surfaces described ("plain wall") |
| UI redrawn or changed | Fidelity line, key texts, larger screen, 4K; flat screenshot card as fallback (G) |
| Logo warped or invented | Upload connected with its job; leave a clean corner for the designer |
| Plastic skin, CGI look | Realism section; phone-real or camera-real cues; remove "8K, flawless, hyper-realistic" |
| Hands and fingers wrong | One simple hand action, one object, visible contact; fewer fingers visible |
| Persona drifts across images | Persona connected to every image; identity line first; same anchors (E) |
| Reference leaks its light, colors or framing | State its job in the prompt or drop it |
| Resize cut the headline | Recompose on Pro, or move the text zone (H) |
| Translation changed the UI | Never translate UI images; localized screenshots |
| Transparent background ignored | Only GPT Image 2 with `background: transparent` |
| Model refused (a real person, a brand) | Tell the user; don't rephrase around it; offer an original persona or generic object |
| Image ignores a reference | Connect it; name it ([Image1]) and give it a job in the prompt |
| Two failed tries | Simplify the concept (fewer elements, fewer words), change one variable, or change the model; never rerun unchanged |
