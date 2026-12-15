# Lyra skills evals

`evals.json` holds 18 test prompts for the Lyra skills: the 10 prompts of Vlad's "before" diagnosis (runs 1–9 and 11, Planta), the main items of the "To test later" list in CHANGELOG.md, and two routing prompts without the word "Lyra".

Each case has:
- `prompt`: what a user would type;
- `expected_skills`: the skills that should open;
- `expected_references`: the reference files that should be read;
- `expected_tools`: the Lyra MCP tools that should be called;
- `expected_output` and `assertions`: what success looks like, checked PASS / FAIL with evidence;
- `routing_variant` (some cases): a second run with a changed prompt, to test which skill opens.

How to run: each prompt in a new chat with the Lyra MCP. Record which skills and files were read, which tools were called, the credits spent, and grade each assertion with evidence (a frame, a line, a tool call). Compare with the same prompt in Vlad's "before" document.

`check_evals.py` checks that every skill and reference named here exists, that every reference file of a skill is named in its SKILL.md, and that every "`skill` → `references/file.md`" pointer between skills resolves. Run it after any change to the skills.
