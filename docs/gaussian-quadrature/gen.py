"""The Legendre polynomial P_5 with its roots, the Gauss points, and their weights as stems;
then the error of Gauss, Simpson and the trapezoid rule on e^x over [0, 1] against the
number of evaluations."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG


def legendre(n, x):
    p0, p1 = 1.0, x
    for k in range(2, n + 1):
        p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
    return p1, n * (x * p1 - p0) / (x * x - 1)


def nodes(n):
    x, w = [0.0] * n, [0.0] * n
    for i in range((n + 1) // 2):
        z = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(100):
            p, d = legendre(n, z)
            z -= p / d
            if abs(p / d) < 1e-15:
                break
        d = legendre(n, z)[1]
        x[i], x[n - 1 - i] = -z, z
        w[i] = w[n - 1 - i] = 2 / ((1 - z * z) * d * d)
    return x, w


# panel 1: P_5 and the weights
n = 5
X, W = nodes(n)
s = SVG(480, 262)
L, R, Y0, SY, WY = 40, 440, 90, 60, 182          # x in [-1, 1] -> [L, R]; y -> Y0 - SY * y
px = lambda x: L + (x + 1) / 2 * (R - L)
s.line(L, Y0, R, Y0, color="gray", arrow=False)
for t in (-1, 0, 1):
    s.line(px(t), Y0 - 3, px(t), Y0 + 3, color="gray", arrow=False)
    if t:
        s.text(px(t), Y0 + SY + 14, t, size=11, color="gray")
pts = [(-1 + 2 * k / 400) for k in range(401)]
d = "M" + " L".join(f"{px(t):.1f},{Y0 - SY * legendre(n, t)[0] if abs(t) < 1 else Y0 - SY * (1 if t > 0 else -1):.1f}" for t in pts)
s.path(d, color="black", arrow=False, sw=1.2)
s.text(R - 6, Y0 - SY - 6, "P\u2085(x)", size=12, anchor="end", italic=True)
for x, w in zip(X, W):
    s.line(px(x), Y0, px(x), WY, color="#999999", dash=True, arrow=False)
    s.line(px(x), WY, px(x), WY + 50 * w, color="blue", arrow=False, sw=3)
    s.circle(px(x), Y0, 4, stroke="red", fill="red")
    s.text(px(x), WY + 50 * w + 13, f"{w:.3f}", size=10, color="blue")
s.text(14, 254, "the 5 Gauss points are the roots of P\u2085 (red); the stems are their weights (blue), which add up to 2", anchor="start", size=11, color="gray")
s.save("img/nodes.svg")

# panel 2: error against evaluations, log scale
f, want = math.exp, math.e - 1


def gauss(k):
    x, w = nodes(k)
    return 0.5 * sum(wi * f(0.5 + 0.5 * xi) for xi, wi in zip(x, w))


def trap(m):                              # m evaluations, m - 1 intervals
    h = 1 / (m - 1)
    return h * ((f(0) + f(1)) / 2 + sum(f(i * h) for i in range(1, m - 1)))


def simp(m):                              # m odd evaluations
    k = m - 1; h = 1 / k
    return h / 3 * (f(0) + f(1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, k)))


FLOOR = 1e-16
err = lambda v: max(abs(v - want), FLOOR)
series = [("Gauss", "blue", [(m, err(gauss(m))) for m in range(1, 13)]),
          ("Simpson", "red", [(m, err(simp(m))) for m in range(3, 26, 2)]),
          ("trapezoid", "black", [(m, err(trap(m))) for m in range(2, 26)])]
s = SVG(480, 304)
L, R, T, B = 60, 450, 20, 250
gx = lambda m: L + (m - 1) / 24 * (R - L)
gy = lambda e: T + (math.log10(e) - 0) / (-16) * (B - T)
s.line(L, B, R, B, color="gray", arrow=False)
s.line(L, T, L, B, color="gray", arrow=False)
for p in range(0, -17, -4):
    s.line(L - 3, gy(10 ** p), L, gy(10 ** p), color="gray", arrow=False)
    s.text(L - 6, gy(10 ** p) + 4, f"1e{p}" if p else "1", size=10, color="gray", anchor="end")
for m in (1, 5, 10, 15, 20, 25):
    s.text(gx(m), B + 14, m, size=10, color="gray")
s.text((L + R) / 2, B + 30, "evaluations of e\u02e3 on [0, 1]", size=11, color="gray")
s.text(16, (T + B) / 2, "error", size=11, color="gray")
for i, (name, c, pts) in enumerate(series):
    s.path("M" + " L".join(f"{gx(m):.1f},{gy(e):.1f}" for m, e in pts), color=c, arrow=False, sw=1.5)
    for m, e in pts:
        s.circle(gx(m), gy(e), 2.5, stroke=c, fill=c)
    s.line(L + 110 * i, 288, L + 110 * i + 20, 288, color=c, arrow=False, sw=1.5)
    s.text(L + 110 * i + 26, 292, name, size=12, color=c, anchor="start")
s.save("img/errors.svg")
print("gauss 5:", err(gauss(5)), "simpson 5:", err(simp(5)), "trap 5:", err(trap(5)))
print("gauss reaches", min(m for m, e in series[0][2] if e <= 1e-15))
