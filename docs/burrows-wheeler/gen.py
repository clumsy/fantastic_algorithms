"""rotations: the seven sorted rows of ananas$. The last letters are the shuffled word."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T = "ananas$"
rows = sorted(T[i:] + T[:i] for i in range(len(T)))
last = "".join(r[-1] for r in rows)
assert last == "s$nnaaa" and sorted(last) == [r[0] for r in rows]
row, back = 0, ""
while last[row] != "$":
    c = last[row]; back = c + back; k = last[:row + 1].count(c); row = [i for i, r in enumerate(rows) if r[0] == c][k - 1]
assert back == "ananas"
W, X0, Y0 = 46, 56, 6
s = SVG(X0 + W * len(T) + 6, Y0 + 40 * len(rows) + 6)
for y, r in enumerate(rows):
    s.text(20, Y0 + 40 * y + 28, Plain(str(y + 1)), size=18, color="gray")
    for x, c in enumerate(r):
        on = x == len(T) - 1
        s.rect(X0 + x * W, Y0 + 40 * y, W, 40, stroke="blue" if on else "#cccccc", fill="#dde6ff" if on else "white", sw=2 if on else 1)
        s.text(X0 + (x + 0.5) * W, Y0 + 40 * y + 28, Plain(c), size=22, color="blue" if on else "black" if x == 0 else "gray")
s.save("img/rotations.svg")
