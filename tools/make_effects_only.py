#!/usr/bin/env python3
"""Write each pack's effects-only config (PACK/effects-only/config.json): the same four presets with no samples
block and no SAMPLE rows, for anyone without an EP-1320 to build the samples from. Modulation rows are renumbered
to follow the removed rows. Run from the repository folder: python3 tools/make_effects_only.py
MIT License (see LICENSE)."""
import copy
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKS = ("THE_BELL_TOWER", "THE_VOID_CHAPEL")


def effects_only(cfg):
    out = copy.deepcopy(cfg)
    out.pop("samples", None)
    for p in out["presets"]:
        gone = [i for i, e in enumerate(p["list"]) if e["effect"] == "SAMPLE"]
        p["list"] = [e for e in p["list"] if e["effect"] != "SAMPLE"]
        for mod in ("handle", "shake", "lfo"):
            if mod in p:
                row = p[mod]["row"]
                if row in gone:
                    raise ValueError(f"{p.get('name')}: {mod} targets the SAMPLE row")
                p[mod]["row"] = row - sum(1 for g in gone if g < row)
        if "comment" in p:
            p["comment"] += " (effects-only: no samples)"
    return out


def main():
    for pack in PACKS:
        with open(os.path.join(ROOT, pack, "config.json"), encoding="utf-8") as f:
            cfg = json.load(f)
        d = os.path.join(ROOT, pack, "effects-only")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "config.json"), "w", encoding="utf-8") as f:
            json.dump(effects_only(cfg), f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"{pack}/effects-only/config.json written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
