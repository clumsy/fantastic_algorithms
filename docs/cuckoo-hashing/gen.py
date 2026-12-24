import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex
from hashes import hash32

M = 8
SEEDS = [6, 13]
KEYS = ["ant", "bee", "cat", "dog", "eel", "fox", "gnu"]


def slot(x, t):
    return hash32(x, SEEDS[t] * 0x9E3779B9) % M


def insert(T, x, max_kicks=32):
    path, t = [], 0
    for _ in range(max_kicks + 1):
        s = slot(x, t)
        ev = T[t][s]
        T[t][s] = x
        path.append((x, t, s))
        if ev is None:
            return path
        x, t = ev, 1 - t
    raise RuntimeError("cycle")


T = [[None] * M, [None] * M]
for k in KEYS[:-1]:
    insert(T, k)
before = [row[:] for row in T]
path = insert(T, "gnu")
print("before", before, "path", path, "after", T)

CW, CH = 60, 30
X0, GAP = 60, 120


def tables(fname, T, hl=(), arrows=(), H=None, labels=None):
    s = SVG(X0 + 2 * CW + GAP + 60, (H or 30 + M * CH + 20))
    for t in range(2):
        x = X0 + t * (CW + GAP)
        s.text(x + CW / 2, 18, Tex(f"$T_{t}$  $(h_{t})$"), italic=True, size=13)
        for k in range(M):
            on = (t, k) in hl
            col = hl[(t, k)] if on else "black"
            s.rect(x, 26 + k * CH, CW, CH, stroke=col, sw=2 if on else 1)
            v = T[t][k]
            s.text(x + CW / 2, 26 + k * CH + CH / 2 + 5, v if v else "", color=col if on else "black")
            if t == 0:
                s.text(x - 10, 26 + k * CH + CH / 2 + 5, k, size=11, color="gray", anchor="end")
            else:
                s.text(x + CW + 10, 26 + k * CH + CH / 2 + 5, k, size=11, color="gray", anchor="start")
    for (t1, k1), (t2, k2), col, lab in arrows:
        xa = X0 + t1 * (CW + GAP) + (CW if t1 == 0 else 0)
        xb = X0 + t2 * (CW + GAP) + (CW if t2 == 0 else 0)
        ya, yb = 26 + k1 * CH + CH / 2, 26 + k2 * CH + CH / 2
        x1, x2 = xa + (3 if t1 == 0 else -3), xb + (3 if t2 == 0 else -3)
        s.line(x1, ya, x2, yb, color=col)
        if lab:
            lx, ly = x1 + (x2 - x1) * 0.22, ya + (yb - ya) * 0.22
            s.text(lx + (10 if t1 == 0 else -10), ly - 6, lab, size=12, color=col, anchor="start" if t1 == 0 else "end")
    s.save(fname)


tables("img/before.svg", before)
# eviction chain arrows: each placement displaces the next key to its other table
hl = {(t, s): "red" for (_, t, s) in path}
hl[(path[-1][1], path[-1][2])] = "blue"
arrows = []
for step, ((x1, t1, s1), (x2, t2, s2)) in enumerate(zip(path, path[1:]), 1):
    arrows.append(((t1, s1), (t2, s2), "red", f"{step}: {x2}"))
tables("img/kicks.svg", T, hl=hl, arrows=arrows)

# the cuckoo graph: slots are vertices, each key an edge between its two slots
with open("dot/graph.dot", "w") as f:
    f.write('graph g {\n  rankdir=LR;\n  node [shape=box, fontname="Times", width=0.5, height=0.3];\n  edge [fontname="Times", fontsize=12];\n')
    used = sorted({(0, slot(k, 0)) for k in KEYS} | {(1, slot(k, 1)) for k in KEYS})
    f.write('  subgraph cluster0 { label="T0"; style=dashed; color=gray; fontname="Times"; ' +
            " ".join(f'"0:{s}" [label="T0[{s}]"];' for t, s in used if t == 0) + " }\n")
    f.write('  subgraph cluster1 { label="T1"; style=dashed; color=gray; fontname="Times"; ' +
            " ".join(f'"1:{s}" [label="T1[{s}]"];' for t, s in used if t == 1) + " }\n")
    for k in KEYS:
        col = ', color=red, fontcolor=red, penwidth=2' if k in [p[0] for p in path] else ""
        f.write(f'  "0:{slot(k, 0)}" -- "1:{slot(k, 1)}" [label="{k}"{col}];\n')
    f.write("}\n")
print({k: (slot(k, 0), slot(k, 1)) for k in KEYS})
