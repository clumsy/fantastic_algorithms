"""steps: the right half of the bell curve under eight steps of equal area, in centimetres above 170, and the four darts of the post."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

f = lambda x: math.exp(-x * x / 2)
tail = lambda r: math.sqrt(math.pi / 2) * math.erfc(r / math.sqrt(2))
N = 8


def build(r):                                     # the edges of the steps from the bottom up, if the lowest ends at r
    v, xs = r * f(r) + tail(r), [r]
    for _ in range(N - 1):
        y = f(xs[-1]) + v / xs[-1]
        if y >= 1: break
        xs.append(math.sqrt(-2 * math.log(y)))
    return v, xs, f(xs[-1]) + v / xs[-1]


lo, hi = 1.0, 4.0                                 # find r so that the top step ends just at the peak
for _ in range(200):
    mid = (lo + hi) / 2; v, xs, top = build(mid)
    if len(xs) >= N: hi = mid                     # an eighth edge fits in below the peak
    else: lo = mid
v, xs, _ = build(hi); xs = xs[:N - 1]
length = [v / f(xs[0])] + xs                      # the lowest one counts with everything further out
ys = [0] + [f(x) for x in xs] + [1.0]
assert [round(10 * x, 1) for x in length] == [27.1, 23.4, 19.8, 17.2, 14.9, 12.6, 10.3, 7.4]
safe = sum((length + [0])[i + 1] / length[i] for i in range(N)) / N
assert round(100 * safe) == 73
DARTS = [(5, 0.40, 0.5), (2, 0.70, 0.5), (7, 0.90, 0.2), (3, 0.95, 0.8)]
res = []
for i, share, h in DARTS:
    x = length[i - 1] * share; y = ys[i - 1] + h * (ys[i] - ys[i - 1]); res.append((x, y, "at once" if x < (length + [0])[i] else "under" if y < f(x) else "above"))
assert [(round(10 * x, 1), w) for x, _, w in res] == [(5.9, "at once"), (16.4, "at once"), (9.2, "under"), (18.8, "above")]
X = lambda x: 40 + 128 * x; Y = lambda y: 22 + 290 * (1 - y)
s = SVG(X(3.5) + 10, 350)
for i in range(N):
    yb, yt = Y(ys[i]), Y(ys[i + 1]); w = xs[0] if i == 0 else length[i]; inner = xs[0] if i == 0 else (length + [0])[i + 1]
    s.rect(X(0), yt, X(inner) - X(0), yb - yt, stroke="none", fill="#dde6ff"); s.rect(X(0), yt, X(w) - X(0), yb - yt, stroke="blue", sw=1.2)
    if i in (0, 1, 2, 4, 6): s.text(X(0) - 12, (yb + yt) / 2 + 6, Plain(str(i + 1)), size=15, color="gray", anchor="end")
pts = [(t / 50, f(t / 50)) for t in range(0, 176)]
s.path("M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts), color="black", arrow=False, sw=2)
s.line(X(0), Y(0), X(3.5), Y(0), color="black", arrow=False, sw=1.2)
for x in (0, 1, 2, 3): s.text(X(x), Y(0) + 22, Plain(str(170 + 10 * x)), size=16, color="gray")
for x, y, w in res:
    if w == "above": s.line(X(x) - 6, Y(y) - 6, X(x) + 6, Y(y) + 6, color="darkorange", arrow=False, sw=2.6); s.line(X(x) - 6, Y(y) + 6, X(x) + 6, Y(y) - 6, color="darkorange", arrow=False, sw=2.6)
    else: c = "blue" if w == "at once" else "darkorange"; s.circle(X(x), Y(y), 5, stroke=c, fill=c)
s.text(X(1.9), Y(0.8), Plain("blue: done at once"), size=16, color="blue", anchor="start"); s.text(X(1.9), Y(0.72), Plain("orange: look at the curve"), size=16, color="darkorange", anchor="start")
s.save("img/steps.svg")
