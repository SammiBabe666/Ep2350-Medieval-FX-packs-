# IP and compatibility

## What is original here

- The eight effect presets in `THE_BELL_TOWER/config.json` and `THE_VOID_CHAPEL/config.json`, their effects-only variants, the guide page and all documentation: written by Nola Drift (CC BY 4.0).
- `tools/validate.py`, `tools/make_samples.py`, `tools/make_effects_only.py` and `sample-builder.js`: written for this project (MIT).

## Public technical information used

- The EP-2350 config format, effect names, parameters and ranges come from Teenage Engineering's public [EP-2350 guide](https://teenage.engineering/guides/ep-2350). Writing a compatible `config.json` uses that documented format for interoperability; no Teenage Engineering code, firmware or documentation text is copied.
- The EP-1320 sound names and numbers are used only to tell you which of your own sounds to export.

## Third-party material that is NOT distributed

- **EP-1320 Medieval factory sounds** (© Teenage Engineering). Earlier versions of this repository included eight of them as `1.wav`–`4.wav`. They were removed on 2026-12-14; the packs now ask you to build those files from your own EP-1320. The `.gitignore` keeps built samples out of commits. Note: the old files remain in this repository's earlier Git history, which was deliberately not rewritten.

## Trademarks and affiliation

Independent community-developed project. Not affiliated with, endorsed by, sponsored by, or officially connected to Teenage Engineering AB. Teenage Engineering, EP-2350, EP-1320, TING and FX MIC are trademarks of their respective owner. Product names are used only to identify compatibility and intended use.

## Dependencies

| Used by | Dependency | Licence | Distributed? |
| --- | --- | --- | --- |
| `tools/make_samples.py` | NumPy, SciPy | BSD-3-Clause | No (installed by the user) |
| `sample-builder.js` | Browser Web Audio API only | n/a | No third-party code |
