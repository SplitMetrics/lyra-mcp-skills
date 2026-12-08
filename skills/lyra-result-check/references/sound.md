# Measuring the sound

## Step 4. Measure the sound

Claude can't hear, but it can measure. **Always measure:** "I can't listen" is never a reason to skip this step or to hand the sound to the user. On the file's own page (the render, or a part's `assetUrl`) decode the audio and read its levels:

```js
const buf = await fetch(location.href).then(r => r.arrayBuffer());
const a = await new OfflineAudioContext(1, 44100, 44100).decodeAudioData(buf);
const d = a.getChannelData(0), win = Math.round(a.sampleRate * 0.5);
let rms = [], peak = 0, clip = 0;
for (let i = 0; i < d.length; i += win) {
  let s = 0;
  for (let j = i; j < Math.min(i + win, d.length); j++) { s += d[j] * d[j]; const x = Math.abs(d[j]); if (x > peak) peak = x; if (x > 0.99) clip++; }
  rms.push(Math.round(20 * Math.log10(Math.sqrt(s / win) + 1e-9)));
}
({ dur: a.duration, peak, clipped: clip, rms_dB_every_0_5s: rms.join(' ') })
```

Read it like this:
- **Silence at the start:** the first 0.5 s far below the rest (more than ~20 dB) → the voice or music starts late; the hook loses its first second.
- **A hard stop or a silent tail:** the last 0.5 s drops straight to silence (to −60 dB and lower) from a normal level, with no fade before it → the music or the voice is cut off; silence before the last frame → the end card plays without sound. The standard: music or voice to the last frame. The last 2 s quieter than about −45 dB → "the end card is silent", a fix in the Video Editor.
- **Clipping:** samples at full scale (`clipped` > 0, peak ≈ 1.0) → distortion.
- **Too quiet overall:** the loud parts stay below about −30 dB → the whole ad is quiet.
- **Holes:** a 0.5 s block far below its neighbours in the middle → a gap in the voice or a dropout.
- **Length:** the audio ends well before the video, or the render's sound is longer than its picture.
- **Music under the voice:** measure the voice part and the music part separately from their `assetUrl` (the VO node, or the clip with speech; the music node). Apply the volumes from the composition (the clip's `volume` × its track's `volume`; a muted track counts as silent), and compare their levels during the spoken lines. The music should sit **15–20 dB under the voice** while someone speaks (20 dB is the accessibility standard for background sound under speech; 15 dB is the usual floor for social ads). Less than 15 dB → "the music may cover the voice at 0:03–0:08", with the volume to set. Rough guide when both tracks are equally loud: volume 0.1 ≈ −20 dB, 0.15 ≈ −16.5 dB, 0.2 ≈ −14 dB, 0.26 ≈ −11.7 dB.

Report sound as measured ("the music sits about 9 dB under the voice, the end stops without a fade"), never as "the sound is fine". Pronunciation, voice quality and lip sync stay questions to the user.
