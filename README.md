# EP–2350 FX‑MIC: The Medieval FX Collection

📖 **[Open the illustrated guide](https://sammibabe666.github.io/Ep2350-Medieval-FX-packs-/)**: install steps, controls, every preset, and a player for all 8 samples.

Two original effect + sample packs for the Teenage Engineering **EP–2350 FX‑MIC**, inspired by the medieval **EP–1320** and built from its sounds.

| Pack | Identity | Folder |
|---|---|---|
| **I. The Bell Tower** | Gothic cathedrals, iron bells, a choir beneath the floor, a dungeon | [`THE_BELL_TOWER/`](THE_BELL_TOWER/) |
| **II. The Void Chapel** | Witch house, occult radio, drowned echoes, something talking from below reality | [`THE_VOID_CHAPEL/`](THE_VOID_CHAPEL/) |

> **Sound ownership:** I do not own the sounds in this repo. All eight samples come from the Teenage Engineering **EP–1320 Medieval**, and the rights belong to Teenage Engineering. They're shared here free, for non‑commercial use with the FX‑MIC, and are not for resale. If you're a rights holder and want them removed, open an issue and I'll take them down. The effect presets (`config.json`) are my own work.

Each pack is a complete, independent set of four effects (orange button) and four samples (white button). See [What the samples play](#what-the-samples-play-white-button) below. Install one at a time. Each pack folder's README explains every preset.

---

## Install a pack

1. Connect the FX‑MIC to your computer with USB‑C while it's on. A disk called **fx-mic disk** appears.
2. Back up the `config.json` and `1.wav`–`4.wav` already on the disk if you want to keep them.
3. Copy these five files from **one** pack folder to the **root** of the disk, not into a subfolder:
   `config.json`, `1.wav`, `2.wav`, `3.wav`, `4.wav`
4. Eject the disk. The mic restarts and loads the pack.

If the mic won't start after a bad edit, hold the **white and grey buttons** while powering on with it connected to the computer, then copy a valid `config.json` back.

---

## At a glance: handle and shake

| Pack | Slot | Preset | Handle (push) | Shake |
|---|---|---|---|---|
| Bell Tower | 1 | Cathedral of Ash | Your voice walks away into the nave | A wave of extra reverb |
| Bell Tower | 2 | The Iron Bell | Echoes ring longer | Spring clang into the echoes |
| Bell Tower | 3 | The Choir Beneath | Your own voice fades, the low chant stays | The chant lurches up to a fourth (organum) |
| Bell Tower | 4 | The Torture Chamber | More drive | Distortion goes fully wet |
| Void Chapel | 1 | The Static Oracle | Clean whisper → blown‑out transmission | Distortion snaps fully wet |
| Void Chapel | 2 | The Drowned Signal | More echo feedback | Delay time collapses, warping the echoes |
| Void Chapel | 3 | Witch Blood | Ring‑mod growl pours in | Ring jumps to an electronic shriek |
| Void Chapel | 4 | The Great Below | Voice sinks through inharmonic space | Short echo surges toward a howl |

---

## What the samples play (white button)

Press the **white button** to pick a sample, then the **grey button** to play it. All samples come from the EP–1320, and I don't own them (see the note at the top).

- **oneshot:** plays once, all the way through.
- **hold:** plays while you hold the grey button.
- **startstop:** press once to start it looping, press again to stop.

The samples go through each preset's effects, so the same bell sounds different in every slot.

### The Bell Tower

| Sample | Sound | EP–1320 source | Length | Mode |
|---|---|---|---|---|
| 1 | A deep tolling church bell | 155 HELL BELL | 2.25 s | oneshot |
| 2 | A droning hurdy‑gurdy, looped | 117 HURDY GURDY | 5.52 s | startstop |
| 3 | A pipe drone, looped | 070 PIPE DRONE | 4.65 s | startstop |
| 4 | A heavy chain impact | 043 CHAIN HIT | 0.72 s | oneshot |

### The Void Chapel

| Sample | Sound | EP–1320 source | Length | Mode |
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
- All samples are WAV files in a supported format, in slots 0–3, and under ~1 MB per pack.

**Not hardware‑tested.** No firmware or emulator was available to me, so nobody has heard these on a real FX‑MIC yet. Things to listen for when you load them:
- The guide gives ranges but no defaults or units for some parameters, such as `DELAY time` and the 0–1 cutoffs. Those values are educated guesses, so expect to adjust them by ear.
- Distortion and ring mod at full handle plus shake can get loud. Start with the volume pot low.
- The guide doesn't state a maximum chain length, so no chain is longer than five rows.
- The guide doesn't confirm whether `startstop` loops seamlessly. The drone files themselves are crossfaded to loop cleanly.

Check edits with `python3 tools/validate.py THE_BELL_TOWER/config.json`.

## Tools

- `tools/validate.py` checks a config against the official guide's effects, parameters and ranges.
- `tools/make_samples.py` rebuilds the slot WAVs from the original EP–1320 files: mono, 16‑bit, 32 kHz, peak −3 dBFS, with short fades so nothing clicks, and crossfaded loops on the startstop drones.

Reference: [EP‑2350 guide](https://teenage.engineering/guides/ep-2350) · [EP‑1320 guide](https://teenage.engineering/guides/ep-1320)

## Sound credits

All samples are from the Teenage Engineering EP–1320 Medieval. I do not own them, and all rights belong to Teenage Engineering. They're included for non‑commercial use only.
