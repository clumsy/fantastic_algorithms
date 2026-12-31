"""rounds: the cards 4, 3, 2, 1 for two lamps, one round for the right lamp and one for the left; sums are blue, differences orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

cols = [[4, 3, 2, 1]]
for d in (1, 2):
    f = cols[-1][:]
    for i in range(4):
        if not i & d: f[i], f[i | d] = cols[-1][i] + cols[-1][i | d], cols[-1][i] - cols[-1][i | d]
    cols.append(f)
assert cols[1:] == [[7, 1, 3, 1], [10, 2, 4, 0]]
X, Y = (130, 290, 450), lambda i: 56 + i * 50
s = SVG(490, 236)
for k, w in enumerate(("cards", "right lamp", "left lamp")): s.text(X[k], 22, Plain(w), size=17, color="gray")
for i, w in enumerate(("nothing", "right", "left", "both")): s.text(18, Y(i) + 7, Plain(w), size=18, anchor="start")
for k, d in enumerate((1, 2)):
    for i in range(4):
        lo, hi = i & ~d, i | d
        for src in (lo, hi):
            dst = i; dx, dy = X[k + 1] - X[k], Y(dst) - Y(src); t = 25 / (dx * dx + dy * dy) ** 0.5
            s.line(X[k] + dx * t, Y(src) + dy * t, X[k + 1] - dx * t, Y(dst) - dy * t, color="darkorange" if i & d else "blue", sw=1.8)
for k, f in enumerate(cols):
    for i, v in enumerate(f): on = k and i & k; s.circle(X[k], Y(i), 20, fill="#ffe2d9" if on else "#dde6ff" if k else "white", stroke="darkorange" if on else "blue" if k else "black", sw=1.8); s.text(X[k], Y(i) + 7, Plain(str(v)), size=19)
s.save("img/rounds.svg")
