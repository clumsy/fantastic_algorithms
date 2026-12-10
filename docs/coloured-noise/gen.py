"""colours: white, pink, brown and violet noise made by spectral synthesis (random phases, amplitudes 1/f^(beta/2)),
one row each: 512 samples of the signal on the left and its averaged power spectrum on log-log axes on the right,
where each colour is a straight line of slope -beta. Pure Python, with a small recursive FFT."""
import sys, math, cmath, random
sys.path.insert(0, "../tools")
from svg import SVG

def fft(a, sign=-1):
    n = len(a)
    if n == 1: return a[:]
    e, o = fft(a[0::2], sign), fft(a[1::2], sign)
    w = [cmath.exp(sign * 2j * math.pi * k / n) * o[k] for k in range(n // 2)]
    return [e[k] + w[k] for k in range(n // 2)] + [e[k] - w[k] for k in range(n // 2)]
def synth(n, beta, rnd):
    X = [0j] * n
    for f in range(1, n // 2 + 1):
        X[f] = f ** (-beta / 2) * rnd.gauss(0, 1) * cmath.exp(2j * math.pi * rnd.random())
        if f < n - f: X[n - f] = X[f].conjugate()
        else: X[f] = complex(X[f].real, 0)
    x = [v.real / n for v in fft(X, +1)]
    m = sum(x) / n; sd = math.sqrt(sum((v - m) ** 2 for v in x) / n)
    return [(v - m) / sd for v in x]
def spectrum(x, seg=256):
    P = [0.0] * (seg // 2 + 1); c = 0
    for s in range(0, len(x) - seg + 1, seg // 2):
        w = [x[s + t] * math.sin(math.pi * t / seg) ** 2 for t in range(seg)]
        X = fft([complex(v) for v in w])
        for f in range(seg // 2 + 1): P[f] += abs(X[f]) ** 2
        c += 1
    return [p / c for p in P]
def slope(P, lo=2, hi=100):
    xs = [math.log(f) for f in range(lo, hi + 1)]; ys = [math.log(P[f]) for f in range(lo, hi + 1)]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return -sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
rnd = random.Random(11)
rows = [("white", 0, "#555555"), ("pink", 1, "#d0457a"), ("brown", 2, "#8b5a2b"), ("violet", -2, "#7a3db8")]
s = SVG(740, 4 * 90 + 50)
for r, (name, beta, col) in enumerate(rows):
    x = synth(8192, beta, rnd); P = spectrum(x); b = slope(P)
    assert abs(b - beta) < 0.25, (name, b)
    y0 = 20 + r * 90
    s.text(20, y0 + 40, name, size=13, anchor="start", color=col)
    s.text(20, y0 + 56, f"β = {beta}", size=11, anchor="start", color="gray")
    seg = x[:512]; lo, hi = min(seg), max(seg)
    s.path("M" + " L".join(f"{90 + 300 * t / 511:.1f},{y0 + 70 - 60 * (v - lo) / (hi - lo):.1f}" for t, v in enumerate(seg)), color=col, arrow=False)
    lp = {f: math.log10(P[f]) for f in range(2, 129)}; mid = sum(lp.values()) / len(lp)
    X1 = 440; DEC = 13                             # the same scale in every row: 13 pixels per factor of ten in power
    s.rect(X1, y0 + 6, 200, 68, stroke="#dddddd")
    s.path("M" + " L".join(f"{X1 + 200 * (math.log10(f) - math.log10(2)) / (math.log10(128) - math.log10(2)):.1f},{y0 + 40 - DEC * (lp[f] - mid):.1f}" for f in range(2, 129)), color=col, arrow=False)
    s.text(X1 + 206, y0 + 44, f"slope {-b:.2f}", size=11, color="gray", anchor="start")
s.text(240, 4 * 90 + 32, "512 samples", size=11, color="gray")
s.text(540, 4 * 90 + 32, "power against frequency, log-log, same scale", size=11, color="gray")
s.save("img/colours.svg")
print("ok")
