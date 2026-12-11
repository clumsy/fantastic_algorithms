"""ratios: 60 random points in 500 dimensions projected by random Gaussian matrices to k = 20, 80 and 320
dimensions; histograms of the ratio projected distance / original distance over all 1,770 pairs. The spread
shrinks like 1/sqrt(k); the dashed lines mark the band 1 +- 0.3."""
import sys, math, random
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(4)
N, d = 60, 500
X = [[rnd.gauss(0, 1) for _ in range(d)] for _ in range(N)]
def proj(k, seed):
    r = random.Random(seed); s = 1 / math.sqrt(k)
    A = [[r.gauss(0, 1) * s for _ in range(d)] for _ in range(k)]
    return [[sum(a * b for a, b in zip(row, x)) for row in A] for x in X]
def dist(a, b): return math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b)))
D = [[dist(X[i], X[j]) for j in range(N)] for i in range(N)]
ks = [20, 80, 320]; cols = ["#d63031", "#e67e22", "#2962ff"]
s = SVG(720, 300)
X0, Y0, W, H = 40, 30, 450, 220
lo, hi, B = 0.4, 1.6, 60
px = lambda r: X0 + (r - lo) / (hi - lo) * W
s.line(X0, Y0 + H, X0 + W, Y0 + H, color="gray", arrow=False)
for t in [0.5, 1.0, 1.5]:
    s.line(px(t), Y0 + H, px(t), Y0 + H + 5, color="gray", arrow=False); s.text(px(t), Y0 + H + 18, f"{t:g}", size=11, color="gray")
for t in [0.7, 1.3]: s.line(px(t), Y0, px(t), Y0 + H, color="gray", dash=True, arrow=False)
s.text(X0 + W / 2, Y0 + H + 36, "projected distance ÷ original distance, all 1,770 pairs", size=12, color="gray")
stats = []
hists = []
for k, col in zip(ks, cols):
    Y = proj(k, k)
    rs = [dist(Y[i], Y[j]) / D[i][j] for i in range(N) for j in range(i + 1, N)]
    h = [0] * B
    for r in rs:
        b = int((r - lo) / (hi - lo) * B)
        if 0 <= b < B: h[b] += 1
    hists.append((h, col)); stats.append((k, min(rs), max(rs), sum(1 for r in rs if abs(r - 1) > 0.3)))
top = max(max(h) for h, _ in hists)
for h, col in hists:
    pts = [f"{X0},{Y0 + H}"]
    for b, v in enumerate(h):
        y = Y0 + H - v / top * (H - 10)
        pts += [f"{X0 + b * W / B:.1f},{y:.1f}", f"{X0 + (b + 1) * W / B:.1f},{y:.1f}"]
    pts.append(f"{X0 + W},{Y0 + H}")
    s.parts.append(f'<polyline points="{" ".join(pts)}" fill="{col}" fill-opacity="0.15" stroke="{col}" stroke-width="1.5"/>')
TX = 510
for i, (k, mn, mx, out) in enumerate(stats):
    y = 60 + 50 * i
    s.text(TX, y, f"k = {k}", size=13, color=cols[i], anchor="start")
    s.text(TX, y + 18, f"range {mn:.2f} to {mx:.2f}, {out} outside ±0.3", size=11, color="gray", anchor="start")
s.text(TX, 230, "from d = 500 dimensions", size=12, color="gray", anchor="start")
s.save("img/ratios.svg")
print(stats)
