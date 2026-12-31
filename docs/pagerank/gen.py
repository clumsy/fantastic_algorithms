"""ranks: a small web of eight pages drawn with areas proportional to PageRank (d = 0.85). Page C is linked from four
pages; page F has a single incoming link, from C, and ranks almost as high, far above B with its two links from
smaller pages."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

names = "ABCDEFGH"
pos = {"A": (60, 60), "B": (60, 200), "C": (220, 130), "D": (150, 250), "E": (300, 260), "F": (400, 120), "G": (470, 240), "H": (520, 60)}
E = [("A", "C"), ("B", "C"), ("D", "C"), ("E", "C"), ("C", "F"), ("F", "H"), ("H", "A"), ("G", "E"), ("E", "D"), ("A", "B"), ("G", "H"), ("D", "B")]
n = len(names); idx = {c: i for i, c in enumerate(names)}
out = [[] for _ in range(n)]
for a, b in E: out[idx[a]].append(idx[b])
r = [1 / n] * n
for _ in range(200):
    nx = [0.15 / n] * n; dang = 0
    for i in range(n):
        if out[i]:
            for j in out[i]: nx[j] += 0.85 * r[i] / len(out[i])
        else: dang += r[i]
    r = [v + 0.85 * dang / n for v in nx]
s = SVG(580, 320)
for a, b in E:
    (x1, y1), (x2, y2) = pos[a], pos[b]; ra, rb = 8 + 90 * math.sqrt(r[idx[a]] / math.pi), 8 + 90 * math.sqrt(r[idx[b]] / math.pi)
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    s.line(x1 + ux * ra, y1 + uy * ra, x2 - ux * (rb + 2), y2 - uy * (rb + 2), color="gray", sw=1.2)
for c, (x, y) in pos.items():
    rr = 8 + 90 * math.sqrt(r[idx[c]] / math.pi)
    s.circle(x, y, rr, stroke="#2962ff", fill="#e8eeff", sw=1.5)
    s.text(x, y + 6, c, size=18, color="#2962ff")
    s.text(x, y - rr - 7 if c in "AH" else y + rr + 19, f"{r[idx[c]]:.2f}", size=17, color="gray")
s.save("img/ranks.svg")
print([round(v, 3) for v in r])
