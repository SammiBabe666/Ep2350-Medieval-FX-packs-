# Compliance note: self-audit, 14 December 2026

This repository was part of a self-audit of every Nola Drift repository on GitHub for intellectual property, licensing, trademark and security issues. The full report is [NOLA_DRIFT_GITHUB_COMPLIANCE_AUDIT.md](https://github.com/SammiBabe666/NolaDrift.com/blob/main/NOLA_DRIFT_GITHUB_COMPLIANCE_AUDIT.md).

## What was checked

- Source code, docs and assets compared against what Teenage Engineering publishes (code, manuals, artwork, logos, product photos, firmware).
- Licence files, copyright notices and attribution for everything that came from someone else.
- Fonts, images, audio and samples: where each came from and whether it may be shared.
- Trademark use: product names only to say what something works with; no implied endorsement.
- Credentials: the working tree and the full Git history were scanned for keys and tokens.

## Findings

| Class | Finding |
| --- | --- |
| HIGH → RESOLVED | The eight sample files (1.wav–4.wav in both packs) were Teenage Engineering's EP-1320 Medieval factory sounds, shared publicly with a credit. A credit does not give permission to redistribute. |
| CLEAR | The eight effect presets, the guide and the tools are original work. Config files and other files written in a format a Teenage Engineering device reads were treated as interoperability: using a documented or publicly known file format is not copying. |
| LOW | The old sample files remain in this repository's earlier Git history. Published history was deliberately not rewritten. |

Classes: CRITICAL, HIGH, MEDIUM, LOW, CLEAR (no issue found), INFO. "→ RESOLVED" means it was fixed in this audit.

## Changes made in this audit

- Removed all eight EP-1320 sounds from the packs and from every download zip.
- Added a sample builder to the guide page (sample-builder.js): people choose their own EP-1320 exports and get the pack back as a zip. It runs in the browser and uploads nothing.
- Rewrote tools/make_samples.py to build the same files from a folder of the user's own exports; both read one recipe, tools/sample_recipes.json.
- Added effects-only/config.json to each pack, for people without an EP-1320 (tools/make_effects_only.py).
- tools/validate.py: unbuilt samples are a warning, not an error; reads effects-only configs; REVERB spring-mix and highpass-cutoff are accepted, matching the hub's validator.
- Added .gitignore so built samples can't be committed, a LICENSE (CC BY 4.0 presets and docs, MIT tools, EP-1320 sounds expressly not covered) and IP_AND_COMPATIBILITY.md.
- README, pack READMEs and the guide page: bring-your-own instructions and the independent-project disclaimer.
- Backup of the previous state: branch backup/pre-compliance-audit-2026-12-14.
- Added this note (COMPLIANCE_AUDIT.md) and a pointer to it in the README.

## Still open

- Tested with stand-in audio: the browser and Python builders produce files of identical length, peak level and format, and the built packs validate. Not yet tried with real EP-1320 exports or on the mic.
- Optional: rewriting Git history to purge the old sample files. Not done, because published history should not be rewritten without a separate decision.

## Limits

This is a self-audit, not legal advice. It confirms only what was checked above. Anything marked for review should go to someone qualified if it matters commercially. Hardware behaviour was not tested.

*Independent community-developed project. Not affiliated with, endorsed by, sponsored by, or officially connected to Teenage Engineering AB. Teenage Engineering and its product names are trademarks of their respective owners. Product names are referenced solely to identify compatibility and intended use.*
