"""orders: three jobs A (p 1, w 1), B (p 2, w 3), C (p 3, w 4) on one machine in three orders, as Gantt bars of
length p, with each job's completion time and the weighted sum of completion times: shortest first 34, heaviest
first 33, Smith's rule by p / w 32, which brute force confirms is the best of the six orders."""
import sys, itertools
sys.path.insert(0, "../tools")
from svg import SVG, Plain

J = {"A": (1, 1), "B": (2, 3), "C": (3, 4)}
def cost(o):
    t = s = 0
    for k in o: t += J[k][0]; s += J[k][1] * t
    return s
rows = [("shortest first", "ABC"), ("most expensive first", "CBA"), ("hours / cost", "BCA")]
assert [cost(o) for _, o in rows] == [34, 33, 32] and min(cost(o) for o in itertools.permutations("ABC")) == 32
U = 44
s = SVG(486, 258)
for r, (name, o) in enumerate(rows):
    y = 26 + r * 80; t = 0; best = r == 2
    s.text(10, y - 8, name, size=16, color="red" if best else "gray", anchor="start")
    for k in o:
        p, w = J[k]
        s.rect(10 + t * U, y, p * U - 4, 34, stroke="red" if best else "black", fill="#ffdede" if best else "none", sw=2 if best else 1.2)
        s.text(10 + t * U + (p * U - 4) / 2, y + 23, k, size=18)
        t += p
        s.text(10 + t * U - 6, y + 52, t, size=15, color="gray")
    s.text(10 + 6 * U + 12, y + 23, Plain(" + ".join(f"{J[k][1]}·{sum(J[x][0] for x in o[:i + 1])}" for i, k in enumerate(o)) + f" = {cost(o)}"), size=17, color="red" if best else "black", anchor="start")
s.save("img/orders.svg")
