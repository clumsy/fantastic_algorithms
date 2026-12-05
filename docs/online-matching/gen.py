"""The upper-triangle instance with 8 users and 8 slots: user i (arriving in order) may take slots
i..7. Left: a greedy that takes the last free slot matches 4. Right: Ranking with one random order
of the slots matches more; the best possible is 8 (user i with slot i)."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG

n = 8
arr = [list(range(i, n)) for i in range(n)]


def run(pick):
    used, M = set(), []
    for u, nb in enumerate(arr):
        free = [v for v in nb if v not in used]
        if free:
            v = pick(free); used.add(v); M.append((u, v))
    return M


greedy = run(lambda f: f[-1])
random.seed(4)
rank = list(range(n)); random.shuffle(rank); pos = {v: k for k, v in enumerate(rank)}
ranking = run(lambda f: min(f, key=lambda v: pos[v]))
s = SVG(480, 292)
for k, (M, name) in enumerate(((greedy, "greedy, last free slot"), (ranking, "Ranking, one random order"))):
    x0 = 30 + k * 240
    U = lambda i: (x0, 30 + i * 26)
    V = lambda j: (x0 + 150, 30 + j * 26)
    for u, nb in enumerate(arr):
        for v in nb:
            s.line(*U(u), *V(v), color="#e2e2e2", arrow=False, sw=0.7)
    for u, v in M:
        s.line(*U(u), *V(v), color="red", arrow=False, sw=2.5)
    for i in range(n):
        s.circle(*U(i), 8, stroke="black", fill="white"); s.text(U(i)[0], U(i)[1] + 4, i, size=10)
        s.circle(*V(i), 8, stroke="black", fill="#eeeeee"); s.text(V(i)[0], V(i)[1] + 4, i, size=10)
        if k:
            s.text(V(i)[0] + 14, V(i)[1] + 4, f"#{pos[i] + 1}", size=9, color="blue", anchor="start")
    s.text(x0 + 75, 245, f"{name}: {len(M)}", size=12)
s.text(14, 268, "users (left) arrive top to bottom; slots (right); blue: each slot's place in Ranking's order;", size=11, color="gray", anchor="start")
s.text(14, 284, "matching user i with slot i would match all 8", size=11, color="gray", anchor="start")
s.save("img/triangle.svg")
print(len(greedy), len(ranking), rank)
