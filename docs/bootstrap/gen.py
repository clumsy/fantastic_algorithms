"""hist: one sample of 30 values from an exponential distribution (waiting times with mean 10 minutes), and the 2,000 bootstrap medians, each
from 30 values drawn from the sample with replacement; the middle 95% (red) is the percentile interval."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG
s = [7]
def rnd():
    s[0] = (s[0] * 1103515245 + 12345) % 2147483648; return (s[0] + 0.5) / 2147483648
a = [-math.log(rnd()) for _ in range(30)]
def med(x): x = sorted(x); return (x[14] + x[15]) / 2
def q(xs, p): h = (len(xs) - 1) * p; i = int(h); return xs[i] + (h - i) * (xs[i + 1] - xs[i]) if i + 1 < len(xs) else xs[i]
boot = sorted(med([a[int(rnd() * 30)] for _ in range(30)]) for _ in range(2000))
lo, hi, m = q(boot, 0.025), q(boot, 0.975), med(a)
print("median", round(m, 3), "interval", round(lo, 3), round(hi, 3), "true", round(math.log(2), 3))
assert lo < math.log(2) < hi
S = SVG(620, 276)
X = lambda v: 40 + v * 360
for v in a: S.circle(X(v), 30, 4, stroke="gray", fill="gray")
S.text(310, 60, "30 waiting times", size=16)
bins = [0] * 60
for v in boot: bins[min(59, int(v / 1.5 * 60))] += 1
top = max(bins)
for i, c in enumerate(bins):
    x0, x1 = X(i * 1.5 / 60), X((i + 1) * 1.5 / 60)
    mid = (i + 0.5) * 1.5 / 60
    col = "red" if lo <= mid <= hi else "gray"
    S.rect(x0, 230 - 140 * c / top, x1 - x0 - 1, 140 * c / top, stroke=col, fill="#ffe5e5" if col == "red" else "#eeeeee")
for v, t in ((lo, f"{10 * lo:.1f}"), (hi, f"{10 * hi:.1f}")): S.line(X(v), 80, X(v), 232, color="red", dash=True, arrow=False); S.text(X(v), 76, t, size=16, color="red")
S.line(X(math.log(2)), 90, X(math.log(2)), 232, color="blue", arrow=False, sw=2); S.text(X(math.log(2)) + 4, 100, "the truth: 6.9", size=16, color="blue", anchor="start")
S.line(40, 232, X(1.5), 232, arrow=False); [S.text(X(t), 250, f"{10 * t:g}", size=15) for t in (0, 0.5, 1, 1.5)]
S.text(310, 271, "minutes; the middle 95% of 2,000 draws in red", size=16)
S.save("img/hist.svg")
