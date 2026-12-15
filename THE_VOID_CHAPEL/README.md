# II. The Void Chapel

*An ancient entity speaking through a broken transmission.* Witch house, occult radio and corrupted signals. This pack uses more pitch, ring mod and SSB than the Bell Tower, and less plain reverb.

## Presets

### Slot 1: The Static Oracle
`HIGHPASS → DIST → LOWPASS → SAMPLE → REVERB`
An intimate, radio‑thin voice in a dark room. The highpass and lowpass make a narrow transmission band.
- **Handle:** distortion amount goes from 3 to 30. You start as a near‑clean whisper and end as a fully blown‑out transmission.
- **Shake:** distortion mix goes from 0.6 to 1.0, a sudden surge of signal.
- **LFO:** random (3.0) moves the lowpass ±0.08, a constant faint static flutter.
- **Use it for:** whispering close to the mic, with the handle as your intensity control.

### Slot 2: The Drowned Signal
`SAMPLE → LOWPASS → DELAY → REVERB`
Underwater lowpass, then a long, dark, cross‑fed echo with slow tape wow, so the voice sinks into the void.
- **Handle:** echo feedback goes from 0.30 to 0.59, so words take longer and longer to drown.
- **Shake:** delay time drops from 0.95 to 0.45. The echoes warp and smear into an unstable wash, then snap back.
- **LFO:** a slow sine (0.4) moves the delay time ±0.03, giving witch‑house tape wobble.
- **Use it for:** short phrases left to decay. The drone (sample 1) through this sounds like a sunken choir.

### Slot 3: Witch Blood
`HARMONY → SAMPLE → RING → DIST → LOWPASS`
A slowed, demonic double (HARMONY 0.6, mostly replacing your dry voice), a 30 Hz ring‑mod growl, grimy drive, and a square‑wave filter chop.
- **Handle:** ring mod mix goes from 0.15 to 0.75. The gore pours in.
- **Shake:** ring frequency goes from 30 to 930 Hz, an electronic shriek. It gets louder the further the handle is pushed, so the two controls work together.
- **LFO:** a square wave (4.0) swings the lowpass between 0.37 and 0.73, a chopped, stuttering top end. Delete the `lfo` block if it fights your track's tempo.
- **Samples come in after HARMONY**, so the witch voice and laugh are mangled and chopped without being pitched twice.
- **Use it for:** hooks, chants and screams over dark beats.

### Slot 4: The Great Below
`SAMPLE → SSB → RING → DELAY → REVERB`
The most experimental preset. A frequency shifter breaks harmonic relationships, a ring mod wanders at random, a tiny cross‑fed delay adds metallic resonance, and an endless reverb follows.
- **Handle:** SSB shift goes from −40 to −440 Hz, dragging everything down through inharmonic space until it stops sounding like a voice.
- **Shake:** the short delay's feedback goes from 0.36 to 0.64, a resonant howl that rises and falls back.
- **LFO:** random (2.0) moves the ring frequency between 30 and 190 Hz, so the entity never settles.
- **Use it for:** single words and breaths. Fire sample 4 (deep boom) here and push the handle to drag it down into a sub‑bass rumble from below.

## Samples (bring your own, from your EP–1320)

*The sounds below are Teenage Engineering's EP–1320 Medieval factory sounds, so they are not included. Build `1.wav`–`4.wav` from your own EP–1320 with the [sample builder](https://sammibabe666.github.io/Ep2350-Medieval-FX-packs-/#builder) or `python3 tools/make_samples.py "<your EP-1320 folder>"`, and keep them for your own use. No EP–1320? Copy `effects-only/config.json` instead of `config.json`.*

Once built they are mono, 16‑bit, 32 kHz, with peaks normalized to −3 dBFS.

| Slot | File | Source | Length | Mode | Role |
|---|---|---|---|---|---|
| 1 | `1.wav` | 152 DRONE B | 2.95 s | startstop | Dark drone bed that loops until you press again |
| 2 | `2.wav` | 207 VVITCH | 2.65 s | hold | Witch voice that sounds while you hold the button |
| 3 | `3.wav` | 208 WITCH LAUGHTER | 3.15 s | oneshot | Cackle, wild through Witch Blood |
| 4 | `4.wav` | 058 DEEP TOM C | 3.22 s | oneshot | A deep, rumbling ritual boom, best as a drop through the Great Below |
