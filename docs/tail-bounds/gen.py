"""bounds: the chance of at least a heads in 100 flips of a fair coin, for a from 50 to 80, on a log scale, exactly and as
bounded by Markov (mean / a), Chebyshev (variance / distance^2) and Hoeffding (exp(-2 n t^2))."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG, Plain

n = 100
exact = lambda a: sum(math.comb(n, k) for k in range(a, n + 1)) / 2 ** n
curves = {"the truth": (exact, "black"), "Markov": (lambda a: 50 / a, "gray"), "Chebyshev": (lambda a: min(1, 25 / (a - 50) ** 2) if a > 50 else 1, "blue"),
          "Hoeffding": (lambda a: math.exp(-2 * n * ((a - 50) / n) ** 2), "red")}
for name, (f, _) in curves.items():
    for a in range(50, 81): assert exact(a) <= f(a) + 1e-15, (name, a)
X0, Y0, W, H, LOW = 84, 16, 300, 200, -10
px = lambda a: X0 + W * (a - 50) / 30
py = lambda v: Y0 + H * math.log10(v) / LOW
s = SVG(486, 270)
for e, word in ((0, "1"), (-2, "1 in 100"), (-4, "10,000"), (-6, "a million"), (-8, "100 million")):
    s.line(X0, py(10 ** e), X0 + W, py(10 ** e), color="#dddddd", arrow=False)
    s.text(X0 - 6, py(10 ** e) + 5, Plain(word), size=14, color="gray", anchor="end")
for a in (50, 60, 70, 80): s.text(px(a), Y0 + H + 20, Plain(str(a)), size=16, color="gray")
s.text(X0 + W / 2, Y0 + H + 42, "heads, or more", size=16, color="gray")
for name, (f, col) in curves.items():
    s.path("M" + " L".join(f"{px(a):.1f},{py(f(a)):.1f}" for a in range(50, 81)), color=col, arrow=False, sw=2.6 if col == "black" else 1.8)
    s.text(px(80) + 6, py(f(80)) + (0 if name != "the truth" else 8), name, size=16, color=col, anchor="start")
s.save("img/bounds.svg")
