"""coverage: the exact probability that a nominal 95% interval for a proportion contains the true p, for n = 40
trials and every p from 0.005 to 0.995: Wald (red) falls far below near 0 and 1, Wilson (blue) hovers around 95%,
Clopper-Pearson (green) never goes below."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG
n, z = 40, 1.96
def pmf(p): return [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
def cdf(k, p): return sum(pmf(p)[:k + 1])
def wald(x): q = x / n; h = z * math.sqrt(q * (1 - q) / n); return q - h, q + h
def wilson(x):
    q = x / n; d = 1 + z * z / n; c = (q + z * z / (2 * n)) / d; h = z * math.sqrt(q * (1 - q) / n + z * z / (4 * n * n)) / d; return c - h, c + h
def solve(f, t):
    lo, hi = 0.0, 1.0
    for _ in range(50):
        m = (lo + hi) / 2
        if f(m) > t: lo = m
        else: hi = m
    return (lo + hi) / 2
def cp(x):
    lo = 0.0 if x == 0 else solve(lambda p: cdf(x - 1, p), 0.975)
    hi = 1.0 if x == n else solve(lambda p: cdf(x, p), 0.025)
    return lo, hi
I = {name: [f(x) for x in range(n + 1)] for name, f in (("wald", wald), ("wilson", wilson), ("cp", cp))}
ps = [i / 200 for i in range(1, 200)]
cov = {name: [sum(pr for x, pr in enumerate(pmf(p)) if I[name][x][0] <= p <= I[name][x][1]) for p in ps] for name in I}
print({k: (round(min(v), 3), round(sum(v) / len(v), 3)) for k, v in cov.items()})
assert min(cov["cp"]) >= 0.95 - 1e-9 and min(cov["wald"]) < 0.5
S = SVG(660, 320)
X = lambda p: 50 + p * 580; Y = lambda c: 250 - (c - 0.8) / 0.2 * 230
for c in (0.8, 0.85, 0.9, 0.95, 1.0):
    S.line(50, Y(c), 630, Y(c), color="gray", dash=c == 0.95, arrow=False); S.text(44, Y(c) + 5, f"{c:.0%}", size=15, anchor="end")
for name, col in (("wald", "red"), ("wilson", "blue"), ("cp", "darkgreen")):
    S.path("M" + " L".join(f"{X(p):.1f},{Y(max(0.8, c)):.1f}" for p, c in zip(ps, cov[name])), color=col, arrow=False, sw=1.4)
for p in (0, 0.25, 0.5, 0.75, 1): S.text(X(p), 272, f"{p:.0%}", size=15)
S.text(340, 293, "the true share, with 40 tries", size=16)
S.text(150, 316, "the usual formula", size=16, color="red"); S.text(330, 316, "Wilson", size=16, color="blue"); S.text(490, 316, "Clopper-Pearson", size=16, color="darkgreen")
S.save("img/coverage.svg")
