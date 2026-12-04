import numpy as np
SR=48000
rng=np.random.default_rng(7)
# ---------------- synth helpers ----------------
def env_exp(n, tau, att=0.004):
    t = np.arange(n) / SR
    return np.minimum(1, t / att) * np.exp(-t / tau)

def lp(x, a):  # one-pole low-pass, a in (0,1]
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s += a * (x[i] - s); y[i] = s
    return y

def lp_fast(x, k):
    k = max(1, int(k)); return np.convolve(x, np.ones(k) / k, mode="same")

def add(buf, sig, t0, g=1.0):
    i = int(t0 * SR)
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), len(buf) - i)
    if n > 0: buf[i:i + n] += sig[:n] * g

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def pluck(f, dur=0.45, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for h, a in ((1, 1), (2, .45 * bright), (3, .22 * bright), (4, .12 * bright), (5, .06 * bright)):
        s += a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * (5 + 4 * h))
    return s * np.minimum(1, t / 0.003)

def kick():
    n = int(0.32 * SR); t = np.arange(n) / SR
    f = 48 + 90 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(1.6 * np.sin(ph) * np.exp(-t * 9)) * 0.9 + 0.15 * rng.standard_normal(n) * np.exp(-t * 300)

def clap():
    n = int(0.25 * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n); bp = lp_fast(nz, 3) - lp_fast(nz, 14)
    e = np.exp(-t * 22) + 0.6 * np.exp(-((t - 0.012) % 0.011) * 400) * (t < 0.035)
    return bp * e * 0.9

def hat(open_=False):
    n = int((0.18 if open_ else 0.06) * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n); hp = nz - lp_fast(nz, 3)
    return hp * np.exp(-t * (18 if open_ else 70)) * 0.5

def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in freqs:
        for d in (-0.7, 0, 0.7):
            ph = rng.random() * 6.28
            s += np.sin(2 * np.pi * (f + d) * t + ph) + 0.3 * np.sin(4 * np.pi * (f + d) * t + ph)
    e = np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.4).clip(0, 1)
    return lp_fast(s * e, 18) / (len(freqs) * 3)

def bass(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return np.tanh(1.3 * s) * np.minimum(1, t / 0.006) * np.exp(-t * 3.2)

# ---------------- SFX ----------------
def sfx_pop(f=900):
    n = int(0.16 * SR); t = np.arange(n) / SR
    ff = f * (1 + 0.6 * np.exp(-t * 40)); ph = 2 * np.pi * np.cumsum(ff) / SR
    return np.sin(ph) * np.exp(-t * 30) * np.minimum(1, t / 0.002) * 0.55

def sfx_blip(f=1600):
    n = int(0.07 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 60) * 0.3

def sfx_whoosh(dur=0.65, up=True):
    n = int(dur * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    sweep = (t / dur) if up else (1 - t / dur)
    a = 0.02 + 0.25 * sweep ** 1.5
    y = lp(nz, 0.0)  if False else None
    # filter dengan koefisien berubah (blok)
    y = np.zeros(n); s = 0.0
    for i in range(0, n, 64):
        blk = nz[i:i + 64]; c = a[i]
        for j, v in enumerate(blk):
            s += c * (v - s); y[i + j] = s
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return y / (np.abs(y).max() + 1e-9) * e * 0.35

def sfx_chime(notes=(88, 95), gap=0.09):
    out = np.zeros(int(1.4 * SR))
    for k, m in enumerate(notes):
        n = int(1.2 * SR); t = np.arange(n) / SR; f = hz(m)
        s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)
             + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12)) * np.exp(-t * 3.2) * np.minimum(1, t / 0.002)
        add(out, s, k * gap, 0.32)
    return out

def sfx_error():
    n = int(0.42 * SR); t = np.arange(n) / SR
    sq = np.sign(np.sin(2 * np.pi * 185 * t)) * 0.5 + np.sin(2 * np.pi * 185 * t)
    trem = (np.sin(2 * np.pi * 18 * t) > -0.2).astype(float)
    return lp_fast(sq, 6) * trem * np.exp(-t * 4) * np.minimum(1, t / 0.005) * 0.22

def sfx_riser(dur=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 300 + 900 * (t / dur) ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    nz = rng.standard_normal(n); hp = nz - lp_fast(nz, 4)
    return (0.25 * np.sin(ph) + 0.25 * hp) * (t / dur) ** 2 * 0.6

def sfx_click():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (rng.standard_normal(n) * np.exp(-t * 250) * 0.4 + np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * 0.3)

def sfx_impact():
    n = int(1.2 * SR); t = np.arange(n) / SR
    f = 40 + 70 * np.exp(-t * 12); ph = 2 * np.pi * np.cumsum(f) / SR
    nz = rng.standard_normal(n)
    return np.tanh(2 * np.sin(ph)) * np.exp(-t * 3.5) * 0.6 + lp_fast(nz, 6) * np.exp(-t * 7) * 0.25

