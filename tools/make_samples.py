#!/usr/bin/env python3
"""Build a pack's 1.wav-4.wav from YOUR OWN EP-1320 Medieval exports.

The EP-1320's sounds belong to Teenage Engineering, so they are not in this repository. Export them from
your own EP-1320 as WAV files whose names start with the sound's three-digit number (e.g. "155 HELL BELL.wav"),
then run, from the repository folder:

    python3 tools/make_samples.py "<folder with your EP-1320 WAVs>"                  # both packs
    python3 tools/make_samples.py "<folder with your EP-1320 WAVs>" THE_BELL_TOWER   # one pack

The slot files are written into the pack folder (THE_BELL_TOWER/1.wav ...), ready to copy to the mic with that
pack's config.json. They are for your own use: please don't share or upload them.

Each sound is summed to mono, cut (tools/sample_recipes.json), resampled to 32 kHz, given short fades (or an
equal-power crossfade loop for startstop drones), normalised to -3 dBFS and written as 16-bit PCM.
Requires numpy and scipy. MIT License (see LICENSE).
"""
import glob
import json
import os
import sys
import wave
from math import gcd

import numpy as np
from scipy.signal import resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
with open(os.path.join(HERE, "sample_recipes.json"), encoding="utf-8") as f:
    RECIPES = json.load(f)
FMT = RECIPES["format"]
SR = FMT["rate"]


class SampleError(Exception):
    pass


def find_wav(folder, num):
    prefix = f"{num:03d}"
    hits = [p for p in glob.glob(os.path.join(folder, "*")) if p.lower().endswith(".wav")
            and os.path.basename(p)[:3] == prefix]
    if len(hits) != 1:
        raise SampleError(f'sound {prefix}: expected one WAV whose name starts with "{prefix}" in {folder}, '
                          f"found {len(hits)}")
    return hits[0]


def load(path):
    try:
        with wave.open(path) as w:
            if w.getsampwidth() != 2:
                raise SampleError(f"{path}: only 16-bit PCM WAV is supported (export again as 16-bit)")
            sr, ch = w.getframerate(), w.getnchannels()
            x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768
    except wave.Error as e:
        raise SampleError(f"{path}: not a readable WAV file ({e})") from e
    if x.size == 0:
        raise SampleError(f"{path}: the file has no audio")
    return x.reshape(-1, ch).mean(axis=1), sr


def fade(x, a, b):
    a, b = int(a * SR), int(b * SR)
    if a:
        x[:a] *= np.linspace(0, 1, a)
    if b:
        x[-b:] *= np.linspace(1, 0, b)
    return x


def loop(x, xf):
    n = int(xf * SR)
    if len(x) <= 2 * n:
        raise SampleError("sound too short to loop")
    t = np.linspace(0, np.pi / 2, n)
    head = x[:n] * np.sin(t) + x[-n:] * np.cos(t)
    return np.concatenate([head, x[n:-n]])


def build(src_folder, r, out_dir):
    path = find_wav(src_folder, r["num"])
    x, sr = load(path)
    x = x[int(r["start"] * sr): int(r["end"] * sr) if r["end"] else None]
    g = gcd(SR, sr)
    x = resample_poly(x, SR // g, sr // g)
    x = loop(x, FMT["loop_crossfade"]) if r["playmode"] == "startstop" else fade(x, FMT["fade_in"], FMT["fade_out"])
    peak = np.abs(x).max()
    if peak == 0:
        raise SampleError(f"{path}: the cut is silent")
    x *= 10 ** (FMT["peak_dbfs"] / 20) / peak
    dst = os.path.join(out_dir, r["slot"])
    with wave.open(dst, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    print(f"{dst}: {os.path.basename(path)} [{r['start']}-{r['end'] or 'end'} s] {len(x) / SR:.2f} s {r['playmode']}")
    return os.path.getsize(dst)


def main(argv):
    if len(argv) < 2 or not os.path.isdir(argv[1]):
        print(__doc__)
        return 2
    packs = argv[2:] or list(RECIPES["packs"])
    for pack in packs:
        if pack not in RECIPES["packs"]:
            print(f"unknown pack {pack}; choose from {', '.join(RECIPES['packs'])}", file=sys.stderr)
            return 2
    try:
        for pack in packs:
            out = os.path.join(ROOT, pack)
            total = sum(build(argv[1], r, out) for r in RECIPES["packs"][pack])
            print(f"{pack}: {total:,} bytes of samples (limit about {FMT['pack_limit_bytes']:,})")
            if total > FMT["pack_limit_bytes"]:
                print(f"{pack}: WARNING: over the mic's ~1 MB sample limit", file=sys.stderr)
    except SampleError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
