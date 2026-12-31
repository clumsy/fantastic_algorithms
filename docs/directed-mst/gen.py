"""graph: the spring r and four villages. Left: every village's cheapest pipe (blue), where b and c choose
each other, a ring (red). Right: the cheapest plan after breaking the ring, 17: the edge a -> b
enters the ring and replaces c -> b. Checked against all choices of one incoming edge per vertex."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG
V = ["r", "a", "b", "c", "d"]
E = [("r", "a", 4), ("r", "b", 9), ("r", "c", 8), ("a", "b", 6), ("b", "c", 2), ("c", "b", 1), ("c", "d", 5), ("a", "d", 7), ("d", "a", 9)]
into = {v: [e for e in E if e[1] == v] for v in V[1:]}
best = {v: min(into[v], key=lambda e: e[2]) for v in V[1:]}
assert best["b"] == ("c", "b", 1) and best["c"] == ("b", "c", 2)
def ok(choice):
    par = {e[1]: e[0] for e in choice}
    for v in V[1:]:
        x, k = v, 0
        while x != "r" and k <= 5: x = par[x]; k += 1
        if x != "r": return False
    return True
opt = min((c for c in itertools.product(*into.values()) if ok(c)), key=lambda c: sum(e[2] for e in c))
assert sum(e[2] for e in opt) == 17 and set(opt) == {("r", "a", 4), ("a", "b", 6), ("b", "c", 2), ("c", "d", 5)}
print("optimum", opt)
pos = {"r": (60, 130), "a": (170, 50), "b": (170, 210), "c": (280, 210), "d": (280, 50)}
S = SVG(680, 284)
def draw(ox, colour_of, title):
    for u, v, w in E:
        (x1, y1), (x2, y2) = pos[u], pos[v]
        dx, dy = x2 - x1, y2 - y1; L = (dx * dx + dy * dy) ** 0.5
        bend = 7 if (v, u) in [(a, b) for a, b, _ in E] else 0          # two-way pairs: offset each direction
        nx, ny = -dy / L * bend, dx / L * bend
        col = colour_of((u, v, w))
        S.line(ox + x1 + dx / L * 17 + nx, y1 + dy / L * 17 + ny, ox + x2 - dx / L * 17 + nx, y2 - dy / L * 17 + ny, color=col, arrow=True, sw=2.2 if col != "gray" else 1)
        k = -13 if (u, v) == ("r", "c") else 12 if (u, v) == ("c", "b") else 14                          # label beside the edge, on its left; S -> C has it above
        lx, ly = -dy / L * k, dx / L * k
        t = 0.8 if (u, v) == ("c", "b") else 0.32 if (u, v) == ("r", "c") else 0.5                          # r -> c: label clear of the edge a -> b
        S.text(ox + x1 + t * dx + nx + lx, y1 + t * dy + ny + ly + 5, str(w), size=16, color=col)
    for v, (x, y) in pos.items():
        S.circle(ox + x, y, 15, fill="white", sw=1.6); S.text(ox + x, y + 6, "S" if v == "r" else v.upper(), size=17)
    S.text(ox + 170, 274, title, size=17)
draw(0, lambda e: "red" if e in (best["b"], best["c"]) else "blue" if e in best.values() else "gray", "everyone takes the cheapest: 12")
draw(340, lambda e: "blue" if e in opt else "gray", "with the ring broken: 17")
S.save("img/graph.svg")
