"""Nen am thanh cho video chang trai tu que: sao truc ngu cung lap, tha dan; gio manh o canh 5; de o canh dem."""
import sys, numpy as np, wave
SR = 44100
out = sys.argv[1]; dur = float(sys.argv[2])
t = np.arange(int(SR * dur)) / SR
rng = np.random.default_rng(11)
D4 = 293.66; ratio = {"D": 1, "E": 9 / 8, "G": 4 / 3, "A": 3 / 2, "B": 27 / 16}
def flute(f, d):
    n = int(SR * d); tt = np.arange(n) / SR
    ph = 2 * np.pi * f * tt + 0.2 * np.sin(2 * np.pi * 5 * tt) * np.minimum(1, tt * 3)
    s = np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph) + .02 * rng.standard_normal(n)
    return s * np.minimum(1, tt / .08) * np.exp(-tt / (d * .9)) * np.minimum(1, (d - tt) / .12)
phrases = [[("A", 1.2), ("B", .6), ("A", .6), ("G", 1.2), ("E", 1.2), ("D", 1.8)],
           [("E", .6), ("G", .9), ("A", 1.5), ("G", .9), ("E", .9), ("D", 2.4)]]
m = np.zeros_like(t); pos = 1.0; k = 0
scene5 = (dur - 6.6) - 11.0 * 1  # approx start of scene 5 (4 scenes * 10.4 + ...)
s5a = 4 * 10.4; s5b = 5 * 10.4
while pos < dur - 3:
    for nm, d in phrases[k % 2]:
        f = D4 * ratio[nm] * 2; s = flute(f, d); i = int(pos * SR)
        gain = .22 if not (s5a <= pos < s5b) else .10   # canh 5: tha dan, nho
        if i + len(s) < len(m): m[i:i + len(s)] += s * gain
        pos += d + .08
    pos += 2.0 if k % 2 else .6; k += 1
w = np.convolve(rng.standard_normal(len(t)), np.ones(400) / 400, "same"); w /= np.abs(w).max()
wind = w * (.08 + .05 * np.sin(2 * np.pi * t / 7)); wind *= 1 + 1.8 * ((t > s5a) & (t < s5b + 1))
cr = np.zeros_like(t)
for c0 in np.arange(2 * 10.4, dur, .6):   # de tu canh 3 (dem)
    if s5a <= c0 < s5b: continue
    for j in range(3):
        a = int((c0 + j * .09) * SR); n = int(.05 * SR)
        if a + n < len(cr): cr[a:a + n] += np.sin(2 * np.pi * 4200 * np.arange(n) / SR) * np.hanning(n) * .04
mix = m + wind + cr
mix *= np.minimum(1, t / .8) * np.minimum(1, (dur - t) / 1.6)
mix = mix / np.abs(mix).max() * .8
with wave.open(out, "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((mix * 32767).astype(np.int16).tobytes())
print("ok", out)
