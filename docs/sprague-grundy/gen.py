"""nim: piles of 3, 4 and 5 stones laid out as a four, a two and a one; the two, which has no partner, is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

PILES = [3, 4, 5]
odd = PILES[0] ^ PILES[1] ^ PILES[2]
assert odd == 2 and (PILES[0] ^ odd) == 1
COLS, D, ROW = {4: (110, 4), 2: (270, 2), 1: (370, 1)}, 32, 46
s = SVG(420, 44 + 3 * ROW + 36)
for v, (x, n) in COLS.items():
    on = bool(odd & v); w = n * D + 18
    s.rect(x - 9, 36, w, 3 * ROW - 2, stroke="darkorange" if on else "#cccccc", fill="#fff4ef" if on else "#fafafa", sw=2 if on else 1)
    s.text(x - 9 + w / 2, 24, Plain({4: "four", 2: "two", 1: "one"}[v]), size=18, color="gray")
    c = sum(bool(p & v) for p in PILES); s.text(x - 9 + w / 2, 44 + 3 * ROW + 16, Plain("a pair" if c == 2 else "alone"), size=18, color="darkorange" if on else "gray")
for k, p in enumerate(PILES):
    y = 36 + k * ROW + ROW / 2 - 1
    s.text(30, y + 7, Plain(str(p)), size=21)
    for v, (x, n) in COLS.items():
        if p & v:
            for j in range(n): s.circle(x + j * D + D / 2, y, 12, stroke="darkorange" if odd & v else "black", fill="#ffe2d9" if odd & v else "#bbbbbb", sw=2.2 if odd & v else 1.4)
s.save("img/nim.svg")
