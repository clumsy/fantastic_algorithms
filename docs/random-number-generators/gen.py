"""planes: left, 4,000 triples of RANDU outputs as points in the unit cube, seen edge-on to the planes
9x - 6y + z = k: they fall on 15 lines. Middle, the same view of xoshiro128** triples: an even cloud. Right, pairs
of the low 4 bits of consecutive outputs of a 32-bit LCG: only 16 of the 256 cells ever occur."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

M32 = 0xffffffff
def randu(seed=1):
    x = seed | 1
    while True:
        x = (65539 * x) & 0x7fffffff; yield x / 2 ** 31
def splitmix32(seed):
    x = seed & M32
    while True:
        x = (x + 0x9e3779b9) & M32; z = x
        z = ((z ^ (z >> 16)) * 0x85ebca6b) & M32; z = ((z ^ (z >> 13)) * 0xc2b2ae35) & M32
        yield (z ^ (z >> 16)) & M32
def rotl(x, k): return ((x << k) | (x >> (32 - k))) & M32
def xoshiro(seed=1):
    g = splitmix32(seed); s = [next(g) for _ in range(4)]
    while True:
        r = (rotl((s[1] * 5) & M32, 7) * 9) & M32; t = (s[1] << 9) & M32
        s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 11)
        yield r / 2 ** 32
def lcg(seed=1):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) & M32; yield x

n = (9, -6, 1); nn = math.sqrt(sum(c * c for c in n)); u1 = [c / nn for c in n]
v = (2, 3, 0); u2 = [n[1] * v[2] - n[2] * v[1], n[2] * v[0] - n[0] * v[2], n[0] * v[1] - n[1] * v[0]]
l2 = math.sqrt(sum(c * c for c in u2)); u2 = [c / l2 for c in u2]
assert abs(sum(a * b for a, b in zip(n, v))) < 1e-12
def proj(g, count):
    pts = []
    for _ in range(count):
        p = (next(g), next(g), next(g))
        pts.append((sum(a * b for a, b in zip(p, u2)), sum(a * b for a, b in zip(p, u1))))
    return pts
A = proj(randu(), 4000); B = proj(xoshiro(), 4000)
ks = set()
g = randu()
for _ in range(4000):
    a, b, c = next(g), next(g), next(g); ks.add(round(9 * a - 6 * b + c))
assert len(ks) <= 15, ks

s = SVG(760, 300)
def panel(pts, X, title, col):
    xs = [p[0] for p in pts + A + B]; ys = [p[1] for p in pts + A + B]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    px, py = 0.03 * (x1 - x0), 0.03 * (y1 - y0); x0 -= px; x1 += px; y0 -= py; y1 += py
    W = H = 210; Y = 50
    s.rect(X, Y, W, H, stroke="gray")
    for (a, b) in pts:
        s.parts.append(f'<circle cx="{X + (a - x0) / (x1 - x0) * W:.1f}" cy="{Y + H - (b - y0) / (y1 - y0) * H:.1f}" r="0.9" fill="{col}"/>')
    s.text(X + W / 2, 35, title, size=12)
panel(A, 20, f"RANDU triples: {len(ks)} planes, seen edge-on", "#d63031")
panel(B, 270, "xoshiro128** triples, same view", "#2962ff")
# low 4 bits of consecutive LCG outputs
g = lcg(); prev = next(g) & 15; cells = set()
for _ in range(5000):
    x = next(g) & 15; cells.add((prev, x)); prev = x
assert len(cells) == 16, len(cells)
X, Y, C = 520, 50, 210 / 16
s.rect(X, Y, 210, 210, stroke="gray")
for (a, b) in cells: s.rect(X + a * C, Y + 210 - (b + 1) * C, C, C, stroke="none", fill="#27ae60")
s.text(X + 105, 35, "LCG low 4 bits, pairs", size=12)
s.text(X + 105, 280, f"{len(cells)} of 256 pairs ever occur", size=12, color="gray")
s.text(145, 280, "9x − 6y + z is a whole number", size=12, color="gray")
s.text(375, 280, "no structure at this scale", size=12, color="gray")
s.save("img/planes.svg")
print(len(ks), len(cells))
