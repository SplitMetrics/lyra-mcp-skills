# Takes: splitting the story into generations

One take = one generation, as long a piece of the story as the model holds in one go. The model cuts between shots inside a take on its own ("cut to"), so a single take can hold a whole small scene. Number them T1, T2… for the whole project and note which beats each comes from ("beats 3–5").

## Only two reasons to start a new take

1. **The place changes.** One generation with two locations almost always fails.
2. **The take would run past the model's limit** (Seedance 2.5: 30 s, Seedance 2.0: 15 s; confirm in `list_node_configs`). Split where the rhythm already shifts (a pause, someone sits, a phone rings), never inside a line.

Anything that happens at once in one place (he talks on the phone while she listens from the hall) belongs in one take; two separate takes will differ in light and posture and never cut together. If two neighbouring takes share a place and together fit under the limit, merge them or write why not.

## How long, by type

| Type | What it holds | Seconds |
|---|---|---|
| Conversation | the whole exchange, each face with a clean close-up | 15–30 |
| Listening, a reaction | speaker and listener in one take | 15–20 |
| A rising action (an attempt, a fall) | the run-up and the reaction included | 15–20 |
| A silent state | hands and an object first, the face last | 8–20 |
| Practice montage | a take for each place, the time cards added later in the editor | 12–25 |
| A detail insert | one take | 4–8 |
| The hook | its own take, cut down in the editor | 15–20 |

On Seedance 2.0 (2D, storybook, stop-motion) everything over 15 s splits at its natural pause.

**Length follows the type, not the beat sheet.** A video model spreads a line over whatever time it gets: eight seconds of words become twelve seconds of pauses if you give it twelve. Under a type's minimum, the take loses its run-up; a conversation squeezed into 8 s or a drop squeezed into 5 s comes back crushed.

**Words must fit the seconds:** live speech up to about 3 words a second, a narrator about 1.6–2.2. Count every take with speech. Acting notes go in parentheses and stay about acting, or the model reads them aloud.

## The screen budget

One table: take · type · seconds · reason · story day · who's in it · words per second · hope score. The two or three takes that carry the film (the stake, the drop, the win in front of the witness) get the full limit. Treat the runtime as a range (a long film about 2:30–3:30, a 60 s film 55–59 s plus the end card); when it overflows, take time from the win, never from the pain, and state the new runtime. Generated seconds are usually more than screen seconds because takes get trimmed: give both in the plan, since credits follow the generated seconds.
