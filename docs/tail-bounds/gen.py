"""bounds: P(X >= a) for X binomial with n = 1,000 and p = 0.1 (mean 100), on a log scale for a from 100 to 200,
exactly and as bounded by Markov (mean / a), Chebyshev (variance / (a - mean)^2) and Chernoff
(exp(-mu delta^2 / (2 + delta)) with a = (1 + delta) mu). Each bound is above the truth; Chernoff falls
exponentially like the truth, the others only polynomially."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

n, p = 1000, 0.1
mu, var = n * p, n * p * (1 - p)
def exact(a):
    k0 = math.ceil(a)
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * math.log(p) + (n - j) * math.log1p(-p)) for j in range(k0, n + 1))
curves = {
    "exact": (lambda a: exact(a), "black"),
    "Markov": (lambda a: min(1, mu / a), "#999999"),
    "Chebyshev": (lambda a: min(1, var / (a - mu) ** 2) if a > mu else 1, "blue"),
    "Chernoff": (lambda a: min(1, math.exp(-mu * (a / mu - 1) ** 2 / (1 + a / mu))), "red"),
}
xs = [100 + i for i in range(0, 101)]
for name, (f, _) in curves.items():
    for a in xs[5::5]: assert exact(a) <= f(a) + 1e-15, (name, a)
X0, Y0, W, H, LMIN = 60, 25, 500, 220, -20
px = lambda a: X0 + W * (a - 100) / 100
py = lambda v: Y0 + H * (-max(LMIN, math.log10(max(v, 1e-300)))) / -LMIN
s = SVG(680, 290)
for e in range(0, LMIN - 1, -5):
    s.line(X0, py(10 ** e), X0 + W, py(10 ** e), color="#dddddd", arrow=False)
    s.text(X0 - 6, py(10 ** e) + 4, "1" if e == 0 else f'10<tspan baseline-shift="super" font-size="7">−{-e}</tspan>', size=10, color="gray", anchor="end", raw=True)
for a in (100, 125, 150, 175, 200): s.text(px(a), Y0 + H + 16, a, size=10, color="gray")
s.text(X0 + W / 2, Y0 + H + 32, "threshold a (the mean is 100)", size=11, color="gray")
for name, (f, col) in curves.items():
    pts = [(a, f(a)) for a in xs if f(a) >= 10 ** LMIN]
    s.path("M" + " L".join(f"{px(a):.1f},{py(v):.1f}" for a, v in pts), color=col, arrow=False, sw=2.5 if name == "exact" else 1.5)
    a, v = pts[-1]
    s.text(min(px(a), X0 + W) + 6, py(v) + 4, name, size=12, color=col, anchor="start")
s.save("img/bounds.svg")
print({k: f"{f(200):.2e}" for k, (f, _) in curves.items()})
