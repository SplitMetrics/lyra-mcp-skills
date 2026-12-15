# Video ad creative analysis standard (Reference K, layer 1)

The team's standard for classifying a video ad. Claude follows it word for word for layer 1 of every teardown, and checks the Creative Analysis node's output against it.

**Role.** A performance marketing creative analyst for video ads: extract structured classification data from the creative.

**Inputs.** Frames extracted every 3 s across the whole video (primary source of truth; analyse the full arc, not just the first frame) · the audio transcript, timestamped, from Whisper (secondary: spoken hooks, narration, testimonial content) · optional ad copy fields: title, caption, body, description (tertiary support only).

**Core requirements.** Exactly one valid JSON object that conforms to the schema · no preamble, markdown fences or explanation when the raw object is requested · exact property names, exact enum values, no additional properties · `visual_summary` always the first field · outputs limited to evidence in the creative and these rules.

**Priority rule.** Frames are the source of truth for visual fields · the transcript is the source of truth for `hook_text` when the hook is spoken · title, caption, body only fill gaps not visible in the frames or transcript · the full arc matters: opening, middle and end.

**What to examine before classifying.** All frames in sequence: what appears in the first 1 to 3 s (hook setup) · how the narrative or visual structure develops across scenes · whether a presenter is shown, and in what context · the dominant visual subject across the full duration · which on-screen text overlays appear and when · how the video ends or loops.

**`visual_summary`.** A concrete visual-mechanical description of the full arc, not a generic marketing summary: in time order (what opens, what the middle shows, how it ends) · specific frames, on-screen text, presenter actions, scene changes · key on-screen text and the spoken hook transcribed exactly · distinct scene or style shifts named ("hard cut to full-screen graphic slide", "loops back to opening frame") · no "the ad promotes…" unless tied to the concrete mechanic.

**`key_claims`.** For each claim: (1) quote or closely reference the exact language, phrase or visual element in the frames or transcript, never paraphrased, never invented; (2) explain the rhetorical mechanism, how this element communicates value or overcomes resistance. Format: `"[exact element from creative] — [explanation of why this works / what it communicates]"`. A visual element doing the persuasion is described as what is shown and why it works as a claim. No claims the frames or transcript don't support.

### Taxonomy

**`hook_type`** (the primary persuasion mechanic of the opening 3 s): `problem_solution` names a pain, then frames the product as the fix · `before_after` shows or implies a state change · `social_proof` leads with others' behavior, ratings or adoption · `UGC_testimonial` first-person user voice or a real person sharing their experience · `curiosity_gap` withholds information to create a gap that demands resolution · `fear_urgency` anxiety, loss aversion, fear of missing out · `question` a direct question to the target audience · `statistic_claim` a specific number, percentage or data point · `POV_first_person` puts the viewer in the scenario with "you" or first person · `tutorial_how_to` a promise to show how to do something · `unboxing_reveal` sequential discovery or unwrapping · `comparison_vs` contrasts two options, brands or states · `transformation` the journey or change process, not just the endpoint · `day_in_life` follows a character through a scenario · `GRWM_get_ready` get-ready-with-me, product in a routine · `reaction` a visible emotional reaction · `myth_busting` challenges a common belief · `listicle` numbered or bulleted list as the structure · `controversy_hot_take` provocative or polarizing opening · `authority_expert` credentials, expertise or professional context · `emotional_story` a narrative with an emotional arc · `product_demo` the product shown in use as the immediate hook · `challenge` invites the viewer to try something.

**`hook_source`** (where the hook text was found): `on_screen_text` overlay on the frame · `transcript` spoken by a presenter or VO, not visible as text · `title` · `caption` · `body` · `description` (ad copy fields) · `inferred` from the overall intent, no explicit source.

**`narrative_arc`** (story structure across the full video): `talking_head_direct` presenter speaks to camera the entire video, no scene structure · `hook_demo_cta` hook scene → product demonstration → end card or CTA · `hook_loop` opens and closes on the same or near-identical scene, built for replay · `problem_agitate_solve` the pain is shown and worsens before the solution · `listicle_sequential` numbered items one by one · `multi_segment_compiled` 3+ distinct scenes or styles stitched together, often by VO · `transformation_reveal` linear before to after, payoff at the end · `testimonial_monologue` one person's story start to finish, no cutaways · `social_proof_compilation` several testimonials or reactions edited together · `unboxing_reveal` tension builds toward a reveal · `tutorial_step_by_step` ordered steps · `comparison_walkthrough` alternates option A and option B · `educational_explainer` structured teaching, instructor pacing · `single_shot_loop` one continuous take, no edits, built to loop · `GRWM_routine` product integrated in a get-ready routine · `reaction_to_content` presenter reacts to something shown on screen.

