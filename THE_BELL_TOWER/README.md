# I. The Bell Tower

*An ancient cathedral that fits in your hand.* Stone, bells, chant and dark rooms. Every preset has `SAMPLE` placed **before** its reverb, so the bell, hurdy‑gurdy and chains sit in the same space as your voice.

## Presets

### Slot 1: Cathedral of Ash
`SAMPLE → HIGHPASS → REVERB → LOWPASS`
A huge, dark, sacred hall. The highpass clears handling rumble, the reverb is long (time 0.75), and the lowpass after it keeps the tail dark and distant.
- **Handle:** reverb dry level goes from 0.9 to 0.35. Pushing it doesn't add reverb so much as move *you* away, until you're a figure at the far end of the nave.
- **Shake:** reverb wet level goes from 0.45 to 0.85, a wave of ambience that floods the hall and then settles.
- **LFO:** a slow sine (0.15) moves the lowpass ±0.06, so the fog subtly breathes.
- **Use it for:** spoken word, slow sung lines, and ringing the bell (sample 1) under a sustained note.

### Slot 2: The Iron Bell
`SAMPLE → RING → DELAY → REVERB`
A bell ringing through a tower. A faint 420 Hz ring mod (mix 0.15) adds inharmonic, bell‑like partials. A long cross‑fed delay carries it around the stone, and a reverb with spring metal adds the tower.
- **Handle:** delay feedback goes from 0.34 to 0.64, so each word rings on like a struck bell.
- **Shake:** the reverb's spring mix goes from 0.3 to 0.9, a metallic clang in the tower.
- **LFO:** a slow sine moves the ring frequency ±15 Hz, which mimics the beating warble of a real bell.
- **Use it for:** single words, then let go. Toll sample 1 through it and push the handle.

### Slot 3: The Choir Beneath
`HIGHPASS → HARMONY → LOWPASS → SAMPLE → REVERB`
A pitched-down double of your voice an octave below (HARMONY pitch 0.5), muffled through the floor, in a chapel reverb. A gentle rumble cut at the front keeps the low chant from building up and feeding back.
- **Handle:** your dry voice goes from 0.75 to 0.15. You start recognizable with a shadow underneath, and end as only the low, spectral chant.
- **Shake:** harmony pitch goes from 0.5 to 0.75, so the choir lurches from an octave down to a fourth down, like parallel medieval organum.
- **No LFO.** HARMONY pitch already sits at its 0.5 minimum, so it can't swing lower, and the chant reads better steady.
- **Use it for:** long vowels ("ahh", "ohh"), hums, and Latin‑ish phrases. Start sample 2 (hurdy‑gurdy) looping and sing over its drone, with the low double an octave below you.

### Slot 4: The Torture Chamber
`HIGHPASS → DIST → EQUALISER → SAMPLE → REVERB`
Drive into a wide, dark resonance (the stone cell) and then a small stone room. Named after the EP–1320's own Torture Chamber reverb.
- **Handle:** distortion amount goes from 5 to 25 (out of 40). The screws tighten.
- **Shake:** distortion mix goes from 0.4 to 0.9, a burst of destruction.
- **LFO:** a slow sine (0.3) moves the EQ resonance ±0.06, as if something is breathing in the dark.
- **Use it for:** growls, threats and shouts. Fire sample 4 (chain hit) on the beat.
- **Level:** this is the loudest preset at full handle plus shake. Set your volume here first.

## Samples (bring your own, from your EP–1320)

*The sounds below are Teenage Engineering's EP–1320 Medieval factory sounds, so they are not included. Build `1.wav`–`4.wav` from your own EP–1320 with the [sample builder](https://sammibabe666.github.io/Ep2350-Medieval-FX-packs-/#builder) or `python3 tools/make_samples.py "<your EP-1320 folder>"`, and keep them for your own use. No EP–1320? Copy `effects-only/config.json` instead of `config.json`.*

Once built they are mono, 16‑bit, 32 kHz, with peaks normalized to −3 dBFS.

| Slot | File | Source | Length | Mode | Role |
|---|---|---|---|---|---|
| 1 | `1.wav` | 155 HELL BELL | 2.25 s | oneshot | The tolling bell, best in Cathedral and Iron Bell |
| 2 | `2.wav` | 117 HURDY GURDY | 5.52 s | startstop | A droning medieval hurdy‑gurdy that loops until you press again, great under the Choir and Cathedral |
| 3 | `3.wav` | 070 PIPE DRONE | 4.65 s | startstop | A pipe drone bed under any preset that loops until you press again |
| 4 | `4.wav` | 043 CHAIN HIT | 0.72 s | oneshot | Dungeon impact for the Torture Chamber |
