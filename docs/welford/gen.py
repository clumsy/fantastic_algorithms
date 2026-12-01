import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

DATA = [4, 7, 13, 16]


def naive(xs):
    s = s2 = 0.0
    for x in xs:
        s += x; s2 += x * x
    n = len(xs)
    return (s2 - s * s / n) / (n - 1)


def welford(xs):
    n, mean, m2 = 0, 0.0, 0.0
    rows = []
    for x in xs:
        n += 1
        d = x - mean
        mean += d / n
        m2 += d * (x - mean)
        rows.append((n, x, d, mean, m2))
    return m2 / (n - 1), rows


def two_pass(xs):
    mu = sum(xs) / len(xs)
    return sum((x - mu) ** 2 for x in xs) / (len(xs) - 1)


# relative error against offset
W, H, L, B = 560, 280, 70, 46
s = SVG(W, H)
offsets = [10 ** e for e in range(0, 17)]
px = lambda e: L + e / 16 * (W - L - 20)
LOGMIN, LOGMAX = -17, 2
py = lambda v: H - B - (v - LOGMIN) / (LOGMAX - LOGMIN) * (H - B - 20)


def err(f, off):
    xs = [off + x for x in DATA]
    v = f(xs)
    e = abs(v - 30) / 30
    return math.log10(max(e, 1e-17)), v


s.line(L, H - B, W - 10, H - B, arrow=False)
s.line(L, H - B, L, 12, arrow=False)
for e in range(0, 17, 2):
    s.text(px(e), H - B + 18, f"10^{e}" if e else "1", size=11, raw=False)
for v in range(LOGMIN + 1, LOGMAX + 1, 4):
    s.text(L - 8, py(v) + 4, f"1e{v}", size=11, anchor="end")
s.text((L + W) / 2, H - 6, "offset added to 4, 7, 13, 16", size=13, italic=True)
s.text(L + 4, 10, "relative error of the variance", size=13, italic=True, anchor="start")
s.line(L, py(0), W - 10, py(0), color="gray", dash=True, arrow=False)
s.text(W - 12, py(0) - 5, "100% wrong", anchor="end", size=11, color="gray")
series = [("naive Σx² − (Σx)²/n", naive, "red"), ("Welford", lambda xs: welford(xs)[0], "blue")]
print("offset naive welford")
for name, f, col in series:
    pts = [(e, err(f, 10 ** e)[0]) for e in range(0, 17)]
    s.path("M" + " L".join(f"{px(e)},{py(min(v, LOGMAX))}" for e, v in pts), color=col, arrow=False)
    for e, v in pts:
        s.circle(px(e), py(min(v, LOGMAX)), 2.5, stroke=col, fill="white")
for e in range(0, 17, 2):
    print(f"1e{e}", naive([10 ** e + x for x in DATA]), welford([10 ** e + x for x in DATA])[0])
s.text(px(9.6), py(-4), "naive Σx² − (Σx)²/n", color="red", size=13, anchor="start")
s.text(px(9), py(-15.2), "Welford", color="blue", size=13, anchor="start")
s.save("img/error.svg")

# step table for the plain data
v, rows = welford(DATA)
CWs = [40, 50, 90, 80, 80]
hdr = ["n", "x", "x − old mean", "mean", "M2"]
s = SVG(sum(CWs) + 30, 30 + 26 * (len(rows) + 1))
x = 15
for c, h in enumerate(hdr):
    s.text(x + CWs[c] / 2, 24, h, italic=True, size=14)
    x += CWs[c]
s.line(15, 32, 15 + sum(CWs), 32, arrow=False)
for r, (n, xv, d, mean, m2) in enumerate(rows):
    x, y = 15, 30 + 26 * (r + 1)
    for c, val in enumerate([n, xv, f"{d:g}", f"{mean:g}", f"{m2:g}"]):
        s.text(x + CWs[c] / 2, y + 12, val, size=14, color="blue" if c == 4 else "black")
        x += CWs[c]
s.save("img/steps.svg")
print("rows", rows, "variance", v, "two-pass", two_pass(DATA))
