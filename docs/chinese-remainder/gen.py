"""0..14 placed by (x mod 3, x mod 5): counting walks diagonally through the 3 x 5 grid,
wrapping at both edges, and visits every cell exactly once, because 3 and 5 are coprime.
Next to it, 0..11 by (x mod 4, x mod 6) visits only half the cells."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(480, 250)
S = 32


def table(x0, y0, a, b, hi):
    s.text(x0 + b * S / 2, y0 - 22, f"x mod {a} (rows), x mod {b} (columns)", size=11, color="gray")
    for j in range(b):
        s.text(x0 + j * S + S / 2, y0 - 6, j, size=11, color="gray")
    for i in range(a):
        s.text(x0 - 10, y0 + i * S + S / 2 + 4, i, size=11, color="gray")
    cell = {}
    for x in range(a * b):
        cell.setdefault((x % a, x % b), []).append(x)
    for i in range(a):
        for j in range(b):
            xs = cell.get((i, j), [])
            hit = hi in xs
            s.rect(x0 + j * S, y0 + i * S, S, S, stroke="#999999", fill="#dde6ff" if hit else ("none" if xs else "#eeeeee"))
            if xs:
                s.text(x0 + j * S + S / 2, y0 + i * S + S / 2 + 5, ",".join(map(str, xs)) if len(xs) < 3 else xs[0], size=13 if len(xs) == 1 else 10, color="blue" if hit else "black")
    return sum(1 for v in cell.values() if v)


n1 = table(30, 50, 3, 5, 8)
s.text(30 + 5 * S / 2, 50 + 3 * S + 22, "every cell once: 15 numbers, 15 pairs", size=11, color="blue")
n2 = table(250, 50, 4, 6, None)
s.text(250 + 6 * S / 2, 50 + 4 * S + 22, f"gcd(4, 6) = 2: 24 numbers share {n2} pairs", size=11, color="red")
s.text(14, 240, "8 is the only number below 15 with remainder 2 mod 3 and 3 mod 5 (blue)", size=11, color="gray", anchor="start")
s.save("img/grid.svg")
print(n1, n2)