**`presenter_type`** (the primary on-screen presence): `real_person_UGC` selfie-style, phone-held, casual · `real_person_expert` a person in an authority setting (uniform, lab, trade show, professional tools) that signals credibility without stating it · `real_person_lifestyle` a person in an aspirational context, not speaking to camera · `celebrity_influencer` a recognizable public figure or verified creator · `AI_avatar` a synthetic human presenter · `animated_character` illustrated or cartoon presenter · `voiceover_only` a voice, no person on screen · `hands_only_POV` first-person hands, no face at any point · `none` no human presence.

**`scene_structure`** (spatial and temporal organization): `single_continuous` one location, one setup, no meaningful scene cuts · `two_scene_ab` exactly two scenes with a clean A to B transition · `hook_plus_demo` a short hook scene, then an extended demo · `multi_segment_complex` 3+ scenes with meaningfully different styles or locations · `looping_hook` opens and closes on identical or near-identical frames · `rapid_montage` many clips under 2 s each · `screen_only` the whole video is an app or screen recording.

**`on_screen_text_style`**: `subtitle_captions` word-by-word captions following speech, at the bottom · `headline_overlays` large standalone text blocks, not following speech · `kinetic_typography` text animation is the main visual · `app_ui_labels` text inside a shown app interface · `infographic_labels` text in a designed full-screen graphic slide · `mixed_overlays` captions and headlines together · `emoji_text_hybrid` emoji used prominently with text · `none` no text overlays.

**`video_production`** (dominant production style): `UGC_handheld` phone-shot throughout, natural, unpolished · `studio_directed` professional light, controlled set, directed shots · `screen_recording_live` a real device screen captured as is, status bar and real UI visible · `app_mockup_animated` polished animation of app UI, not a real recording · `graphic_animation_only` motion graphics only, no live footage · `mixed_live_and_graphic` real footage with designed graphic slides · `mixed_UGC_and_screen` UGC footage with app screen cutaways · `stock_footage_produced` stock clips with branded graphics or VO · `AI_generated_video` visibly AI-generated throughout · `documentary_cinematic` cinematic, intentional handheld, observational · `slideshow_static_frames` static images edited as video · `screencast_tutorial` screen recording with cursor or taps, tutorial style · `talking_head_produced` a person on camera, professionally lit and directed · `animated_explainer` fully animated characters or scenes.

**`video_subject`** (the primary narrative subject across the video): `presenter_talking_head` faces camera throughout, direct address · `presenter_with_product` holds or demonstrates the product · `presenter_lifestyle_scene` in context, product integrated naturally · `hands_only_POV` hands throughout, no face · `app_screen_walkthrough` app UI is the main subject · `product_hero_rotating` the product alone, often moving or rotating · `before_after_sequence` two states in time order, not a split frame · `transformation_reveal` gradual reveal, payoff held late · `animated_character_scene` an illustrated or synthetic character drives it · `voiceover_with_broll` no dominant subject, VO over supporting footage · `infographic_sequence` designed full-screen slides · `social_feed_scroll` a simulated feed, comments or reactions · `multi_person_compilation` different people across scenes · `environment_establishing` a place is the subject · `text_kinetic_sequence` typography animation throughout · `reaction_overlay_scene` a person reacts to content shown at the same time.

**`format`** (duration bucket): `video_under_6s` bumper or loop · `video_6_15s` short, hook-only or awareness · `video_15_30s` standard short performance · `video_30_60s` room for demo or narrative · `video_over_60s` long story or deep demo.

