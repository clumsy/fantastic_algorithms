"""priorities: the points of the six invoices, and the bar at the points of the first one that isn't kept."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

AMOUNT, DRAWN = dict(A=90, B=40, C=10, D=8, E=6, F=6), dict(A=0.6, B=0.5, C=0.8, D=0.2, E=0.3, F=0.9)
points = {n: a / DRAWN[n] for n, a in AMOUNT.items()}
order = sorted(points, key=points.get, reverse=True)
kept, bar = order[:3], points[order[3]]
assert kept == ["A", "B", "D"] and round(bar, 6) == 20 and sum(max(AMOUNT[n], bar) for n in kept) == 150
B, C, X0 = 250, 80, 34
s = SVG(X0 + 6 * C + 10, 290)
H = lambda v: v * 1.42
for k, (n, p) in enumerate(points.items()):
    on = n in kept; x = X0 + k * C + 14
    s.rect(x, B - H(p), C - 28, H(p), stroke="blue" if on else "#999999", fill="#dde6ff" if on else "#eeeeee", sw=2)
    s.text(x + C / 2 - 14, B - H(max(p, bar)) - 9, Plain(f"{p:.1f}".rstrip("0").rstrip(".") if p != 150 else "150"), size=19, color="blue" if on else "gray")
    s.text(x + C / 2 - 14, B + 26, Plain(n), size=20)
s.line(X0 - 24, B - H(bar), X0 + 6 * C, B - H(bar), color="darkorange", dash=True, arrow=False, sw=2.6)
s.text(X0 + 6 * C - 2, B - H(bar) - 34, Plain("the bar"), size=19, color="darkorange", anchor="end")
s.line(X0 - 24, B, X0 + 6 * C, B, color="gray", arrow=False)
s.save("img/priorities.svg")
