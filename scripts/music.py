"""Backsound korporat optimis (sintesis penuh, bebas royalti). Alur mengikuti energi adegan.
energy adegan: -1 mereda, 1 ringan, 1.5 sedang, 2 penuh."""
import numpy as np

SR = 48000
rng = np.random.default_rng(11)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def lpf(x, fc, order=2):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / fc) ** (2 * order)), len(x))


def hpf(x, fc, order=2):
    return x - lpf(x, fc, order)


def piano(m, dur, vel=.7):
    n = int((dur + .5) * SR)
    t = np.arange(n) / SR
    f = hz(m)
    s = np.zeros(n)
    for h in range(1, 9):
        fh = f * h * np.sqrt(1 + .00035 * h * h)
        if fh > 9000:
            break
        a = np.exp(-.62 * (h - 1) * (1.45 - vel)) / h ** .35
        for d in (-.35, .4):
            s += a * .5 * np.sin(2 * np.pi * (fh + d) * t + rng.random() * 6.28) * np.exp(-t * (.9 + .55 * h) * (f / 260) ** .45)
    k = lpf(rng.standard_normal(int(.03 * SR)), 1200) * np.exp(-np.arange(int(.03 * SR)) / SR * 160)
    s[:len(k)] += k * .25
    return s * np.minimum(1, t / .004) * np.clip((dur + .5 - t) / .45, 0, 1) * vel


def gtr(m, dur=.5, damp=.986, bright=2600):
    p = int(round(SR / hz(m)))
    n = int(dur * SR)
    y = np.zeros(n + p)
    ex = lpf(rng.standard_normal(p * 4), bright)[:p]
    y[:p] = ex / np.abs(ex).max()
    for i in range(p, n + p, p):
        seg = y[i - p:i]
        k = min(p, n + p - i)
        y[i:i + k] = (damp * .5 * (seg + np.roll(seg, 1)))[:k]
    t = np.arange(n) / SR
    return y[:n] * np.exp(-t * 5.5) * np.minimum(1, t / .002)


