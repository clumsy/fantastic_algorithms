"""Barnsley's fern from 150,000 chaos-game points, binned into cells, each cell coloured by the map that most often
placed a point there: the fern is the union of four smaller copies of itself (stem, main body, left and right
leaflets). Right: the fern's bounding box (gray) and its images under the four maps."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(3)
M = [[0, 0, 0, 0.16, 0, 0, 0.01], [0.85, 0.04, -0.04, 0.85, 0, 1.6, 0.85], [0.2, -0.26, 0.23, 0.22, 0, 1.6, 0.07], [-0.15, 0.28, 0.26, 0.24, 0, 0.44, 0.07]]
COL = ["brown", "#2a8a2a", "blue", "red"]
cum = []; s_ = 0
for m in M: s_ += m[6]; cum.append(s_)
R = 16                                       # cells per unit
x = y = 0.0; cells = {}
for i in range(150020):
    r = random.random(); k = next(j for j, c in enumerate(cum) if r <= c)
    a, b, c, d, e, f, _ = M[k]; x, y = a * x + b * y + e, c * x + d * y + f
    if i >= 20:
        key = (int((x + 2.2) * R), int(y * R)); cells.setdefault(key, [0, 0, 0, 0])[k] += 1
s = SVG(520, 260)
X = lambda v: 20 + (v + 2.2) * 22 * 1.05
Y = lambda v: 245 - v * 22 * 1.05
C = 23.1 / R                                 # pixels per cell
best = {key: max(range(4), key=lambda t: cnt[t]) for key, cnt in cells.items()}
for j in sorted({j for _, j in best}):           # one rectangle per run of same-coloured cells in a row
    row = sorted(i for i, jj in best if jj == j); start = prev = row[0]
    for i in row[1:] + [None]:
        if i is not None and i == prev + 1 and best[(i, j)] == best[(start, j)]: prev = i; continue
        s.parts.append(f'<rect x="{20 + start * C:.1f}" y="{245 - (j + 1) * C:.1f}" width="{(prev - start + 1) * C + 0.4:.1f}" height="{C + 0.6:.1f}" fill="{COL[best[(start, j)]]}"/>')
        if i is not None: start = prev = i
box = [(-2.2, 0), (2.7, 0), (2.7, 10), (-2.2, 10)]
OX, OY, SC = 290, 245, 21
P = lambda p: (OX + (p[0] + 2.2) * SC, OY - p[1] * SC)
s.path("M" + " L".join(f"{P(p)[0]:.1f},{P(p)[1]:.1f}" for p in box) + " Z", color="gray", arrow=False)
for k, (a, b, c, d, e, f, _) in enumerate(M):
    img = [(a * px + b * py + e, c * px + d * py + f) for px, py in box]
    s.path("M" + " L".join(f"{P(p)[0]:.1f},{P(p)[1]:.1f}" for p in img) + " Z", color=COL[k], arrow=False, sw=1.6)
s.text(OX + 2.45 * SC, 258, "the box and its four images", size=11, color="gray")
s.save("img/fern.svg")
print(len(cells))
