#!/usr/bin/env python3
"""Tao am thanh nen bang code (khong can nhac ban quyen): tieng sao truc ngu cung + gio + de.
Dung: python3 make_audio.py out.wav [do_dai_giay=11.4] [canh_dem_tu_giay=5.4]
Sau do ghep: render_video(scenes, 'out.mp4', audio='out.wav')"""
import sys, numpy as np, wave
SR = 44100
out = sys.argv[1]; dur = float(sys.argv[2]) if len(sys.argv) > 2 else 11.4
night = float(sys.argv[3]) if len(sys.argv) > 3 else dur / 2
t = np.arange(int(SR * dur)) / SR
rng = np.random.default_rng(5)

def flute(f, d, vib=5.0):
    n = int(SR * d); tt = np.arange(n) / SR
    ph = 2 * np.pi * f * tt + 0.012 * np.sin(2 * np.pi * vib * tt) * np.minimum(1, tt * 3) * f / 60
    s = np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph) + .02 * rng.standard_normal(n)
    env = np.minimum(1, tt / .08) * np.exp(-tt / (d * .9)) * np.minimum(1, (d - tt) / .12)
    return s * env

# thang am ngu cung (D E G A B), giai dieu cham
D4 = 293.66; note = {"D": 1, "E": 9 / 8, "G": 4 / 3, "A": 3 / 2, "B": 27 / 16}
mel = [("A", 1.2), ("B", .6), ("A", .6), ("G", 1.2), ("E", 1.2), ("D", 1.8), ("E", .6), ("G", .9), ("A", 1.5), ("G", .9), ("E", .9), ("D", 2.4)]
m = np.zeros_like(t); pos = .5
for nm, d in mel:
    f = D4 * note[nm] * 2
    s = flute(f, d); i = int(pos * SR)
    if i + len(s) < len(m): m[i:i + len(s)] += s * .28
    pos += d + .08
# gio: nhieu loc thap, bien do nhip cham
w = rng.standard_normal(len(t)); k = np.ones(400) / 400
w = np.convolve(w, k, "same"); w /= np.abs(w).max()
wind = w * (.10 + .06 * np.sin(2 * np.pi * t / 7))
# de: chuoi xung sin 4.2kHz, chi tu canh dem
cr = np.zeros_like(t)
for c0 in np.arange(night, dur, .55):
    for j in range(3):
        a = int((c0 + j * .09) * SR); n = int(.05 * SR)
        if a + n < len(cr): cr[a:a + n] += np.sin(2 * np.pi * 4200 * np.arange(n) / SR) * np.hanning(n) * .05
mix = m + wind + cr
mix *= np.minimum(1, t / .6) * np.minimum(1, (dur - t) / 1.2)
mix = mix / np.abs(mix).max() * .85
with wave.open(out, "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((mix * 32767).astype(np.int16).tobytes())
print("da luu", out)
