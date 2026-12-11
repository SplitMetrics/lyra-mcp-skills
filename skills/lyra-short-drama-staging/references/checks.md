# Checks, naming, after the test

## De-slop

`../lyra-video-ad-generation/references/de-slop.md`, plus what breaks long stories:

- **Style drift:** 3D turns photoreal in close-ups, 2D gains 3D shading, the knitted world turns plastic, realistic skin turns waxy. Prevent: the style anchor first in every prompt, the sheets as references, one model per film; "Avoid: photoreal faces" in stylized clips.
- **Character drift between clips:** hair, glasses, outfit color, the dog's breed change. Prevent: signature outfits, cards word for word, 2 to 4 references per clip, cuts on chapter cards.
- **Generated text:** the model adds subtitles to dialogue scenes, writes on screens, signs and phones. Prevent: "No subtitles, no captions, no on-screen text" in every clip; real logo only through the phone image.
- **Dialogue slop:** the wrong character speaks, both talk, mouth moves with no words, voice too old or too young for the face, the app name garbled, silence under AI voices.
- **Staging slop:** a walk-in instead of an opening frame; motion across a seam; the neighbour's frame reused; a face without a close-up; objects that jump place between takes; a feature card or a screen read aloud.
- **Acting slop:** constant smiling, floaty gestures, everyone overacting at once. Big acting is fine, but one clear emotion per beat; in realistic drama, heightened but never parody.
- **Edit slop:** dead air between lines, cuts that jump the axis, the music fighting the dialogue, the end card held 10+ s, chapter markers outside the safe zone.

## Deliverable and naming

1. The beat sheet and the build sheet as text nodes (with the ad copy).
2. Character sheets, place images, the phone image, takes, music (and VO).
3. The finished film in its Video Editor plus the cutdowns (59 s, 30 s, teaser), and one Video Editor per episode in a series.

Name every final by the Ads Manager template in `lyra-ad-standard` (`{brand}_{concept}_{angle}_{format}_{hook}_{ratio}_{lang}_{v}`), with style, length and episode after the format: `Pawly_FirstTimeDogSitters_DayOfDisasters_Drama3D-75s_H2_9x16_EN_v1`, the Meta cut `…_Drama3D-59s_…`, `…_DramaReal-…`, `…-E2_…`. Node label: "Final: D1 · 3D · 75 s · H2".

## Common mistakes

| Mistake | Prevention |
|---|---|
| Different background music inside the clips, fighting the score under the dialogue | Every clip: dialogue and scene sounds only, "no music, no background music, no soundtrack, no score"; the score only in the Video Editor; rerun a clip that still has music (`../lyra-video-ad-generation/references/audio.md`) |
| Opens on an establishing shot or a walk-in | The opening frame is a camera position with action already happening |
| A studio or franchise name in prompts, a known character's look | Describe the look; original characters only |
| Style or faces drift across clips | Style anchor first, character sheets as references, signature outfits, one model |
| The whole cast connected to every clip | 2 to 4 purposeful references per clip |
| Subtitles or text generated in the clip | "No subtitles, no captions, no on-screen text"; captions in the editor |
| Lines too long, rushed voices, the wrong speaker | One line per 3 to 5 s, speaker by [ImageN], listener silent; voice lock if needed |
| Realistic AI people presented as real customers | Fiction frame; "Dramatization" / AI note; AI label |
| Invented app UI on the phone | Logo screen or real screenshot through the phone image; else screen away |
| All takes run at once, the style fails on take 5 | Pilot take gate; the cast picked in the chat first |
| A choice of characters left in the nodes | `show_run_results` for A and B of every person, the pick set by Claude |
| A beat per clip, a dozen short generations | Takes by the split rule: a new place or the ceiling only |
| Motion across a seam, or the neighbour's frame as a reference | Held frame → opening frame; a different angle; never the neighbour's frame |
| One score with vocals or a track that ends early | Instrumental, film + 5 s, an arc, trimmed with a fade |
| Only a 75 s+ version | The 59 s cut for all Meta placements, plus 30 s and a teaser |
| End card held 10+ s | 1.5 to 3 s with sound (`lyra-ad-standard`) |
| One drama and done | A drama system: new heroes, pains and languages as variations |
| Forgetting the AI label | One line in the final report |

## Quality gates

- **Stage 0 (staging plan, before sending):** every take passes the take checklist; the seam readout tells the story; the audits are clean; seconds and words fit; the decisions listed.
- **Stage 1 (cast and keyframes):** each character looks the same in every keyframe? The style is the same everywhere? The emotion at the start of each scene reads at a glance? The phone shows the logo or screenshot exactly, or is turned away? No text in images?
- **Stage 2 (pilot, then all clips):** faces, outfits and style hold within and across clips? The right person speaks, the lip-sync fits, the voices fit the faces and stay the same? Acting reads muted? No generated subtitles or text? Each clip ends on its planned end state?
- **Stage 3 (final), app ad check:** does a viewer who leaves at 10 s know the app and the promise? Does a muted viewer understand the story with captions? Is it clear what the app does for the hero, and is that what the store page and the first session give? Is the CTA an install or trial step with the real offer?
- **Stage 3 (final):** hook from the first frame? Beats in order, the app right after the drop, never in the last third? Chapter markers inside the safe zone, captions (if the user said yes) size 80, at 75% of the height, not over a face? Music under the dialogue, the arc landing at the turn and the payoff? End card 1.5 to 3 s with sound? 9:16, planned resolution (720p by default), the planned length? 59 s, 30 s and teaser cuts made? Dramatization note where needed? Named by the template? AI label reminder given?

## After the test

Read the drama by where people leave, not only by CTR:

- **Hook rate** (3 s plays ÷ impressions; above 30% good, under 20% weak, `../lyra-video-ad-generation/references/meta-app-ads.md`), **hold rate** (ThruPlays ÷ 3 s plays; about 40 to 50%; a ThruPlay counts at 15 s, so for long ads also read the retention curve), plays at 25 / 50 / 75 / 100%, the share who reach the turn; on TikTok, 2 s and 6 s views and quartiles.
- Then installs per 1,000 impressions, cost per trial, trial to paid and day-7 retention. Dramas can bring fewer but better clicks; judge them by trials and payers, against your best UGC.

**Diagnose:** drop in the first 3 s → new cold opens (`lyra-video-hooks`); drop in act one → a shorter act one, the 59 s or 30 s cut; viewers reach the app but don't install → the handover or the offer (stronger messenger proof, the brush-off answered, the feature shown more clearly by action); good results on the full film only → keep it, but put budget behind the cut that wins on cost per trial.

**Then build the system:** new openings on the winner; a new hero on the same story (`lyra-audience-variations`); a new messenger or another reason on the same cast (`lyra-ad-concept-multiplier`), a re-skin for another app (`lyra-short-drama`); the same script in the other style (animated ↔ realistic); other languages; the next episode. The format fatigues fast, so plan 2 to 3 new variants for every winner.
