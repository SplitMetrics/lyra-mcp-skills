# Short versions: 59, 30 and 15 s

One finished ad gives several lengths. Make only versions shorter than the master. 59 s (not 60) fits every Meta placement; 30 s and 15 s are the main test lengths.

**How.** Each version is **its own Video Editor node** (no new video credits), label "Cut: 30 s", in the "Final" section next to the master, its composition built by the tools from the master's clips. Same variation as the master, unless the user asks for another one.

| Version | Structure | Rule |
|---|---|---|
| **59 s** | the master minus the weakest scenes: one pain or problem scene and one payoff or proof scene | hook, the app moment and the end card stay whole |
| **30 s** | hook 3 s · problem 6 to 8 s · the app / turn 8 to 10 s · result 5 to 7 s · end card 2 to 3 s | one beat per part, the strongest take of each |
| **15 s** | hook 3 s · the app or result in one beat 9 to 10 s · end card 2 s | the hook and the app in the same ad, nothing else |

- **The same hook** opens every version. A new hook is `lyra-video-hooks`, not a cutdown.
- **Cut only at scene boundaries** or at the end of a spoken line, from the script's scene times (none → write them first and check with the user).
- **Voiceover:** a VO across scenes doesn't survive cuts. Each version gets **its own short VO** on the same voice, ~1 s shorter than the version (≈ 2 credits). In-clip dialogue: cut between lines.
- **Music:** the master's track trimmed with a 1 s fade, ending on a resolve; or a short music node (version + 5 s, 1.25 credits per second) when the cut lands badly.
- **Pace, keywords and any SFX** re-placed for the version's timing; **end card** in every version; **captions** made again (Captions per Video Editor) and checked.
- Each version gets the Pre-render check, the edit check and `lyra-result-check`.
- **Plan in one message:** the versions, what each drops, the new VO / music nodes and their credits (editors are free), the captions answer. After the yes, build and render all versions.
- **Names:** the master's code with the length (`…-59cut`, `…-30cut`, `…-15cut`); node labels "Cut: 59 s", "Cut: 30 s", "Cut: 15 s".