def pad(ms, dur):
    n = int((dur + .8) * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for m in ms:
        for d in (-.9, -.3, .35, .95):
            ph = rng.random() * 6.28
            out[:, 0 if d < 0 else 1] += sum(np.sin(2 * np.pi * (hz(m) * h + d * h * .6) * t + ph * h) / h ** 1.5 for h in range(1, 6))
    e = np.minimum(1, t / .5) ** 1.5 * np.clip((dur + .8 - t) / .8, 0, 1)
    return out * e[:, None] / (len(ms) * 4)


def bass(m, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)
    return np.tanh(1.2 * s) * np.minimum(1, t / .008) * np.exp(-t * 1.6) * np.clip((dur - t) / .04, 0, 1)


def kick():
    t = np.arange(int(.3 * SR)) / SR
    ph = 2 * np.pi * np.cumsum(46 + 70 * np.exp(-t * 32)) / SR
    return np.sin(ph) * np.exp(-t * 11) + lpf(rng.standard_normal(len(t)), 2500) * np.exp(-t * 220) * .15


def snap():
    t = np.arange(int(.22 * SR)) / SR
    x = rng.standard_normal(len(t))
    return (lpf(x, 3600) - lpf(x, 1100)) * (np.exp(-t * 42) + .25 * np.exp(-t * 16))


def shaker():
    t = np.arange(int(.09 * SR)) / SR
    return hpf(rng.standard_normal(len(t)), 6000) * np.sin(np.pi * np.clip(t / .08, 0, 1)) ** 1.6


CH = [(50, [57, 62, 66, 69], 38), (57, [57, 61, 64, 69], 33), (47, [59, 62, 66, 69], 35), (55, [59, 62, 67, 69], 31)]
GA = [[62, 69, 66, 69, 74, 69, 66, 69], [61, 69, 64, 69, 73, 69, 64, 69], [62, 71, 66, 71, 74, 71, 66, 71], [62, 71, 67, 71, 74, 71, 67, 71]]
MEL = [[(0, 78, 1.5), (1.5, 76, .5), (2, 74, 2)], [(0, 76, 1.5), (1.5, 73, .5), (2, 69, 2)], [(0, 74, 1), (1, 76, 1), (2, 78, 2)], [(0, 81, 1.5), (1.5, 78, .5), (2, 76, 2)]]


def reverb(x, dur, wet):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    out = np.zeros_like(x)
    nf = 1 << int(np.ceil(np.log2(len(x) + n)))
    for c in (0, 1):
        ir = hpf(lpf(rng.standard_normal(n), 5200) * np.exp(-tt * 6.9 / dur) * np.minimum(1, tt / .012), 220)
        ir /= np.sqrt((ir ** 2).sum())
        out[:, c] = np.fft.irfft(np.fft.rfft(x[:, c], nf) * np.fft.rfft(ir, nf), nf)[:len(x)]
    return x + out * wet


def compose(total, scenes, end_bar, bpm=104, key=0):
    """scenes = [{'t': detik, 'energy': x}], end_bar = bar akor penutup. -> array stereo"""
    bt = 60 / bpm
    bar = 4 * bt
    N = int((total + 3) * SR)

    def put(b, s, t0, g=1., pan=0.):
        i = max(0, int(t0 * SR))
        n = min(len(s), N - i)
        if n > 0:
            a = (pan + 1) * np.pi / 4
            b[i:i + n, 0] += s[:n] * g * np.cos(a) * 1.414
            b[i:i + n, 1] += s[:n] * g * np.sin(a) * 1.414

    def level(b):
        t = (b + .5) * bar
        e = 1
        for s in scenes:
            if s['t'] <= t:
                e = s['energy']
        return e

    half = end_bar / 2
    dr, gt, pn, pd, bs = (np.zeros((N, 2)) for _ in range(5))
    K, SN, SH = kick(), snap(), shaker()
    G = {m: gtr(m + key) for row in GA for m in row}
    duck = np.ones(N)
    shape = 1 - .28 * np.exp(-np.arange(int(.28 * SR)) / SR * 13)
    for b in range(end_bar):
        t0 = b * bar
        root, ch, low = CH[b % 4]
        lv = level(b)
        prev = level(b - 1) if b else lv
        i = int(t0 * SR)
        p = pad([root + key] + [m + key for m in ch], bar) * .55
        n = min(len(p), N - i)
        pd[i:i + n] += p[:n]
        for k, m in enumerate([root] + ch):
            put(pn, piano(m + key, bar * .95, .72 if lv >= 2 else .62), t0 + k * .009, .20, -.25 + .12 * k)
        if lv >= 1.5:
            for m in ch[1:]:
                put(pn, piano(m + key, bt * 1.4, .55), t0 + 2.5 * bt, .11, .1)
        if lv != -1 or prev == -1:
            for k, m in enumerate(GA[b % 4]):
                v = (.30 if k % 2 == 0 else .21) * (1 if lv != -1 else .7)
                tt = max(0, t0 + k * bt / 2 + rng.normal(0, .003))
                put(gt, G[m], tt, v, -.35)
                put(gt, G[m], tt + bt * .75, v * .28, .45)
        if lv >= 1:
            for q, d in (((0, 1.4), (1.5, .45), (2, 1.4), (3.5, .45)) if lv >= 1.5 else ((0, 1.9), (2, 1.9))):
                put(bs, bass(low + key, bt * d), t0 + q * bt, .30)
            for q in ((0, 2) if lv < 2 else (0, 1.5, 2)):
                put(dr, K, t0 + q * bt, .55 if q != 1.5 else .32)
                j = int((t0 + q * bt) * SR)
                duck[j:j + len(shape)] = np.minimum(duck[j:j + len(shape)], shape[:len(duck[j:j + len(shape)])])
            if lv >= 1.5:
                for q in (1, 3):
                    put(dr, SN, t0 + q * bt, .30, .08)
            s = bt / 2 if lv >= 1.5 else bt
            for k in range(8 if lv >= 1.5 else 4):
                put(dr, SH, t0 + k * s, .10 if k % 2 else .06, .3)
        else:
            put(bs, bass(low + key, bar * .95), t0, .18)
        if lv >= 2 and b >= half:
            for q, m, d in MEL[b % 4]:
                put(pn, piano(m + key, d * bt, .6), t0 + q * bt, .13, .2)
        if b + 1 == end_bar or (level(b + 1) >= 2 and lv <= 1):
            t = np.arange(int(bar * SR)) / SR
            put(dr, hpf(rng.standard_normal(len(t)), 3500) * (t / bar) ** 3, t0, .05)
    te = end_bar * bar
    for k, m in enumerate((38, 50, 57, 62, 66, 69, 74)):
        put(pn, piano(m + key, 3.4, .75), te + k * .012, .22, -.3 + .1 * k)
    p = pad([m + key for m in (50, 57, 62, 66, 69)], 2.6) * .6
    i = int(te * SR)
    n = max(0, min(len(p), N - i))
    pd[i:i + n] += p[:n]
    put(dr, K, te, .6)
    put(bs, bass(38 + key, 2.4), te, .3)

    def eq(x, fn, fc):
        return np.stack([fn(x[:, 0], fc), fn(x[:, 1], fc)], 1)
    gt = reverb(eq(gt, hpf, 180), 1.4, .22)
    pn = reverb(eq(eq(pn, hpf, 110), lpf, 6500), 2.0, .30)
    pd = reverb(eq(eq(pd, hpf, 160), lpf, 3200), 2.4, .35) * duck[:, None]
    bs = eq(bs, lpf, 900) * duck[:, None]
    dr = reverb(dr, .7, .08)
    mix = (dr * .7 + gt * 1.35 + pn * 1.1 + pd * .95 + bs * .6)[:int(total * SR)]
    return np.tanh(mix / np.abs(mix).max() * 1.5) / np.tanh(1.5) * .85
