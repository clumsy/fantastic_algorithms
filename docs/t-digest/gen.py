import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG

DELTA = 40
k = lambda q: DELTA / (2 * math.pi) * math.asin(2 * q - 1)
rng = random.Random(3)
xs = sorted(rng.random() for _ in range(20000))
N = len(xs)
cents, cur, q_left = [], [xs[0], 1], 0.0
k_left = k(0)
for x in xs[1:]:
    q_right = (q_left * N + cur[1] + 1) / N
    if k(min(q_right, 1)) - k_left <= 1:
        cur[0] += (x - cur[0]) / (cur[1] + 1); cur[1] += 1
    else:
        cents.append(cur); q_left += cur[1] / N; k_left = k(q_left); cur = [x, 1]
cents.append(cur)
W, H, L, B = 560, 260, 50, 40
s = SVG(W, H)
px = lambda q: L + q * (W - L - 20)
maxw = max(c[1] for c in cents)
py = lambda w: H - B - w / maxw * (H - B - 30)
s.line(L, H - B, W - 10, H - B, arrow=False); s.line(L, H - B, L, 20, arrow=False)
q = 0
for m, w in cents:
    x1, x2 = px(q), px(q + w / N)
    s.rect(x1, py(w), max(x2 - x1, 0.6), py(0) - py(w), stroke="blue", fill="#dfe6ff", sw=0.6)
    q += w / N
for v in [0, 0.25, 0.5, 0.75, 1]:
    s.text(px(v), H - B + 18, f"{v:g}", size=12)
s.text((L + W) / 2, H - 6, "quantile", size=13, italic=True)
s.text(L + 6, 16, f"points per centroid, δ = {DELTA}: {len(cents)} centroids for {N:,} points", size=13, italic=True, anchor="start")
s.save("img/centroids.svg")
print(len(cents), cents[0][1], cents[len(cents) // 2][1])