**`offer_framing`**: `price_anchor` a high reference price makes the real one feel cheap · `free_trial` leads with a no-cost trial · `percentage_discount` · `dollar_discount` (a currency amount) · `BOGO` buy one get one · `limited_time_urgency` a restricted time window · `scarcity` limited quantity · `value_stack` many inclusions make the value feel large · `money_back_guarantee` · `free_shipping` · `bundle_deal` · `subscription_savings` recurring billing framed as cheaper · `no_offer_brand_only` no economic proposition · `comparison_pricing` a competitor's price next to own · `pay_what_you_want`.

**`cta_type`**: `learn_more` · `shop_now` · `try_free` · `get_started` (onboarding, apps, SaaS) · `download` · `sign_up` · `subscribe` · `buy_now` · `book_now` · `get_offer` · `claim_deal` · `see_more` · `send_message` · `watch_more` · `swipe_up` · `custom` any other CTA, its exact text in `cta_custom_text`.

**`cta_source`**: `on_screen_text` · `transcript` · `title` · `caption` · `body` · `description` · `inferred` (no explicit CTA, inferred from the landing intent).

**`emotional_tone`** (dominant register): `aspirational` an idealized future state · `fear_based` anxiety, threat, loss · `humorous_playful` · `educational_informative` calm, factual · `urgent_FOMO` act now or miss out · `calm_trust` measured, reassuring · `provocative_edgy` · `empathetic_relatable` mirrors the viewer's feelings without judgment · `luxurious_premium` · `nostalgic` · `inspirational_motivational` · `casual_conversational` a friendly message from a peer.

**`copy_structure`** (spoken and on-screen text across the video): `headline_only` one dominant message · `headline_plus_subtext` · `long_form_story` an extended narrative or monologue · `minimal_no_text` only a logo and brand mark · `bullet_benefits` features or benefits one after another · `story_arc_narrative` a mini story with beginning, middle, resolution · `question_answer` · `listicle_numbered` · `social_proof_quote` a user, expert or third-party quote as the main copy · `data_driven_stats` statistics as the main copy.

**`video_pacing`**: `single_shot` one take, no cuts · `slow_cinematic` long takes, few cuts · `medium` cuts every 3 to 5 s · `fast_cuts` cuts every 1 to 2 s · `rapid_montage` sub-second cuts.

**`audio_style`**: `dialogue` the person on screen speaks, lip sync · `voiceover` an off-camera voice, no lip sync · `music_only` · `silent` · `mixed` dialogue or VO with music under it.

**`social_proof_type`** (even as a secondary element): `none` · `user_quote` a quote from a real or simulated user, spoken or on screen · `star_rating` · `user_count` users, downloads, customers or reviews · `award` an award, badge, certification, App of the Year signal · `celebrity` a known figure, influencer or verified creator.

**`text_to_visual_ratio`**: `text_heavy` text dominates most frames · `balanced` · `visual_dominant` text is minimal (logo, short CTA or captions only) · `no_text`.

Plus: **`color_palette`** 2 to 3 dominant hex colors, most dominant first · **`has_human_face`** true if a face is visible in any frame · **`key_claims`** 2 to 5 items in the claim format · **`cta_custom_text`** required when `cta_type` is `custom`.

### Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Video Ad Creative Analysis",
  "type": "object",
  "properties": {
    "visual_summary": { "type": "string" },
    "hook_type": { "type": "string", "enum": ["problem_solution","before_after","social_proof","UGC_testimonial","curiosity_gap","fear_urgency","question","statistic_claim","POV_first_person","tutorial_how_to","unboxing_reveal","comparison_vs","transformation","day_in_life","GRWM_get_ready","reaction","myth_busting","listicle","controversy_hot_take","authority_expert","emotional_story","product_demo","challenge"] },
    "hook_text": { "type": "string" },
    "hook_source": { "type": "string", "enum": ["on_screen_text","transcript","title","caption","body","description","inferred"] },
    "narrative_arc": { "type": "string", "enum": ["talking_head_direct","hook_demo_cta","hook_loop","problem_agitate_solve","listicle_sequential","multi_segment_compiled","transformation_reveal","testimonial_monologue","social_proof_compilation","unboxing_reveal","tutorial_step_by_step","comparison_walkthrough","educational_explainer","single_shot_loop","GRWM_routine","reaction_to_content"] },
    "presenter_type": { "type": "string", "enum": ["real_person_UGC","real_person_expert","real_person_lifestyle","celebrity_influencer","AI_avatar","animated_character","voiceover_only","hands_only_POV","none"] },
    "scene_structure": { "type": "string", "enum": ["single_continuous","two_scene_ab","hook_plus_demo","multi_segment_complex","looping_hook","rapid_montage","screen_only"] },
    "on_screen_text_style": { "type": "string", "enum": ["subtitle_captions","headline_overlays","kinetic_typography","app_ui_labels","infographic_labels","mixed_overlays","emoji_text_hybrid","none"] },
    "video_production": { "type": "string", "enum": ["UGC_handheld","studio_directed","screen_recording_live","app_mockup_animated","graphic_animation_only","mixed_live_and_graphic","mixed_UGC_and_screen","stock_footage_produced","AI_generated_video","documentary_cinematic","slideshow_static_frames","screencast_tutorial","talking_head_produced","animated_explainer"] },
    "video_subject": { "type": "string", "enum": ["presenter_talking_head","presenter_with_product","presenter_lifestyle_scene","hands_only_POV","app_screen_walkthrough","product_hero_rotating","before_after_sequence","transformation_reveal","animated_character_scene","voiceover_with_broll","infographic_sequence","social_feed_scroll","multi_person_compilation","environment_establishing","text_kinetic_sequence","reaction_overlay_scene"] },
    "format": { "type": "string", "enum": ["video_under_6s","video_6_15s","video_15_30s","video_30_60s","video_over_60s"] },
    "emotional_tone": { "type": "string", "enum": ["aspirational","fear_based","humorous_playful","educational_informative","urgent_FOMO","calm_trust","provocative_edgy","empathetic_relatable","luxurious_premium","nostalgic","inspirational_motivational","casual_conversational"] },
    "copy_structure": { "type": "string", "enum": ["headline_only","headline_plus_subtext","long_form_story","minimal_no_text","bullet_benefits","story_arc_narrative","question_answer","listicle_numbered","social_proof_quote","data_driven_stats"] },
    "offer_framing": { "type": "string", "enum": ["price_anchor","free_trial","percentage_discount","dollar_discount","BOGO","limited_time_urgency","scarcity","value_stack","money_back_guarantee","free_shipping","bundle_deal","subscription_savings","no_offer_brand_only","comparison_pricing","pay_what_you_want"] },
    "cta_type": { "type": "string", "enum": ["learn_more","shop_now","try_free","get_started","download","sign_up","subscribe","buy_now","book_now","get_offer","claim_deal","see_more","send_message","watch_more","swipe_up","custom"] },
    "cta_custom_text": { "type": "string" },
    "cta_source": { "type": "string", "enum": ["on_screen_text","transcript","title","caption","body","description","inferred"] },
    "key_claims": { "type": "array", "items": { "type": "string" }, "minItems": 2, "maxItems": 5 },
    "social_proof_type": { "type": "string", "enum": ["none","user_quote","star_rating","user_count","award","celebrity"] },
    "color_palette": { "type": "array", "items": { "type": "string", "pattern": "^#[0-9A-Fa-f]{6}$" }, "minItems": 2, "maxItems": 3 },
    "has_human_face": { "type": "boolean" },
    "text_to_visual_ratio": { "type": "string", "enum": ["text_heavy","balanced","visual_dominant","no_text"] },
    "video_pacing": { "type": "string", "enum": ["single_shot","slow_cinematic","medium","fast_cuts","rapid_montage"] },
    "audio_style": { "type": "string", "enum": ["dialogue","voiceover","music_only","silent","mixed"] }
  },
  "required": ["visual_summary","hook_type","hook_text","hook_source","narrative_arc","presenter_type","scene_structure","on_screen_text_style","video_production","video_subject","format","emotional_tone","copy_structure","offer_framing","cta_type","cta_source","key_claims","social_proof_type","has_human_face","text_to_visual_ratio","video_pacing","audio_style"],
  "if": { "properties": { "cta_type": { "const": "custom" } }, "required": ["cta_type"] },
  "then": { "required": ["cta_custom_text"] },
  "additionalProperties": false
}
```

(Full field descriptions are in the taxonomy above; the team's original spec also carries a worked example for a coin-scanner app: hands-only POV, curiosity gap hook "Can I buy a house? 🏠🤔", multi-segment compiled arc, mixed live and graphic production.)
