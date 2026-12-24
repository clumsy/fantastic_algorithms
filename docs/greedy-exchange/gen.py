"""orders: three jobs A (p 1, w 1), B (p 2, w 3), C (p 3, w 4) on one machine in three orders, as Gantt bars of
length p, with each job's completion time and the weighted sum of completion times: shortest first 34, heaviest
first 33, Smith's rule by p / w 32, which brute force confirms is the best of the six orders."""
import sys, itertools
sys.path.insert(0, "../tools")
from svg import SVG, Tex

J = {"A": (1, 1), "B": (2, 3), "C": (3, 4)}
def cost(o):
    t = s = 0
    for k in o: t += J[k][0]; s += J[k][1] * t
    return s
rows = [("shortest first", "ABC"), ("heaviest first", "CBA"), ("Smith: smallest p/w first", "BCA")]
assert [cost(o) for _, o in rows] == [34, 33, 32] and min(cost(o) for o in itertools.permutations("ABC")) == 32
U = 48
s = SVG(680, 220)
for r, (name, o) in enumerate(rows):
    y = 30 + r * 62; t = 0
    s.text(150, y + 22, name, size=13, color="gray", anchor="end")
    for k in o:
        p, w = J[k]
        best = r == 2
        s.rect(165 + t * U, y, p * U - 3, 32, stroke="red" if best else "black", fill="#ffdede" if best else "none", sw=2 if best else 1)
        s.text(165 + t * U + (p * U - 3) / 2, y + 21, Tex(f"{k} $w{{=}}{w}$"), size=12)
        t += p
        s.text(165 + t * U - 3, y + 46, t, size=10, color="gray")
    s.text(165 + 6 * U + 14, y + 21, "Σ w·C = " + " + ".join(f"{J[k][1]}·{sum(J[x][0] for x in o[:i + 1])}" for i, k in enumerate(o)) + f" = {cost(o)}", size=12, color="red" if r == 2 else "black", anchor="start")
s.save("img/orders.svg")
print([cost(o) for _, o in rows])
