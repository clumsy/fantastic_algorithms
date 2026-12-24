"""band: one dataset, the cubic fitted on the training points (grey), the calibration points (blue) and the band of
half-width q around the fit. scores: the 19 calibration scores sorted, the 18th (red) is q, k = ceil(20 * 0.9)."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

s = [20260]
def rnd():
    s[0] = (s[0] * 1103515245 + 12345) % 2147483648; return (s[0] + 0.5) / 2147483648
def gauss(): return math.sqrt(-2 * math.log(1 - rnd())) * math.cos(2 * math.pi * rnd())
def data(n):
    out = []
    for _ in range(n):
        x = rnd(); out.append((x, math.sin(2 * math.pi * x) + 0.5 * x + (0.1 + 0.4 * x) * gauss()))
    return out
def fit(pts, deg):
    m = deg + 1; A = [[0.0] * m for _ in range(m)]; b = [0.0] * m
    for x, y in pts:
        p = [x ** j for j in range(m)]
        for r in range(m):
            b[r] += p[r] * y
            for c in range(m): A[r][c] += p[r] * p[c]
    M = [A[i] + [b[i]] for i in range(m)]
    for c in range(m):
        piv = max(range(c, m), key=lambda r: abs(M[r][c])); M[c], M[piv] = M[piv], M[c]
        for r in range(m):
            if r != c: f = M[r][c] / M[c][c]; M[r] = [M[r][k] - f * M[c][k] for k in range(m + 1)]
    return [M[i][m] / M[i][i] for i in range(m)]
ev = lambda c, x: sum(cj * x ** j for j, cj in enumerate(c))
train, calib = data(30), data(19)
coef = fit(train, 3)
scores = sorted(abs(y - ev(coef, x)) for x, y in calib)
k = math.ceil(20 * 0.9); q = scores[k - 1]
assert k == 18
print("q", round(q, 3), "scores", [round(v, 2) for v in scores])

S = SVG(660, 290)
X = lambda x: 30 + x * 330; Y = lambda y: 145 - y * 62
xs = [i / 100 for i in range(101)]
band = [(X(x), Y(ev(coef, x) + q)) for x in xs] + [(X(x), Y(ev(coef, x) - q)) for x in reversed(xs)]
S.parts.append('<polygon points="%s" fill="#dde6ff" stroke="none"/>' % " ".join(f"{a:.1f},{b:.1f}" for a, b in band))
S.path("M" + " L".join(f"{X(x):.1f},{Y(ev(coef, x)):.1f}" for x in xs), color="black", arrow=False, sw=2)
for x, y in train: S.circle(X(x), Y(y), 3.2, stroke="gray", fill="gray")
for x, y in calib: S.circle(X(x), Y(y), 3.6, stroke="blue", fill="white", sw=1.6)
S.text(195, 280, "training (grey), calibration (blue), band ±q", size=14)
bw, x0, base, top = 13, 395, 240, max(scores)
for i, v in enumerate(scores):
    h = 200 * v / top; col = "red" if i == k - 1 else "gray"
    S.rect(x0 + i * bw, base - h, bw - 3, h, stroke=col, fill="#ffe5e5" if i == k - 1 else "#eeeeee")
S.line(x0 - 4, base - 200 * q / top, x0 + 19 * bw + 2, base - 200 * q / top, color="red", dash=True, arrow=False)
S.text(x0 + 9.5 * bw, 262, Tex(r"19 scores $|y - \hat y|$, sorted"), size=14)
S.text(x0 + 9.5 * bw, 280, f"the 18th: q = {q:.2f}", size=14, color="red")
S.save("img/band.svg")
