"""The search graph of one phase, drawn in layers by minlevel with the free vertex f at the bottom.
Matching: ab, ce, dg. The BFS gives a odd 1, b even 2, c and d odd 3, e and g even 4. The unmatched
edge eg joins two even vertices, so it is a bridge of tenacity 4 + 4 + 1 = 9. DDFS from e (green) and
g (red) goes down the predecessors, meets at b and finds no way around it: b is the bottleneck, the
bud of the petal {c, d, e, g}, whose vertices get their second level 9 - minlevel."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(520, 330)
Y = lambda lvl: 290 - lvl * 62
X0 = 250
P = {"f": (X0, Y(0)), "a": (X0, Y(1)), "b": (X0, Y(2)), "c": (X0 - 70, Y(3)), "d": (X0 + 70, Y(3)), "e": (X0 - 70, Y(4)), "g": (X0 + 70, Y(4))}
LEVELS = {"f": "even 0", "a": "odd 1", "b": "even 2", "c": "odd 3, even 6", "d": "odd 3, even 6", "e": "even 4, odd 5", "g": "even 4, odd 5"}
s.rect(X0 - 92, Y(4) - 24, 184, Y(3) - Y(4) + 48, stroke="none", fill="#eef3ff")
s.text(X0 + 92, Y(4) - 30, "petal, bud b", size=12, color="blue", anchor="end")
GREEN, RED = "#2a8a2a", "red"
edges = [("f", "a", False, "black"), ("a", "b", True, "black"), ("b", "c", False, GREEN), ("b", "d", False, RED),
         ("c", "e", True, GREEN), ("d", "g", True, RED)]
for u, v, matched, col in edges:
    s.line(*P[u], *P[v], color=col, arrow=False, sw=4 if matched else 1.4)
s.line(*P["e"], *P["g"], color="red", dash=True, arrow=False, sw=1.4)
s.text(X0, Y(4) - 8, "bridge, tenacity 9", size=11, color="red")
for v, (x, y) in P.items():
    s.circle(x, y, 13, stroke="blue" if v == "b" else "black", fill="white", dash=(v == "f"), sw=2 if v == "b" else 1)
    s.text(x, y + 5, v, size=14, italic=True, color="blue" if v == "b" else "black")
    left = x < X0
    s.text(x - 26 if left else x + 20, y + 4, LEVELS[v], size=11, color="gray", anchor="end" if left else "start")
for lvl in range(5):
    s.text(14, Y(lvl) + 4, f"level {lvl}", size=11, color="gray", anchor="start")
s.text(340, 236, "thick: matched edges", size=11, color="gray", anchor="start")
s.text(340, 254, "green, red: the two DFS trees", size=11, color="gray", anchor="start")
s.text(340, 272, "of DDFS on the bridge eg;", size=11, color="gray", anchor="start")
s.text(340, 290, "both must pass through b", size=11, color="gray", anchor="start")
s.text(340, 308, "dashed circle: free vertex", size=11, color="gray", anchor="start")
s.save("img/levels.svg")
