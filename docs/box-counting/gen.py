"""Box counting on the Koch curve: the boxes of side 1/8 and 1/32 that the curve touches (left, two panels), and
log N(eps) against log2(1/eps) for eps = 1/4 to 1/512 (right), whose slope is the box-counting dimension, close to
log 4 / log 3 = 1.262."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG


def koch(level):
    pts = [(0.0, 0.3), (1.0, 0.3)]
    for _ in range(level):
        out = []
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            dx, dy = (bx - ax) / 3, (by - ay) / 3
            p, q = (ax + dx, ay + dy), (ax + 2 * dx, ay + 2 * dy)
            c, s_ = math.cos(math.pi / 3), math.sin(math.pi / 3)
            out += [(ax, ay), p, (p[0] + dx * c - dy * s_, p[1] + dx * s_ + dy * c), q]
        out.append(pts[-1]); pts = out
    return pts


pts = koch(7)
def boxes(k): return {(min(k - 1, int(x * k)), min(k - 1, int(y * k))) for x, y in pts}
s = SVG(560, 220)
for panel, k in enumerate((8, 32)):
    x0, y0, W = 10 + panel * 180, 10, 170
    for i, j in boxes(k):
        s.rect(x0 + i * W / k, y0 + W - (j + 1) * W / k, W / k, W / k, stroke="blue", fill="#dde6ff", sw=0.5)
    s.path("M" + " L".join(f"{x0 + x * W:.1f},{y0 + W - y * W:.1f}" for x, y in pts[::3]), color="black", arrow=False, sw=0.8)
    s.text(x0 + W / 2, 205, f"eps = 1/{k}: {len(boxes(k))} boxes", size=11, color="gray")
data = [(e, len(boxes(2 ** e))) for e in range(2, 10)]
X = lambda e: 400 + (e - 2) * 20
lo, hi = math.log2(data[0][1]), math.log2(data[-1][1])
Y = lambda c: 180 - (math.log2(c) - lo) / (hi - lo) * 160
n = len(data); sx = sum(e for e, _ in data); sy = sum(math.log2(c) for _, c in data)
sxx = sum(e * e for e, _ in data); sxy = sum(e * math.log2(c) for e, c in data)
slope = (n * sxy - sx * sy) / (n * sxx - sx * sx); icpt = (sy - slope * sx) / n
s.line(X(2), Y(2 ** (icpt + slope * 2)), X(9), Y(2 ** (icpt + slope * 9)), color="red", arrow=False, dash=True)
for e, c in data:
    s.circle(X(e), Y(c), 3, stroke="blue", fill="blue")
s.text(X(5.5), 205, "log2(1/eps) from 2 to 9", size=11, color="gray")
s.text(X(2), 30, f"slope {slope:.3f}", size=12, color="red", anchor="start")
s.text(X(2), 46, "log 4 / log 3 = 1.262", size=11, color="gray", anchor="start")
s.save("img/koch.svg")
print(slope)
