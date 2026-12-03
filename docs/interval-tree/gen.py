"""Ten intervals, the centre of the root and of its children, and a stabbing query."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

IV = [(1, 4), (2, 9), (3, 6), (5, 8), (7, 12), (10, 13), (11, 17), (14, 16), (15, 19), (18, 20)]
def build(ivs, depth):
    if not ivs:
        return None
    ends = sorted(e for iv in ivs for e in iv)
    c = ends[len(ends) // 2]
    return {"c": c, "here": [iv for iv in ivs if iv[0] <= c <= iv[1]], "d": depth,
            "l": build([iv for iv in ivs if iv[1] < c], depth + 1), "r": build([iv for iv in ivs if iv[0] > c], depth + 1)}
root = build(IV, 0)
X_Q = 6.5
nodes = []
def walk(t):
    if t:
        nodes.append(t); walk(t["l"]); walk(t["r"])
walk(root)
owner = {iv: t for t in nodes for iv in t["here"]}
visited, t = [], root
while t:
    visited.append(t)
    t = t["l"] if X_Q < t["c"] else t["r"] if X_Q > t["c"] else None
S, X0, Y0, ROW = 30, 40, 30, 22
s = SVG(X0 * 2 + 20 * S, Y0 + len(IV) * ROW + 90)
for t in nodes:
    x = X0 + t["c"] * S
    s.line(x, Y0 - 12, x, Y0 + len(IV) * ROW, color="blue" if t in visited else "#999999", dash=True, arrow=False)
    s.text(x, Y0 - 16, f"centre {t['c']}" if t is root else str(t["c"]), size=10, color="blue" if t in visited else "gray")
s.line(X0 + X_Q * S, Y0 - 4, X0 + X_Q * S, Y0 + len(IV) * ROW + 6, color="red", arrow=False, sw=2)
for i, iv in enumerate(IV):
    y = Y0 + i * ROW + 10
    hit = iv[0] <= X_Q <= iv[1]
    s.line(X0 + iv[0] * S, y, X0 + iv[1] * S, y, color="red" if hit else "black", arrow=False, sw=4 if hit else 2)
for v in range(0, 21, 2):
    s.text(X0 + v * S, Y0 + len(IV) * ROW + 22, v, size=10, color="gray")
s.text(14, Y0 + len(IV) * ROW + 52, f"each interval belongs to the highest node whose centre (dashed) it contains; the query x = {X_Q} (red) visits the centres " + ", ".join(str(t["c"]) for t in visited), anchor="start", size=11, color="gray")
s.text(14, Y0 + len(IV) * ROW + 68, "(blue) and, at each, scans that node's intervals from the side facing x, stopping at the first one that misses", anchor="start", size=11, color="gray")
s.save("img/stab.svg")
print([t["c"] for t in nodes], [t["c"] for t in visited])
