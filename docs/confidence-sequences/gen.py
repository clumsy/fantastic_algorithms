"""stream: one run of 2,000 coin flips with true mean 0.5. The fixed 95% interval (red), recomputed after every flip,
drifts off the true mean at some point; the 95% confidence sequence (blue) stays around it the whole time."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG
def run(seed, T=2000, p=0.5, alpha=0.05, G=201):
    s = [seed]
    def rnd(): s[0] = (s[0] * 1103515245 + 12345) % 2147483648; return (s[0] + 0.5) / 2147483648
    ms = [i / (G - 1) for i in range(G)]; up = [0.0] * G; dn = [0.0] * G
    tot, sq, mean, rows = 0.0, 0.25, 0.5, []
    for t in range(1, T + 1):
        x = 1.0 if rnd() < p else 0.0
        v = sq / t; lam = math.sqrt(2 * math.log(2 / alpha) / (v * t * math.log(t + 1)))
        for i, m in enumerate(ms):
            up[i] += math.log(1 + min(lam, 0.5 / max(m, 1e-12)) * (x - m)); dn[i] += math.log(1 - min(lam, 0.5 / max(1 - m, 1e-12)) * (x - m))
        tot += x; sq += (x - mean) ** 2; mean = (0.5 + tot) / (t + 1)
        if t >= 10:
            ins = [m for i, m in enumerate(ms) if math.log(0.5 * math.exp(up[i]) + 0.5 * math.exp(dn[i])) < math.log(1 / alpha)]
            c = tot / t; h = 1.96 * math.sqrt(max(c * (1 - c), 1e-12) / t)
            rows.append((t, ins[0] - 0.005, ins[-1] + 0.005, c - h, c + h))
    return rows
for seed in range(1, 200):
    rows = run(seed)
    miss = [r for r in rows if r[0] >= 30 and not (r[3] <= 0.5 <= r[4])]
    ok = all(r[1] <= 0.5 <= r[2] for r in rows)
    if miss and ok: break
print("seed", seed, "fixed interval misses at", len(miss), "times, first", miss[0][0])
S = SVG(660, 320)
X = lambda t: 50 + math.log10(t / 10) / math.log10(200) * 590; Y = lambda v: 150 - (v - 0.5) * 520
pts = [r for r in rows if r[0] >= 10]
band = [(X(t), Y(min(0.78, hi))) for t, lo, hi, *_ in pts] + [(X(t), Y(max(0.22, lo))) for t, lo, hi, *_ in reversed(pts)]
S.parts.append('<polygon points="%s" fill="#dde6ff" stroke="none"/>' % " ".join(f"{x:.1f},{y:.1f}" for x, y in band))
for v in (0.3, 0.4, 0.5, 0.6, 0.7): S.line(50, Y(v), 640, Y(v), color="black" if v == 0.5 else "gray", dash=v != 0.5, arrow=False, sw=2 if v == 0.5 else 1); S.text(44, Y(v) + 5, str(v), size=13, anchor="end")
fx = [r for r in rows if r[0] >= 30]
S.path("M" + " L".join(f"{X(r[0]):.1f},{Y(r[3]):.1f}" for r in fx), color="red", arrow=False, sw=1.4)
S.path("M" + " L".join(f"{X(r[0]):.1f},{Y(r[4]):.1f}" for r in fx), color="red", arrow=False, sw=1.4)
for t in (10, 100, 1000, 2000): S.text(X(t), 292, str(t), size=13)
S.text(345, 312, "flips seen (log scale); blue: confidence sequence, red: fixed 95% interval; true mean 0.5", size=13)
S.save("img/stream.svg")
