# EP–2350 FX‑MIC: The Medieval FX Collection

📖 **[Open the illustrated guide](https://sammibabe666.github.io/Ep2350-Medieval-FX-packs-/)**: install steps, controls, every preset, and a sample builder for your own EP–1320 sounds.

Two original effect packs for the Teenage Engineering **EP–2350 FX‑MIC**, inspired by the medieval **EP–1320** and made to play its sounds, which you add from your own EP–1320.

| Pack | Identity | Folder |
|---|---|---|
| **I. The Bell Tower** | Gothic cathedrals, iron bells, a choir beneath the floor, a dungeon | [`THE_BELL_TOWER/`](THE_BELL_TOWER/) |
| **II. The Void Chapel** | Witch house, occult radio, drowned echoes, something talking from below reality | [`THE_VOID_CHAPEL/`](THE_VOID_CHAPEL/) |

> **Samples are bring‑your‑own.** The eight sounds these packs play are Teenage Engineering's EP–1320 Medieval factory sounds, so they are **not included** here. Build each pack's `1.wav`–`4.wav` from your own EP–1320 with the [sample builder](https://sammibabe666.github.io/Ep2350-Medieval-FX-packs-/#builder) (runs in your browser, nothing is uploaded) or `tools/make_samples.py`, and keep them for your own use. No EP–1320? Each pack has an `effects-only/config.json` with the same four effects and no samples. The effect presets, docs and tools are my own work (see [LICENSE](LICENSE)).

Each pack is an independent set of four effects (orange button) and four sample slots (white button) for your EP–1320 sounds. See [What the samples play](#what-the-samples-play-white-button) below. Install one at a time. Each pack folder's README explains every preset.

---

## Install a pack

1. Connect the FX‑MIC to your computer with USB‑C while it's on. A disk called **fx-mic disk** appears.
2. Back up the `config.json` and `1.wav`–`4.wav` already on the disk if you want to keep them.
3. Make the pack's samples from your own EP–1320 (see [Build the samples](#build-the-samples)).
4. Copy these five files from **one** built pack folder to the **root** of the disk, not into a subfolder:
   `config.json`, `1.wav`, `2.wav`, `3.wav`, `4.wav`
   (No EP–1320? Copy only that pack's `effects-only/config.json` to the root instead.)
5. Eject the disk. The mic restarts and loads the pack.

If the mic won't start after a bad edit, hold the **white and grey buttons** while powering on with it connected to the computer, then copy a valid `config.json` back.

---

## At a glance: handle and shake

| Pack | Slot | Preset | Handle (push) | Shake |
|---|---|---|---|---|
| Bell Tower | 1 | Cathedral of Ash | Your voice walks away into the nave | A wave of extra reverb |
| Bell Tower | 2 | The Iron Bell | Echoes ring longer | Spring clang into the echoes |
| Bell Tower | 3 | The Choir Beneath | Your own voice fades, the low chant stays | The chant lurches up to a fourth (organum) |
| Bell Tower | 4 | The Torture Chamber | More drive | Distortion floods in |
| Void Chapel | 1 | The Static Oracle | Clean whisper → blown‑out transmission | Distortion snaps fully wet |
| Void Chapel | 2 | The Drowned Signal | More echo feedback | Delay time collapses, warping the echoes |
| Void Chapel | 3 | Witch Blood | Ring‑mod growl pours in | Ring jumps to an electronic shriek |
| Void Chapel | 4 | The Great Below | Voice sinks through inharmonic space | Short echo surges toward a howl |

---

## What the samples play (white button)

Press the **white button** to pick a sample, then the **grey button** to play it. The samples aren't included: you build them from your own EP–1320 (the table says which sound goes in each slot).

### Build the samples

1. Export the sounds named in the tables below from **your own** EP–1320 as WAV files. Keep the three‑digit number at the start of each file name (e.g. `155 HELL BELL.wav`).
2. Either open the [sample builder](https://sammibabe666.github.io/Ep2350-Medieval-FX-packs-/#builder) and choose the files (or their folder): it gives you each pack as a zip with `config.json` and your four WAVs. Or run `python3 tools/make_samples.py "<your EP-1320 folder>"` (needs numpy and scipy): it writes `1.wav`–`4.wav` into each pack folder.
3. Keep what you build for your own use. Please don't share or upload it: those sounds belong to Teenage Engineering.

- **oneshot:** plays once, all the way through.
- **hold:** plays while you hold the grey button.
- **startstop:** press once to start it looping, press again to stop.

The samples go through each preset's effects, so the same bell sounds different in every slot.

### The Bell Tower

| Sample | Sound | EP–1320 sound to export | Length when built | Mode |
|---|---|---|---|---|
| 1 | A deep tolling church bell | 155 HELL BELL | 2.25 s | oneshot |
| 2 | A droning hurdy‑gurdy, looped | 117 HURDY GURDY | 5.52 s | startstop |
| 3 | A pipe drone, looped | 070 PIPE DRONE | 4.65 s | startstop |
| 4 | A heavy chain impact | 043 CHAIN HIT | 0.72 s | oneshot |

### The Void Chapel

| Sample | Sound | EP–1320 sound to export | Length when built | Mode |
|---|---|---|---|---|
| 1 | A dark drone bed, looped | 152 DRONE B | 2.95 s | startstop |
| 2 | A witch's voice | 207 VVITCH | 2.65 s | hold |
| 3 | A witch's cackle | 208 WITCH LAUGHTER | 3.15 s | oneshot |
| 4 | A deep, rumbling ritual boom | 058 DEEP TOM C | 3.22 s | oneshot |

---

## Testing: what's verified and what isn't

**Verified by script** (`tools/validate.py`):
- Both files are valid JSON with exactly four presets at positions 0–3.
- Every effect and parameter name matches the official guide, and every value is in its documented range.
- Every handle, shake and LFO sweep stays inside its range, including LFO swings in both directions.
- No once‑per‑chain effect (DELAY, HARMONY, REVERB, SSB) appears twice.
- Delay feedback stays at or below 0.88, even at full handle plus shake.
- Built samples are WAV files in a supported format, in slots 0–3, and under ~1 MB per pack (samples you haven't built yet are reported as a warning).

**Not hardware‑tested.** No firmware or emulator was available to me, so nobody has heard these on a real FX‑MIC yet. Things to listen for when you load them:
- The guide gives ranges but no defaults or units for some parameters, such as `DELAY time` and the 0–1 cutoffs. Those values are educated guesses, so expect to adjust them by ear.
- Distortion and ring mod at full handle plus shake can get loud. Start with the volume pot low.
- The guide doesn't state a maximum chain length, so no chain is longer than five rows.
- The guide doesn't confirm whether `startstop` loops seamlessly. The drone files themselves are crossfaded to loop cleanly.

Check edits with `python3 tools/validate.py THE_BELL_TOWER/config.json`.

## Tools

- `tools/validate.py` checks a config against the official guide's effects, parameters and ranges.
- `tools/make_samples.py` builds the slot WAVs from your own EP–1320 files: mono, 16‑bit, 32 kHz, peak −3 dBFS, with short fades so nothing clicks, and crossfaded loops on the startstop drones. The cut points live in `tools/sample_recipes.json`, which the browser builder (`sample-builder.js`) reads too.
- `tools/make_effects_only.py` regenerates each pack's `effects-only/config.json` from its `config.json`.

Reference: [EP‑2350 guide](https://teenage.engineering/guides/ep-2350) · [EP‑1320 guide](https://teenage.engineering/guides/ep-1320)

## Sound credits and licence

No Teenage Engineering sounds are distributed in this repository or its downloads. The EP–1320 Medieval's sounds are © Teenage Engineering; you build the samples from your own device, for your own use.

The effect presets (`config.json`, `effects-only/config.json`) and documentation are © 2026 Nola Drift under CC BY 4.0, and the tools are MIT: see [LICENSE](LICENSE). Compatibility and trademark notes: [IP_AND_COMPATIBILITY.md](IP_AND_COMPATIBILITY.md).

*Independent community‑developed project. Not affiliated with, endorsed by, sponsored by, or officially connected to Teenage Engineering AB. Teenage Engineering, EP–2350 and EP–1320 are trademarks of their owner, named only to describe compatibility.*

## Compliance

Self-audited for intellectual property, licensing and trademark issues on 14 December 2026: see [COMPLIANCE_AUDIT.md](COMPLIANCE_AUDIT.md).
