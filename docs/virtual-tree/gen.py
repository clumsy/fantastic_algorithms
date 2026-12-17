"""tree: a tree of 13 vertices with four chosen ones (blue); their pairwise lowest common ancestors (red) complete
the virtual tree on the right, whose edges stand for paths and carry their lengths."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
par = {1: 0, 2: 0, 3: 1, 4: 1, 5: 3, 6: 3, 7: 6, 8: 2, 9: 2, 10: 8, 11: 10, 12: 10}
keys = [4, 7, 9, 12]
anc = lambda v: [v] + (anc(par[v]) if v in par else [])
lca = lambda a, b: next(x for x in anc(a) if x in anc(b))
virt = set(keys) | {lca(a, b) for a in keys for b in keys}
assert virt == {0, 1, 2, 4, 7, 9, 12}
vpar = {}
for v in virt:
    x, d = par.get(v), 1
    while x is not None and x not in virt: x, d = par.get(x), d + 1
    if x is not None: vpar[v] = (x, d)
assert vpar == {1: (0, 1), 2: (0, 1), 4: (1, 1), 7: (1, 3), 9: (2, 1), 12: (2, 3)}
pos = {0: (190, 30), 1: (100, 85), 2: (280, 85), 3: (60, 140), 4: (140, 140), 5: (30, 195), 6: (90, 195), 7: (90, 250), 8: (250, 140), 9: (320, 140), 10: (250, 195), 11: (215, 250), 12: (285, 250)}
S = SVG(660, 290)
col = lambda v: "blue" if v in keys else "red" if v in virt else "black"
for v, p in par.items(): S.line(*pos[p], *pos[v], arrow=False, color="gray")
for v, (x, y) in pos.items(): S.circle(x, y, 13, fill="#dde6ff" if v in keys else "#ffe5e5" if v in virt else "white", stroke=col(v), sw=1.6); S.text(x, y + 5, str(v), size=14, color=col(v))
vp = {0: (500, 40), 1: (420, 120), 2: (580, 120), 4: (380, 210), 7: (460, 210), 9: (540, 210), 12: (620, 210)}
for v, (p, d) in vpar.items():
    S.line(*vp[p], *vp[v], arrow=False, color="black", sw=1.6)
    S.text((vp[p][0] + vp[v][0]) / 2 + (10 if vp[v][0] > vp[p][0] else -10), (vp[p][1] + vp[v][1]) / 2, str(d), size=14, color="gray")
for v, (x, y) in vp.items(): S.circle(x, y, 13, fill="#dde6ff" if v in keys else "#ffe5e5", stroke=col(v), sw=1.6); S.text(x, y + 5, str(v), size=14, color=col(v))
S.text(500, 270, "virtual tree: keys and their LCAs", size=14, color="gray")
S.save("img/tree.svg")
