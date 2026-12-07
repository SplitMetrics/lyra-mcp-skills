# Fix or variation

## Fix or variation (hard line)

A fix keeps the ad and changes a detail. When the request changes what the ad *is*, it is a variation and goes to its skill. Say so in one line and hand over; don't stretch a fix into a remake.

| Request | It is | Goes to |
|---|---|---|
| A glitch: fingers, hands, face drift, morphing, flicker, a warped phone | fix | this skill |
| One detail in a scene or image: sweater, color, prop, light, expression, camera move, background object | fix | this skill |
| Another ending of the same story (another last shot, another CTA moment) | fix | this skill |
| Wrong text: a letter in the headline, the app name, a number, a caption, screen text not matching the screenshot | fix | this skill |
| Warped logo or icon | fix | this skill |
| Audio: music louder or softer, VO line reworded, a mispronounced app name, the music cut too early | fix | this skill |
| Edit: scene order, trims, a scene shorter or longer, captions size or position | fix (often free) | this skill + `lyra-video-editor` |
| Another person in the whole ad | variation | `lyra-audience-variations` |
| Another outfit, room or car through the whole ad, for another audience | variation | `lyra-audience-variations` |
| Another story, angle, reason, pain | variation | `lyra-ad-concept-multiplier` |
| A new opening (first 3 s) to test | variation | `lyra-video-hooks` |
| Another size or ratio | variation | `lyra-image-resize` |
| Another language or market | variation | `lyra-image-translation` (images) · `lyra-audience-variations` (video voice and language) |

**Rule of thumb:** if the fix touches more than about half of the generation nodes, or the user would call the result "a different ad", it is a variation. Unsure → ask in the same message as the plan: "This changes the person in every scene, so it's a new version rather than a fix: I'll make it as a variation with lyra-audience-variations. OK?"
