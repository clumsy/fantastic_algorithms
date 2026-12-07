"""Pascal's triangle modulo 2, rows 0 to 31 (left), and modulo 3, rows 0 to 26 (right): a cell is drawn when C(n, k) is not
divisible by p, darker for residue 2 mod 3. Lucas' theorem makes the pattern self-similar: the first p^j rows
repeat, scaled up, as the corners of the first p^(j+1) rows, with a zero triangle in between."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
from math import comb

CELL = 6.6
s = SVG(520, 255)
for panel, (p, ROWS) in enumerate(((2, 32), (3, 27))):
    cx = 130 + panel * 260
    for n in range(ROWS):
        for k in range(n + 1):
            r = comb(n, k) % p
            if r:
                x = cx + (k - n / 2) * CELL - CELL / 2
                y = 16 + n * CELL
                s.rect(round(x, 1), round(y, 1), CELL - 0.8, CELL - 0.8, stroke="none", fill="blue" if r == 1 else "red")
    s.text(cx, 248, f"C(n, k) mod {p}" + ("" if p == 2 else ": blue 1, red 2"), size=12, color="gray")
s.save("img/pascal.svg")
