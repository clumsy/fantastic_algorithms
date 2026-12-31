"""tree: a country of 13 places with four villages A to D (blue) and the junctions P, Q, R where the ways to them part
(red); on the right the sketch with these seven places only, its lines marked with their lengths."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
N = {7: "A", 4: "B", 12: "C", 9: "D", 1: "P", 2: "Q", 0: "R"}      # the four villages and the junctions
par = {1: 0, 2: 0, 3: 1, 4: 1, 5: 3, 6: 3, 7: 6, 8: 2, 9: 2, 10: 8, 11: 10, 12: 10}
keys = [7, 4, 12, 9]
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
pos = {0: (190, 30), 1: (100, 85), 2: (280, 85), 3: (60, 140), 4: (140, 140), 5: (30, 195), 6: (90, 195), 7: (90, 250), 8: (250, 140), 9: (320, 140), 10: (250, 195), 11: (285, 250), 12: (215, 250)}
S = SVG(660, 280)
col = lambda v: "blue" if v in keys else "red" if v in virt else "black"
for v, p in par.items(): S.line(*pos[p], *pos[v], arrow=False, color="gray")
for v, (x, y) in pos.items(): S.circle(x, y, 17 if v in virt else 7, fill="#dde6ff" if v in keys else "#ffe5e5" if v in virt else "white", stroke=col(v), sw=1.6); v in virt and S.text(x, y + 7, Plain(N[v]), size=19, color=col(v))
vp = {0: (500, 40), 1: (420, 120), 2: (580, 120), 7: (380, 210), 4: (460, 210), 12: (540, 210), 9: (620, 210)}
for v, (p, d) in vpar.items():
    S.line(*vp[p], *vp[v], arrow=False, color="black", sw=1.6)
    S.text((vp[p][0] + vp[v][0]) / 2 + (16 if vp[v][0] > vp[p][0] else -16), (vp[p][1] + vp[v][1]) / 2, str(d), size=19, color="gray")
for v, (x, y) in vp.items(): S.circle(x, y, 17, fill="#dde6ff" if v in keys else "#ffe5e5", stroke=col(v), sw=1.6); S.text(x, y + 7, Plain(N[v]), size=19, color=col(v))
S.save("img/tree.svg")
