"""graph: seven vertices and their four maximal cliques, each drawn in its own colour; the largest, {a, b, c, d},
is the maximum clique. The cliques are found by checking every subset, as the post's test does."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG
names = "abcdefg"
E = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5), (5, 6), (1, 6)]
adj = {v: set() for v in range(7)}
for u, v in E: adj[u].add(v); adj[v].add(u)
clique = lambda m: all((m >> v & 1) == 0 or all((m >> w & 1) == 0 or w == v or w in adj[v] for w in range(7)) for v in range(7))
maximal = [m for m in range(1, 128) if clique(m) and all(m >> v & 1 or not clique(m | 1 << v) for v in range(7))]
cl = [[v for v in range(7) if m >> v & 1] for m in maximal]
print("maximal cliques", ["".join(names[v] for v in c) for c in cl])
assert sorted("".join(names[v] for v in c) for c in cl) == ["abcd", "bg", "cde", "ef", "fg"]
pos = {0: (90, 70), 1: (200, 50), 2: (110, 180), 3: (220, 160), 4: (330, 210), 5: (440, 140), 6: (360, 50)}
S = SVG(540, 260)
cols = {"abcd": "blue", "cde": "red", "ef": "darkgreen", "fg": "darkorange", "bg": "purple"}
for c in cl:
    key = "".join(names[v] for v in c)
    if len(c) >= 3:
        cx = sum(pos[v][0] for v in c) / len(c); cy = sum(pos[v][1] for v in c) / len(c)
        pts = sorted((pos[v] for v in c), key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
        pts = [(cx + (x - cx) * 1.35, cy + (y - cy) * 1.35) for x, y in pts]
        S.parts.append('<polygon points="%s" fill="%s" fill-opacity="0.18" stroke="%s" stroke-dasharray="5,3"/>' % (" ".join(f"{x:.0f},{y:.0f}" for x, y in pts), {"blue": "#dde6ff", "red": "#ffe5e5"}[cols[key]], cols[key]))
for u, v in E:
    col = next((cols["".join(names[w] for w in c)] for c in cl if len(c) == 2 and set(c) == {u, v}), "black")
    S.line(*pos[u], *pos[v], color=col, arrow=False, sw=2.4 if col != "black" else 1.4)
for v, (x, y) in pos.items():
    S.circle(x, y, 15, fill="white", sw=1.6); S.text(x, y + 6, names[v], size=18)
S.text(270, 250, "maximal cliques: abcd (the maximum), cde, ef, fg, bg", size=15)
S.save("img/graph.svg")
