"""matrix: the 16 x 16 Hadamard matrix of Sylvester, entry (S, T) = (-1)^popcount(S & T), +1 white and -1 dark;
each 2 x 2 block of quarters repeats the half-size matrix with the bottom-right quarter negated.
butterfly: the transform of 8 values in three rounds; each round pairs entries whose indices differ in one bit
and replaces (a, b) by (a + b, a - b)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

pop = lambda x: bin(x).count("1")
s = SVG(300, 300)
N, c = 16, 16
for i in range(N):
    for j in range(N):
        neg = pop(i & j) & 1
        s.rect(22 + j * c, 22 + i * c, c, c, stroke="#bbbbbb", fill="#37474f" if neg else "white", sw=0.5)
s.line(22 + 8 * c, 18, 22 + 8 * c, 26 + 16 * c, color="red", arrow=False, sw=1.5)
s.line(18, 22 + 8 * c, 26 + 16 * c, 22 + 8 * c, color="red", arrow=False, sw=1.5)
s.save("img/matrix.svg")

s = SVG(560, 300)
x0, dx, y0, dy = 50, 150, 30, 32
vals = [1, 0, 1, 0, 0, 1, 1, 0]
rounds = [vals]
for r in range(3):
    v = rounds[-1][:]; h = 1 << r
    for i in range(0, 8, 2 * h):
        for j in range(i, i + h):
            a, b = v[j], v[j + h]; v[j], v[j + h] = a + b, a - b
    rounds.append(v)
for r in range(3):
    h = 1 << r
    for i in range(0, 8, 2 * h):
        for j in range(i, i + h):
            xa, xb = x0 + r * dx + 18, x0 + (r + 1) * dx - 18
            ya, yb = y0 + j * dy, y0 + (j + h) * dy
            s.line(xa, ya, xb, ya, color="gray", arrow=False)
            s.line(xa, yb, xb, yb, color="gray", arrow=False)
            s.line(xa, ya, xb, yb, color="blue", arrow=False)
            s.line(xa, yb, xb, ya, color="red", arrow=False)
for r, v in enumerate(rounds):
    for j, a in enumerate(v):
        s.text(x0 + r * dx, y0 + j * dy + 6, str(a), size=17)
for j in range(8):
    s.text(16, y0 + j * dy + 5, f"{j:03b}", size=13, color="gray")
s.text(x0 + 0.5 * dx, y0 + 8 * dy + 8, "bit 0", size=15, color="gray")
s.text(x0 + 1.5 * dx, y0 + 8 * dy + 8, "bit 1", size=15, color="gray")
s.text(x0 + 2.5 * dx, y0 + 8 * dy + 8, "bit 2", size=15, color="gray")
s.save("img/butterfly.svg")
print(rounds[-1])
