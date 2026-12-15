"""funnel: five independent running estimates of pi from random points (4 times the fraction inside the quarter
circle), against the number of points on a log scale from 10 to 100,000, inside the band pi +- 1.96 sigma / sqrt(n)
with sigma = 4 sqrt(p (1 - p)), p = pi / 4, the 95% range the central limit theorem predicts."""
import sys, math, random
sys.path.insert(0, "../tools")
from svg import SVG

sigma = 4 * math.sqrt(math.pi / 4 * (1 - math.pi / 4))
X0, Y0, W, H = 60, 30, 520, 220
lx = lambda n: X0 + W * (math.log10(n) - 1) / 4
yv = lambda v: Y0 + H / 2 - (v - math.pi) * H / 1.6
s = SVG(640, 300)
up = [(n, math.pi + 1.96 * sigma / math.sqrt(n)) for n in [10 ** (1 + k / 40) for k in range(161)]]
lo = [(n, math.pi - 1.96 * sigma / math.sqrt(n)) for n, _ in up]
clip = lambda v: max(math.pi - 0.8, min(math.pi + 0.8, v))
band = "M" + " L".join(f"{lx(n):.1f},{yv(clip(v)):.1f}" for n, v in up) + " L" + " L".join(f"{lx(n):.1f},{yv(clip(v)):.1f}" for n, v in reversed(lo)) + " Z"
s.parts.append(f'<path d="{band}" fill="#dde6ff" stroke="none"/>')
s.line(X0, yv(math.pi), X0 + W, yv(math.pi), color="blue", dash=True, arrow=False)
s.text(X0 + W + 6, yv(math.pi) + 4, "π", size=13, color="blue", anchor="start")
rng = random.Random(3)
inside_band = 0
for run in range(5):
    hits, pts = 0, []
    for n in range(1, 100001):
        x, y = rng.random(), rng.random(); hits += x * x + y * y <= 1
        if n >= 10 and (n < 100 or n % max(1, n // 60) == 0): pts.append((n, 4 * hits / n))
    inside_band += abs(4 * hits / 100000 - math.pi) <= 1.96 * sigma / math.sqrt(100000)
    s.path("M" + " L".join(f"{lx(n):.1f},{yv(clip(v)):.1f}" for n, v in pts), color=["black", "red", "#2a8a2a", "#996600", "purple"][run], arrow=False)
for k in range(1, 6):
    s.line(lx(10 ** k), Y0 + H, lx(10 ** k), Y0 + H + 4, color="gray", arrow=False)
    s.text(lx(10 ** k), Y0 + H + 17, f"{10 ** k:,}", size=10, color="gray")
for v in (math.pi - 0.5, math.pi + 0.5):
    s.text(X0 - 6, yv(v) + 4, f"{v:.2f}", size=10, color="gray", anchor="end")
s.text(X0 + W / 2, Y0 + H + 34, "points n (log scale)", size=11, color="gray")
s.text(X0 + W - 4, Y0 + 14, "band: π ± 1.96 σ / √n", size=11, color="blue", anchor="end")
s.save("img/funnel.svg")
print("sigma", sigma, "runs ending inside the band", inside_band)

# buffon's needle: needles of length l = 1 dropped on boards of width d = 1 cross a line with probability
# 2 / pi, so pi is about 2 * drops / crossings. 40 needles drawn from a fixed seed; 100,000 counted.
rng = random.Random(7)
def drop():
    y, t = rng.uniform(0, 1), rng.uniform(0, math.pi)
    return y, t, math.floor(y - math.sin(t) / 2) != math.floor(y + math.sin(t) / 2)
N = 100_000
hits = sum(drop()[2] for _ in range(N))
est = 2 * N / hits
assert abs(est - math.pi) < 0.03, est
def scene(seed):
    rng, out, c = random.Random(seed), [], 0
    for _ in range(40):
        x, yy = rng.uniform(X0 + 25, X0 + 495), rng.uniform(Y0 + U / 2, Y0 + (ROWS - 0.5) * U)
        t = rng.uniform(0, math.pi)
        dx, dy = math.cos(t) * U / 2, math.sin(t) * U / 2
        cross = math.floor((yy - dy - Y0) / U) != math.floor((yy + dy - Y0) / U)
        out.append((x, yy, dx, dy, cross)); c += cross
    return out, c
U, X0, Y0, ROWS = 50, 40, 20, 5
seed = next(k for k in range(1000) if scene(k)[1] == 25)     # 2 * 40 / 25 = 3.2: a typical small sample
needles, c = scene(seed); n = len(needles)
s = SVG(600, 340)
for k in range(ROWS + 1):
    s.line(X0, Y0 + k * U, X0 + 520, Y0 + k * U, color="#999999", arrow=False, sw=1.5)
for x, yy, dx, dy, cross in needles:
    s.line(x - dx, yy - dy, x + dx, yy + dy, color="red" if cross else "blue", arrow=False, sw=2)
s.text(300, 300, f"{n} needles, {c} cross a crack (red): π ≈ 2 · {n} / {c} = {2 * n / c:.2f}", size=17)
s.text(300, 326, f"{N:,} drops: π ≈ {est:.3f}", size=17, color="gray")
s.save("img/buffon.svg")
print("buffon", n, c, est)
