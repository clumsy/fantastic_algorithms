"""sketch: seven fruits in three rows of eight counters with signs, and what the rows say for kiwi."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
from hashes import hash32

W, SEED = 8, 1
FRUIT = [("apple", 6), ("kiwi", 4), ("fig", 3), ("plum", 2), ("lime", 1), ("pear", 1), ("date", 1)]


def cell(i, x):
    h = hash32(x, SEED * 1000 + i)
    return h % W, (1 if h >> 31 else -1)


rows = [[0] * W for _ in range(3)]
for x, n in FRUIT:
    for i in range(3): c, sg = cell(i, x); rows[i][c] += sg * n
says = [cell(i, "kiwi")[1] * rows[i][cell(i, "kiwi")[0]] for i in range(3)]
assert says == [3, 4, 4]
C, H, Y0 = 52, 46, 36
s = SVG(W * C + 106, Y0 + 3 * H + 8)
s.text(W * C + 60, 24, Plain("kiwi"), size=20, color="blue")
for i in range(3):
    for on in (False, True):
        for c in range(W):
            if (c == cell(i, "kiwi")[0]) != on: continue
            v = rows[i][c]
            s.rect(4 + c * C, Y0 + i * H, C, H, stroke="blue" if on else "gray", fill="#dde6ff" if on else "white", sw=2.4 if on else 1)
            s.text(4 + (c + 0.5) * C, Y0 + i * H + 30, Plain(str(v).replace("-", "\u2212")), size=20, color="blue" if on else "black" if v else "gray")
    s.text(W * C + 60, Y0 + i * H + 30, Plain(str(says[i])), size=22, color="blue")
s.save("img/sketch.svg")
