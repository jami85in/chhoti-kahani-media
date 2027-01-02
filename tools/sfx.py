#!/usr/bin/env python3
"""Our own sound effects, pure synthesis, no samples: roar, growl, splash, plop. sfx.make(name, dur, seed) -> mono float array, peak 1."""
import numpy as np
SR = 44100


def _band(x, pts):
    """Shape a spectrum with (Hz, dB) points."""
    f = np.fft.rfftfreq(len(x), 1 / SR); g = np.interp(np.log10(np.maximum(f, 10)), np.log10([p[0] for p in pts]), [p[1] for p in pts])
    return np.fft.irfft(np.fft.rfft(x) * 10 ** (g / 20), len(x))


def _slow(rng, n, hz): k = max(4, int(n / SR * hz) + 4); return np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.standard_normal(k))


def _room(x, secs, wet, rng, pre=0.03):
    n = int(secs * SR); ir = rng.standard_normal(n) * np.exp(-6.9 * np.arange(n) / n); ir = _band(ir, [(50, 0), (700, 0), (2500, -9), (8000, -26), (20000, -40)]); ir /= np.sqrt((ir ** 2).sum())
    L = len(x) + n + int(pre * SR); y = np.zeros(L); y[:len(x)] += x; w = np.fft.irfft(np.fft.rfft(x, 2 * L) * np.fft.rfft(ir, 2 * L), 2 * L)[:L - int(pre * SR)]; y[int(pre * SR):] += wet * w; return y


def roar(dur=1.5, seed=1, f=(95, 190, 82)):
    """Vocal-fold pulses that glide up and down, every second pulse weaker (the growl), noise gated by the pulses, big-cat throat resonances."""
    rng = np.random.default_rng(seed); n = int(dur * SR); u = np.arange(n) / n
    f0 = np.interp(u, [0, .22, .5, .8, 1], [f[0], f[1], f[1] * .92, f[1] * .62, f[2]]) * (1 + .035 * _slow(rng, n, 14) + .02 * _slow(rng, n, 70))
    ph = np.cumsum(f0) / SR; fr = ph % 1; odd = (np.floor(ph) % 2)
    amt = np.interp(u, [0, .15, .45, 1], [.75, .25, .45, .85]) * np.clip(1 + .4 * _slow(rng, n, 9), .2, 1.6)
    shape = np.where(fr < .62, np.sin(np.pi * fr / .62) ** 2 * (fr / .62), 0); src = np.diff(shape * (1 - np.clip(amt, 0, .95) * odd), prepend=0) * 60
    src *= 1 + .25 * _slow(rng, n, 120); noise = rng.standard_normal(n) * (.25 + shape) * .55
    x = np.tanh(1.8 * (src / src.std() * .5 + noise * .5))
    F = np.fft.rfftfreq(n, 1 / SR); X = np.fft.rfft(x); parts = []
    for op in (0, 1):                                            # closed mouth -> open mouth
        H = .02 + sum(a / (1 + ((F - c * (1 + .35 * op)) / b) ** 2) for c, b, a in ((210, 90, 1), (460, 130, .85), (820, 220, 1.5), (1400, 350, 1.0), (2400, 700, .5)))
        parts.append(np.fft.irfft(X * H / (1 + (F / 3800) ** 4), n))
    op = np.interp(u, [0, .2, .6, 1], [0, 1, .8, 0]); y = parts[0] * (1 - op) + parts[1] * op
    sub = np.sin(2 * np.pi * np.cumsum(f0 / 2) / SR) * .22 * np.abs(y).max() * .5
    y = (y + sub) * np.interp(u, [0, .04, .2, .6, .85, 1], [0, .45, 1, .85, .35, 0]) * np.clip(1 + .18 * _slow(rng, n, 16), .4, 1.5)
    y = _room(y, 1.6, .55, rng); return y / np.abs(y).max()


def growl(dur=1.2, seed=3): return roar(dur, seed, (58, 82, 50))


def splash(dur=2.6, seed=5):
    """Heavy body into a deep well: thump, burst of water, falling drops, closed stone room."""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR; w = rng.standard_normal(n)
    burst = _band(w, [(80, -6), (300, 0), (1500, -2), (5000, -9), (12000, -22), (20000, -40)]); burst /= burst.std()
    late = _band(rng.standard_normal(n), [(150, -12), (700, 0), (2500, -3), (7000, -14), (20000, -40)]); late /= late.std()
    y = burst * np.minimum(t / .025, 1) * np.exp(-t * 6.5) + late * .5 * np.clip((t - .12) / .2, 0, 1) * np.exp(-np.maximum(t - .3, 0) * 3.2) * np.clip(1 + .5 * _slow(rng, n, 25), .1, 2)
    y += 1.9 * np.sin(2 * np.pi * np.cumsum(50 + 75 * np.exp(-t * 11)) / SR) * np.exp(-t * 7) * np.minimum(t / .006, 1)
    for _ in range(90):                                         # bubbles and drops: short tones that rise
        a = rng.uniform(.1, dur * .8); i = int(a * SR); m = min(int(.07 * SR), n - i); q = t[:m]; fq = rng.uniform(350, 1900)
        y[i:i + m] += rng.uniform(.05, .3) * np.exp(-a * 1.1) * np.sin(2 * np.pi * (fq * q + fq * 2.2 * q ** 2)) * np.exp(-q * rng.uniform(45, 90)) * np.minimum(q / .002, 1)
    y *= np.minimum((dur - t) / .3, 1); y = _room(y, 1.1, .5, rng, .012); return y / np.abs(y).max()


def plop(dur=0.9, seed=7):
    """Pebble into the water of a clay pot: short click, hollow drop whose pitch rises, small splash, pot echo."""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for a, f, g, k in ((.0, 330, 1.0, 16), (.075, 520, .55, 22), (.16, 410, .3, 20)):      # main cavity and two after-drops
        i = int(a * SR); q = t[:n - i]; y[i:] += g * np.sin(2 * np.pi * (f * q + f * 1.5 * np.minimum(q, .12) ** 2 * 2)) * np.exp(-q * k) * np.minimum(q / .004, 1)
    w = _band(rng.standard_normal(n), [(200, -14), (900, 0), (3500, -3), (9000, -16), (20000, -40)]); y += .22 * w / w.std() * np.minimum(t / .008, 1) * np.exp(-t * 17)
    y = _room(y, .55, .6, rng, .006); return y / np.abs(y).max()


def make(name, dur=None, seed=None): return {"roar": roar, "growl": growl, "splash": splash, "plop": plop}[name](**{k: v for k, v in (("dur", dur), ("seed", seed)) if v})
