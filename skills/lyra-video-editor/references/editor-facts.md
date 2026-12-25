# The Video Editor in Lyra (checked in Lyra, Oct 2026)

- **Node:** `video_composer` (`create_video_composer_node`), label "Final: …". **0 credits.** Lyra renders it with Remotion; a render takes ~20 to 40 s.
- **The edit lives in `video_rendering_composition`**, read with `get_workflow`, written with `update_node`. **The whole edit can be built by the tools, without opening the editor:** a composition sent with `update_node` renders as is, even with no node connected. Always read the whole composition first, change only what's needed, send it back whole, then `get_workflow` to check it held.
- **Opening the editor in the UI** (Claude's browser or the user) is needed only for what the tools can't do: the **Captions** button (transcription). Everything else is a composition field.

### Composition fields (as Lyra saves them)

```
canvas: { fps: 24, width: 1080, height: 1920, durationMs }
safeZone: "instagramReels" | … (editor guide only, not rendered)
tracks: [
  { kind: "video", name, locked, visible, clips: [
      { id, kind: "video", assetUrl, sourceNodeId, sourceResultUuid, sourceDurationMs,
        startMs, durationMs, trim: { sourceStartMs, sourceEndMs }, volume,
        position: { x, y, width, height },          // zoom / crop / split screen
        speed: 2,                                    // 0.25 to 4
        freezeAtMs: 3052.5,                          // freeze frame: its own clip, trim start = end
        transitionOut: { kind: "whipLeft", durationMs: 450 } } ] },
  { kind: "audio", name: "Music" | "Voiceover" | "Audio", role: "music", volume, muted, sourceNodeId, clips: [
      { id, kind: "audio", assetUrl, startMs, durationMs, trim, volume, sourceNodeId, sourceResultUuid } ] },
  { kind: "text", name, clips: [
      { id, kind: "text", content, startMs, durationMs, position: { x, y }, align: "center",
        font: { family: "Inter", sizePx: 75, weightPx: 800 }, color: "#1f2937",
        style: { presetId, strokeColor, strokeWidthEm, backgroundColor },
        effects: [ { id, kind: "popIn" } ] } ] },
  { kind: "caption", name: "Captions", font: { family, sizePx }, styleId: "outline",
    animation: { kind: "activeWordColor" }, highlightColor: "#8FB8FF",
    position: { x: 540, y: 1440 }, sourceCaptionUuid,
    clips: [ { id, kind: "caption", startMs, durationMs,
               words: [ { text, startMs, endMs } ] } ] }
]
```

Field values seen so far: transition `whipLeft`; effect `popIn`; caption styles `outline` (white text with an outline, no box) and `blackBox` (a box), caption animations `activeWordColor` (the spoken word changes colour, no box) and `activeWordHighlight` (a coloured box behind the spoken word), `highlightColor` on the caption track (Lyra's default is yellow `#FDE047`); text preset `karaoke`. For any other kind or preset, set it once in the editor UI and read back the name Lyra saves. Never invent a value.

### What the editor offers (UI names)

- **Speed** 0.25× to 4× (slider, presets). The clip's length follows; the clips after it shift.
- **Freeze**: holds the frame under the playhead for 2 s; drag its edge to lengthen it.
- **Layers** (on the timeline labels): mute (audio only), hide, lock, delete, rename (double-click), reorder (drag or arrows); **+ Layer** adds an empty track. The top layer is in front. Audio layers are named after their source (Music, Voiceover, Audio); each music result gets its own layer.
- **Sources** dropdown: every connected input, with a count; a source already in use can't be added twice.
- **Effects** (Effects tab, preview cards): Motion / Camera (shake, bounce, float…), Entrance (fade, slide, scale / zoom, pop, bounce, blur, spin, drop in), Exit (the same out), Reveal (typewriter, word by word, line by line, wipe, mask), Attention (pulse, flash, glow, RGB split, glitch, blur…). Each has a duration; some have start time, intensity, direction and colour.
- **Transitions** (19): fade, fade to black, cross dissolve, dip to white, slide left / right / up / down, push, zoom in, zoom out, pull in, whip pan left / right, blur, flash, glitch, spin, swipe / wipe. Length 0.25, 0.5 or 1 s. A transition belongs to the right edge of the clip on its left and overlaps the two clips. It also works across tracks and gaps. Not on a locked layer. The old node field `transition_effect` is not used by the timeline: use `transitionOut`.
- **Text**: the same styles as captions, plus outline, shadow, background, caps, italic, letter spacing; 12 extra fonts; default size 75.
- **Captions**: Captions button, style presets (about 26), animations (style default, active word highlight, active word pop, karaoke highlight, word by word, phrase by phrase, active word bounce, active word colour), highlight colour, an Edit tab to fix the words.
- **Canvas**: resolution 480p to 4K, framing Fit / Fill / Zoom.
- **Safe zones**: TikTok, Instagram Reels, Instagram Stories, YouTube Shorts guides, saved per node, not rendered. The Reels guide in Lyra marks the clear area at about 14% to 65% of the height.
- **Results** (left of Render): past renders; opens by itself when a render finishes.

### Known behaviour (check every time)

| Behaviour | What to do |
|---|---|
| **A variation plus an opened editor gives an empty edit.** In a new variation the results get new ids, and opening the editor deletes every track while marking the sources as added, so nothing comes back. The render then fails ("Remotion render failed") or is empty | After `create_variation`, read the Video Editor's composition. If its tracks are empty or point to old results, rebuild it with `update_node`: the same clips, each with its `sourceNodeId` and the variation's own `sourceResultUuid` (the ids now listed in `absorbedSourceNodeIds`). Say it in one line. |
| **An empty edit doesn't render** ("Remotion render failed"): no clips on the tracks, inputs without results, lost connections | Never run it empty. Pre-render check below. |
| **A black tail after speed, transitions or trims.** Clips get shorter; `canvas.durationMs` doesn't always follow, and the render ends on black | Set `canvas.durationMs` = the end of the last clip (startMs + durationMs), in whole seconds where possible. Check the last frame of the render. |
| **A clip is pinned to one result** (`sourceResultUuid`, `assetUrl`). After a clip is rerun or another result is picked, the edit still plays the old one | After any rerun, compare each clip's `assetUrl` with the result you want (`get_run_results`) and update it. |
| **A node connected after the edit exists isn't added.** The editor adds new inputs only when it is opened | Add the clip (a new VO, music, insert) to the composition yourself with its `assetUrl`, `sourceNodeId`, `sourceResultUuid`. |
| **A deleted clip comes back** while its node is still connected | To drop a source for good, also `disconnect_nodes` on the canvas. |
| **Edit Video is disabled** when no video node is connected | Connect at least one video node, or build the edit by the tools. Even an edit built by the tools keeps its video nodes connected, so the user can open it. |
| **Connected images land as full-length layers:** the icon, screenshots or keyframes connected to the editor are laid over the whole video | After every build or opening, list the layers against the edit plan and delete every one it doesn't name; set `canvas.durationMs` to the end of the last clip plus the end card. |
| **Captions on a video without speech** stay "Parsing…" forever. **With speech** they take about a minute | Captions only on speech; wait up to ~90 s; no track after that → tell the user. |
| **Whispered or quiet speech is transcribed in part** (whole lines missing) | Word check against the script, always (`references/captions.md`). |
| **The editor may cut clips to 5 s on opening** (reported, not reproduced) | After any opening of the editor, read the composition and restore clip lengths and trims. |
| **An open canvas or editor tab writes its old state over tool edits** | Before `update_node`, the workflow tab (the user's and Claude's) is moved off the workflow; reopen it after to show the result. |
| **Black preview at 00:00** in the editor | A preview bug, not the render. |
