"""The places for one to five measurements, with dots as large as they count; then how many digits
are right for e^x over [0, 1] with straight lines, Simpson and Gauss."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain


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


# places: one to five measurements, the area of a dot is how much it counts
s = SVG(560, 262)
for n in range(1, 6):
    y = 26 + (n - 1) * 47; X, W = nodes(n)
    s.line(70, y, 520, y, color="#999999", arrow=False)
    s.text(40, y + 7, Plain(str(n)), size=20, color="gray")
    for x, w in zip(X, W): s.circle(295 + 225 * x, y, 13 * math.sqrt(w), stroke="blue", fill="#dde6ff", sw=1.8)
assert abs(nodes(2)[0][1] - 1 / math.sqrt(3)) < 1e-12
for x, t in ((70, "\u22121"), (295, "0"), (520, "1")): s.text(x, 254, Plain(t), size=18, color="gray")
s.save("img/places.svg")

# errors: how many digits are right after so many measurements of e^x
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
          ("straight lines", "black", [(m, err(trap(m))) for m in range(2, 26)])]
s = SVG(560, 330)
L, R, T, B = 118, 540, 18, 262
gx = lambda m: L + (m - 1) / 24 * (R - L)
gy = lambda e: T + math.log10(e) / -16 * (B - T)
s.line(L, B, R, B, color="gray", arrow=False)
s.line(L, T, L, B, color="gray", arrow=False)
for p in range(0, 17, 4):
    s.line(L - 4, gy(10 ** -p), L, gy(10 ** -p), color="gray", arrow=False)
    s.text(L - 10, gy(10 ** -p) + 6, Plain(f"{p} digits" if p else "wrong"), size=17, color="gray", anchor="end")
for m in (1, 5, 10, 15, 20, 25):
    s.text(gx(m), B + 22, Plain(str(m)), size=17, color="gray")
s.text((L + R) / 2, B + 50, Plain("measurements"), size=18, color="gray")
for (name, c, pts), (x, y) in zip(series, ((250, 205), (400, 156), (430, 52))):
    s.path("M" + " L".join(f"{gx(m):.1f},{gy(e):.1f}" for m, e in pts), color=c, arrow=False, sw=2)
    for m, e in pts:
        s.circle(gx(m), gy(e), 3.2, stroke=c, fill=c)
    s.text(x, y, Plain(name), size=18, color=c)
s.save("img/errors.svg")
