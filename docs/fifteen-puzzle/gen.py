"""The solved 15 puzzle and Loyd's 14-15 position, which differs by one swap: the solved board
has 0 inversions and the blank in row 1 from the bottom (sum odd: solvable); Loyd's has 1
inversion and the blank in row 1 (sum even: unsolvable)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

goal = list(range(1, 16)) + [0]
loyd = goal[:]; loyd[13], loyd[14] = loyd[14], loyd[13]


def inv(t):
    u = [x for x in t if x]
    return sum(1 for i in range(len(u)) for j in range(i + 1, len(u)) if u[i] > u[j])


s = SVG(480, 250)
S = 44
for k, (t, name) in enumerate(((goal, "solved"), (loyd, "Loyd's 14-15 puzzle"))):
    x0, y0 = 30 + k * 230, 30
    s.text(x0 + 2 * S, y0 - 10, name, size=13)
    s.rect(x0 - 3, y0 - 3, 4 * S + 6, 4 * S + 6, stroke="black", sw=2)
    for i, v in enumerate(t):
        r, c = divmod(i, 4)
        if v:
            hot = k == 1 and v in (14, 15)
            s.rect(x0 + c * S + 2, y0 + r * S + 2, S - 4, S - 4, stroke="red" if hot else "black", fill="#dde6ff" if hot else "#eeeeee", sw=2 if hot else 1)
            s.text(x0 + c * S + S / 2, y0 + r * S + S / 2 + 6, v, size=16, color="red" if hot else "black")
    i = inv(t)
    s.text(x0 + 2 * S, y0 + 4 * S + 24, f"{i} inversion{'s' if i != 1 else ''} + blank in row 1 = {i + 1}: {'odd, solvable' if (i + 1) % 2 else 'even, unsolvable'}", size=11, color="blue" if (i + 1) % 2 else "red")
s.save("img/boards.svg")
