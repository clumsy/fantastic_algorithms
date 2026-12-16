"""map: two segments inserted in order, s1 then s2, and the seven trapezoids of their map, lettered; the walls
are dashed, and E, below s2, runs under the right end of s1, whose downward wall s2 cut short. dot/dag.dot: the
search structure for the same insertions, x-nodes at endpoints and y-nodes at segments, leaves the trapezoids."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

def seg(a, b): return (a, b) if a[0] < b[0] else (b, a)
def above_pt(c, t): (p, q) = t; return (q[0] - p[0]) * (c[1] - p[1]) - (q[1] - p[1]) * (c[0] - p[0]) > 0
def above_on(s, x, t):
    (sp, sq), (tp, tq) = s, t; dxs, dxt = sq[0] - sp[0], tq[0] - tp[0]
    return (sp[1] * dxs + (sq[1] - sp[1]) * (x - sp[0])) * dxt > (tp[1] * dxt + (tq[1] - tp[1]) * (x - tp[0])) * dxs
class Leaf:
    def __init__(s, top, bot, l, r): s.kind = "leaf"; s.top, s.bot, s.l, s.r = top, bot, l, r
def descend(v, where):
    while v.kind != "leaf":
        if v.kind == "x": x = where[0] if isinstance(where, tuple) else where["x"]; v = v.left if x < v.p[0] else v.right
        else:
            up = above_pt(where, v.s) if isinstance(where, tuple) else above_on(where["on"], where["x"], v.s)
            v = v.above if up else v.below
    return v
def insert(root, s):
    p, q = s; D = [descend(root, p)]
    while q[0] > D[-1].r[0]: D.append(descend(root, {"x": D[-1].r[0], "on": s}))
    U, W = [], []; u, w = Leaf(D[0].top, s, p, None), Leaf(s, D[0].bot, p, None)
    for j, d in enumerate(D):
        U.append(u); W.append(w)
        if j == len(D) - 1: break
        r = d.r
        if above_pt(r, s): u.r = r; u = Leaf(D[j + 1].top, s, r, None)
        else: w.r = r; w = Leaf(s, D[j + 1].bot, r, None)
    u.r = w.r = q
    for j, d in enumerate(D):
        sub = ("y", s, U[j], W[j])
        old = (d.top, d.bot, d.l, d.r)
        if j == len(D) - 1 and old[3][0] > q[0]: sub = ("x", q, sub, Leaf(old[0], old[1], q, old[3]))
        if j == 0 and old[2][0] < p[0]: sub = ("x", p, Leaf(old[0], old[1], old[2], p), sub)
        def make(v, t):
            if isinstance(t, Leaf): return t
            v.kind = t[0]
            if t[0] == "x": v.p, v.left, v.right = t[1], make(Node(), t[2]), make(Node(), t[3])
            else: v.s, v.above, v.below = t[1], make(Node(), t[2]), make(Node(), t[3])
            return v
        for a in ("top", "bot", "l", "r"): delattr(d, a)
        make(d, sub)
class Node: pass

S1, S2 = seg((2, 6), (9, 8)), seg((4, 2), (12, 5))
X0, X1, Y0, Y1 = 0, 14, 0, 10
root = Leaf(((X0, Y1), (X1, Y1)), ((X0, Y0), (X1, Y0)), (X0, Y0), (X1, Y0))
insert(root, S1); insert(root, S2)
leaves, seen, order = [], set(), [root]
while order:
    v = order.pop()
    if id(v) in seen: continue
    seen.add(id(v))
    if v.kind == "leaf": leaves.append(v)
    elif v.kind == "x": order += [v.right, v.left]
    else: order += [v.below, v.above]
assert len(leaves) == 7
ya = lambda s, x: s[0][1] + (s[1][1] - s[0][1]) * (x - s[0][0]) / (s[1][0] - s[0][0])
leaves.sort(key=lambda t: ((t.l[0] + t.r[0]) / 2, -(ya(t.top, (t.l[0] + t.r[0]) / 2) + ya(t.bot, (t.l[0] + t.r[0]) / 2))))
names = {id(t): "ABCDEFG"[i] for i, t in enumerate(leaves)}
spans = {names[id(t)]: (t.l[0], t.r[0]) for t in leaves}
print("trapezoids", spans)
assert spans == {"A": (0, 2), "B": (2, 4), "C": (2, 9), "D": (4, 9), "E": (4, 12), "F": (9, 12), "G": (12, 14)}
E = next(t for t in leaves if names[id(t)] == "E"); assert E.top == S2 and E.bot[0][1] == Y0   # below s2, under q1

K, OX, OY = 34, 30, 30
X = lambda x: OX + x * K; Y = lambda y: OY + (Y1 - y) * K
s = SVG(X(X1) + 30, Y(Y0) + 40)
fills = {"A": "#eeeeee", "B": "#dde6ff", "C": "#ffe5e5", "D": "#eeeeee", "E": "#dde6ff", "F": "#ffe5e5", "G": "#eeeeee"}
for t in leaves:
    a, b = t.l[0], t.r[0]
    pts = [(a, ya(t.bot, a)), (b, ya(t.bot, b)), (b, ya(t.top, b)), (a, ya(t.top, a))]
    s.parts.append('<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts), fills[names[id(t)]]))
s.rect(X(X0), Y(Y1), X(X1) - X(X0), Y(Y0) - Y(Y1))
walls = []
for t in leaves:                                   # each trapezoid's left wall, from its bottom to its top
    a = t.l[0]
    if a > X0: walls.append((a, ya(t.bot, a), ya(t.top, a)))
for a, y0, y1 in set(walls): s.line(X(a), Y(y0), X(a), Y(y1), color="gray", dash=True, arrow=False)
for nm, sg in (("s₁", S1), ("s₂", S2)):
    s.line(X(sg[0][0]), Y(sg[0][1]), X(sg[1][0]), Y(sg[1][1]), arrow=False, sw=2.5)
    for c in sg: s.circle(X(c[0]), Y(c[1]), 4, fill="black")
s.text(X(5.4), Y(7.4) - 6, "s₁", size=17); s.text(X(8.2), Y(3.6) + 22, "s₂", size=17)
for t in leaves:
    m = (t.l[0] + t.r[0]) / 2; y = (ya(t.top, m) + ya(t.bot, m)) / 2
    s.text(X(m), Y(y) + 6, names[id(t)], size=18, color="blue")
s.save("img/map.svg")

# the DAG, for dot
lines, ids = ['digraph g {', '  ordering=out; nodesep=0.3; ranksep=0.45;', '  node [fontname="Times", fontsize=16]; edge [arrowsize=0.6, fontname="Times", fontsize=11, fontcolor=gray];'], {}
def nid(v):
    if id(v) not in ids:
        k = len(ids); ids[id(v)] = f"n{k}"
        if v.kind == "leaf": lines.append(f'  n{k} [label="{names[id(v)]}", shape=box, color=blue, fontcolor=blue, width=0.35, height=0.35];')
        elif v.kind == "x":
            nm = {S1[0]: "p₁", S1[1]: "q₁", S2[0]: "p₂", S2[1]: "q₂"}[v.p]
            lines.append(f'  n{k} [label="{nm}", shape=circle, width=0.45, fixedsize=true];')
        else: lines.append(f'  n{k} [label="{"s₁" if v.s == S1 else "s₂"}", shape=hexagon, color=red, fontcolor=red, width=0.5, fixedsize=true];')
        if v.kind == "x": a, b = nid(v.left), nid(v.right); lines.extend([f'  {ids[id(v)]} -> {a} [xlabel="left"];', f'  {ids[id(v)]} -> {b} [xlabel="right"];'])
        elif v.kind == "y": a, b = nid(v.above), nid(v.below); lines.extend([f'  {ids[id(v)]} -> {a} [xlabel="above"];', f'  {ids[id(v)]} -> {b} [xlabel="below"];'])
    return ids[id(v)]
nid(root); lines.append("}")
open("dot/dag.dot", "w").write("\n".join(lines) + "\n")
print("dag nodes", len(ids))
