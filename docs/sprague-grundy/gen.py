"""Nim with heaps 3, 5, 7: the heaps as stones and in binary, the column-wise xor 001, and the
winning move that takes one stone from the heap of 3, leaving 2, 5, 7 with xor 000.
Below: grundy values of the subtraction game S = {1, 3, 4}."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

heaps = [3, 5, 7]
x = heaps[0] ^ heaps[1] ^ heaps[2]
i = next(k for k, h in enumerate(heaps) if h ^ x < h)
s = SVG(480, 290)
for k, h in enumerate(heaps):
    y = 30 + k * 34
    s.text(20, y + 5, f"heap {k + 1}", size=12, color="gray", anchor="start")
    for j in range(h):
        gone = k == i and j >= (h ^ x)
        s.circle(90 + j * 22, y, 8, stroke="red" if gone else "black", fill="none" if gone else "#999999", dash=gone)
    s.text(270, y + 5, h, size=13)
    for b in range(3):
        bit = (h >> (2 - b)) & 1
        s.text(320 + b * 26, y + 5, bit, size=14, color="blue" if b == 2 else "black")
s.line(300, 132, 400, 132, color="black", arrow=False)
s.text(255, 152, "xor", size=12, color="gray", anchor="start")
for b in range(3):
    s.text(320 + b * 26, 152, (x >> (2 - b)) & 1, size=14, color="red" if (x >> (2 - b)) & 1 else "black")
s.text(14, 180, f"the xor of 3, 5, 7 is {x}: the player to move wins by taking {heaps[i] - (heaps[i] ^ x)} from the heap of {heaps[i]}, leaving xor 0", size=11, color="gray", anchor="start")
# grundy values of S = {1, 3, 4}
S = [1, 3, 4]
g = []
for n in range(15):
    opts = {g[n - t] for t in S if t <= n}
    m = 0
    while m in opts:
        m += 1
    g.append(m)
for n, v in enumerate(g):
    xx = 30 + n * 29
    s.rect(xx - 13, 208, 26, 26, stroke="red" if v == 0 else "#999999", fill="#dde6ff" if v == 0 else "none", sw=1.5 if v == 0 else 1)
    s.text(xx, 226, v, size=13)
    s.text(xx, 250, n, size=10, color="gray")
s.text(14, 202, "grundy values of the game where a move removes 1, 3 or 4 stones (stones left below):", size=11, color="gray", anchor="start")
s.text(14, 276, "the boxed zeros are the losing positions; the pattern 0 1 0 1 2 3 2 repeats with period 7", size=11, color="gray", anchor="start")
s.save("img/nim.svg")
print(x, i, g)
