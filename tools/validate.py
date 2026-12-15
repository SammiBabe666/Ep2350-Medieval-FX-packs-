"""Validate an EP-2350 config.json against the effects/params/ranges in the official guide."""
import json, os, sys, wave

RANGES = {  # effect -> {param: (min, max)}  (from teenage.engineering/guides/ep-2350)
    "DELAY": {"time": (0, 1.1), "lowpass-cutoff": (0, 1), "highpass-cutoff": (0, 1), "wet-level": (0, 1),
              "dry-level": (0, 1), "echo": (0, 1), "cross-feed": (0, 1), "balance": (0, 1)},
    "DIST": {"amount": (0, 40), "lowpass-cutoff": (0, 1), "highpass-cutoff": (0, 1), "mix": (0, 1)},
    "EQUALISER": {"CUTOFF": (0, 1), "Q": (0, 1), "GAIN": (-1, 1)},
    "HARMONY": {"dry-level": (0, 1), "pitch": (0.5, 2.0)},
    "LOWPASS": {"cutoff": (0, 1)},
    "HIGHPASS": {"cutoff": (0, 1)},
    "SAMPLE": {"speed": (0, 4), "pitch": (-24, 24), "level": (0, 1), "balance": (0, 1)},
    "REVERB": {"dry-level": (0, 1), "wet-level": (0, 1), "time": (0, 1),
               "spring-mix": (0, 1), "highpass-cutoff": (0, 1)},  # as the hub's ND FX Maker validator
    "SPRING": {"spring-mix": (0, 1), "highpass-cutoff": (0, 1)},
    "RING": {"frequency": (0, 20000), "mix": (0, 1)},
    "SSB": {"frequency": (-20000, 20000)},
}
ONCE = {"DELAY", "HARMONY", "REVERB", "SSB"}
PLAYMODES = {"oneshot", "hold", "startstop"}
SHAPES = {"sine", "square", "sawtooth", "random"}
FEEDBACK_CAP = 0.9  # safety guideline (not a hardware limit): warn above this

errors, notes, warnings = [], [], []
if len(sys.argv) != 2:
    sys.exit("usage: python3 tools/validate.py PACK/config.json")
path = sys.argv[1]
try:
    with open(path, encoding="utf-8") as f:
        d = json.load(f)  # strict JSON parse
except (OSError, ValueError) as e:
    sys.exit(f"{path}: cannot read as JSON: {e}")
if not isinstance(d, dict) or not isinstance(d.get("presets"), list):
    sys.exit(f"{path}: expected an object with a presets list")
pack = os.path.dirname(path)
missing_samples = []

for k in d:
    if k not in ("name", "samples", "presets"):
        errors.append(f"unknown top-level key {k}")

for s in d.get("samples", []):
    if s.get("playmode") not in PLAYMODES:
        errors.append(f"sample {s}: bad playmode")
    if s.get("pos") not in range(4):
        errors.append(f"sample {s}: pos must be 0-3")
    f = os.path.join(pack, s["file"])
    if not os.path.exists(f):
        missing_samples.append(s["file"])  # bring-your-own: built from your EP-1320 (tools/make_samples.py)
    else:
        with wave.open(f) as w:
            notes.append(f"{s['file']}: {w.getnchannels()}ch {w.getsampwidth()*8}-bit {w.getframerate()} Hz "
                         f"{w.getnframes()/w.getframerate():.2f}s {s['playmode']}")
            if w.getframerate() > 96000 or w.getsampwidth() not in (1, 2, 3, 4):
                errors.append(f"{s['file']}: unsupported format")
if len({s["pos"] for s in d.get("samples", [])}) != len(d.get("samples", [])):
    errors.append("duplicate sample pos")
total = sum(os.path.getsize(os.path.join(pack, s["file"])) for s in d.get("samples", [])
            if os.path.exists(os.path.join(pack, s["file"])))
if missing_samples:
    warnings.append(f"not built yet: {', '.join(missing_samples)}. Make them from your own EP-1320 sounds "
                    "(tools/make_samples.py or the guide's sample builder) before copying this config to the mic, "
                    "or use effects-only/config.json")
notes.append(f"sample storage {total/1024:.0f} KB of ~1024 KB")
if total > 1_000_000:
    errors.append("samples exceed ~1 MB")

for p in d["presets"]:
    tag = p.get("name", p.get("pos"))
    if p.get("pos") not in range(4):
        errors.append(f"{tag}: pos must be 0-3")
    lst = p["list"]
    names = [e["effect"] for e in lst]
    for e in names:
        if e not in RANGES:
            errors.append(f"{tag}: unknown effect {e}")
    for e in ONCE:
        if names.count(e) > 1:
            errors.append(f"{tag}: {e} used more than once")
    if "SAMPLE" not in names and d.get("samples"):
        errors.append(f"{tag}: no SAMPLE row - samples would be silent")
    if "SAMPLE" in names and not d.get("samples"):
        warnings.append(f"{tag}: SAMPLE row but no samples block")
    for e in lst:
        for k, v in e.items():
            if k == "effect":
                continue
            rng = RANGES.get(e["effect"], {}).get(k)
            if rng is None:
                errors.append(f"{tag}: {e['effect']} has no param '{k}'")
            elif not rng[0] <= v <= rng[1]:
                errors.append(f"{tag}: {e['effect']}.{k}={v} outside {rng}")
    for mod in ("handle", "shake", "lfo"):
        m = p.get(mod)
        if not m:
            continue
        if mod == "lfo" and m.get("shape") not in SHAPES:
            errors.append(f"{tag}: bad lfo shape")
        row, param, depth = m["row"], m["param"], m["depth"]
        if not 0 <= row < len(lst):
            errors.append(f"{tag}: {mod} row {row} out of range")
            continue
        eff = lst[row]["effect"]
        rng = RANGES[eff].get(param)
        if rng is None:
            errors.append(f"{tag}: {mod} targets {eff}.{param}, which doesn't exist")
            continue
        base = lst[row].get(param)
        if base is None:
            errors.append(f"{tag}: {mod} targets {eff}.{param} with no base value set")
            continue
        # handle/shake add 0..depth; treat the lfo as swinging +/- depth (worst case)
        lo, hi = (base - abs(depth), base + abs(depth)) if mod == "lfo" else sorted((base, base + depth))
        if lo < rng[0] - 1e-9 or hi > rng[1] + 1e-9:
            errors.append(f"{tag}: {mod} sweeps {eff}.{param} to {lo:g}..{hi:g}, outside {rng}")
        notes.append(f"{tag}: {mod:6s} {eff}.{param} {lo:g} -> {hi:g}")
    # our feedback guard: delay echo incl. all modulation
    for i, e in enumerate(lst):
        if e["effect"] == "DELAY":
            top = e.get("echo", 0) + sum(max(0, p[m]["depth"]) for m in ("handle", "shake", "lfo")
                                         if p.get(m) and p[m]["row"] == i and p[m]["param"] == "echo")
            if top > FEEDBACK_CAP:
                warnings.append(f"{tag}: delay echo can reach {top:.2f} (> {FEEDBACK_CAP}), legal but may self-oscillate")

print("\n".join(notes))
if warnings:
    print("\nWARNINGS:\n" + "\n".join(warnings))
print("\nERRORS:\n" + "\n".join(errors) if errors else "\nVALID: 0 errors")
sys.exit(1 if errors else 0)
