"""Convert chosen EP-1320 sounds into EP-2350 slot files: mono 16-bit 32 kHz, peak -3 dBFS,
click-free fades, and an equal-power crossfade loop for startstop drones."""
import sys, wave, numpy as np
from scipy.signal import resample_poly
SRC, OUT, SR = sys.argv[1], sys.argv[2], 32000
def load(f):
    w = wave.open(f"{SRC}/{f}"); assert w.getframerate() == 48000
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
def fade(x, a, b):
    a, b = int(a*SR), int(b*SR)
    if a: x[:a] *= np.linspace(0, 1, a)
    if b: x[-b:] *= np.linspace(1, 0, b)
    return x
def loop(x, xf):
    n = int(xf*SR); t = np.linspace(0, np.pi/2, n)
    head = x[:n]*np.sin(t) + x[-n:]*np.cos(t)
    return np.concatenate([head, x[n:-n]])
def build(f, start, end, mode, dst):
    x = load(f); x = x[int(start*48000): int(end*48000) if end else None]
    x = resample_poly(x, 2, 3)
    x = loop(x, 0.35) if mode == "startstop" else fade(x, 0.003, 0.03)
    x *= 10**(-3/20) / np.abs(x).max()
    w = wave.open(f"{OUT}/{dst}", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes()); w.close()
    print(f"{dst}: {f} [{start}-{end or 'end'}s] {len(x)/SR:.2f}s {mode}")
packs = {
 "THE_BELL_TOWER": [("155 HELL BELL.wav",0,None,"oneshot","1.wav"),
                    ("117 HURDY GURDY.wav",0,None,"startstop","2.wav"),
                    ("070 PIPE DRONE.wav",0.2,5.2,"startstop","3.wav"),
                    ("043 CHAIN HIT.wav",0,None,"oneshot","4.wav")],
 "THE_VOID_CHAPEL": [("152 DRONE B.wav",0.1,3.4,"startstop","1.wav"),
                     ("207 VVITCH.wav",0,2.65,"hold","2.wav"),
                     ("208 WITCH LAUGHTER.wav",0,None,"oneshot","3.wav"),
                     ("058 DEEP TOM C.wav",0,None,"oneshot","4.wav")]}
pack = sys.argv[3]
for args in packs[pack]: build(*args)
