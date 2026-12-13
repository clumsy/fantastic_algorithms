"""runs: a scanline fill from the seed (star) inside a region bounded by dark walls. Each horizontal run of the region is
filled in one go (blue, with its outline); every run above or below gets one seed, so the fill pushes runs instead of
pixels."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

G = ["##############",
     "#....#.......#",
     "#....#..###..#",
     "#.........#..#",
     "###.####..#..#",
     "#.....#...#..#",
     "#.###.#.###..#",
     "#.....#......#",
     "##############"]
H, W = len(G), len(G[0]); seed = (3, 3)
fill = set(); todo = [seed]; runs = []
while todo:
    i, j = todo.pop()
    if (i, j) in fill or G[i][j] == "#": continue
    l = r = j
    while G[i][l - 1] == "." and (i, l - 1) not in fill: l -= 1
    while G[i][r + 1] == "." and (i, r + 1) not in fill: r += 1
    for k in range(l, r + 1): fill.add((i, k))
    runs.append((i, l, r))
    for a in (i - 1, i + 1):
        inrun = False
        for k in range(l, r + 1):
            o = G[a][k] == "." and (a, k) not in fill
            if o and not inrun: todo.append((a, k))
            inrun = o
c = 30
s = SVG(W * c + 20, H * c + 20)
for i in range(H):
    for j in range(W):
        f = "#37474f" if G[i][j] == "#" else "#dde6ff" if (i, j) in fill else "white"
        s.rect(10 + j * c, 10 + i * c, c, c, stroke="#bbbbbb", fill=f, sw=0.5)
for i, l, r in runs: s.rect(10 + l * c + 2, 10 + i * c + 2, (r - l + 1) * c - 4, c - 4, stroke="#2962ff", fill="none", sw=2)
s.text(10 + seed[1] * c + c / 2, 10 + seed[0] * c + c / 2 + 7, "★", size=20, color="#d63031")
s.save("img/runs.svg")
print(len(runs), len(fill))
