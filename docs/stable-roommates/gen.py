"""Irving on six people: each row is a preference list; entries struck in phase 1 are grey,
entries removed by phase 2's rotation are red, and the stable partner left is boxed."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG


def irving(pref):
    n = len(pref); L = [p[:] for p in pref]
    def drop(a, b):
        if b in L[a]: L[a].remove(b)
        if a in L[b]: L[b].remove(a)
    def trunc(q, p):
        k = L[q].index(p)
        for y in L[q][k + 1:]: drop(q, y)
    holder, queue = [-1] * n, list(range(n))
    while queue:
        p = queue.pop(0)
        if not L[p]: return None, None, None
        q = L[p][0]; old = holder[q]; holder[q] = p
        if old >= 0: queue.append(old)
        trunc(q, p)
    after1 = [l[:] for l in L]; rots = 0
    while True:
        p0 = next((i for i in range(n) if len(L[i]) > 1), -1)
        if p0 < 0: break
        ps, seen, p = [p0], {p0: 0}, p0
        while True:
            q = L[p][1]; nx = L[q][-1]
            if nx in seen: ps = ps[seen[nx]:]; break
            seen[nx] = len(ps); ps.append(nx); p = nx
        qs = [L[x][1] for x in ps]
        for x, q in zip(ps, qs): trunc(q, x)
        rots += 1
        if any(not l for l in L): return None, None, None
    return after1, L, rots


for seed in range(1000):
    random.seed(seed)
    n = 6
    pref = []
    for p in range(n):
        l = [x for x in range(n) if x != p]; random.shuffle(l); pref.append(l)
    a1, fin, rots = irving(pref)
    if a1 and rots == 1 and sum(len(l) for l in a1) >= 14: break
names = "ABCDEF"
s = SVG(480, 250)
C, X0, Y0 = 44, 70, 30
for k in range(n - 1):
    s.text(X0 + k * C + C / 2, Y0 - 10, k + 1, size=10, color="gray")
for p in range(n):
    y = Y0 + p * 30
    s.text(X0 - 20, y + 15, names[p], size=14)
    for k, q in enumerate(pref[p]):
        x = X0 + k * C
        if q in fin[p]:
            s.rect(x + 4, y + 2, C - 8, 22, stroke="blue", fill="#dde6ff", sw=2)
            s.text(x + C / 2, y + 18, names[q], size=14, color="blue")
        elif q in a1[p]:
            s.text(x + C / 2, y + 18, names[q], size=14, color="red")
            s.line(x + 10, y + 13, x + C - 10, y + 13, color="red", arrow=False, sw=1.5)
        else:
            s.text(x + C / 2, y + 18, names[q], size=14, color="#bbbbbb")
            s.line(x + 10, y + 13, x + C - 10, y + 13, color="#bbbbbb", arrow=False)
s.text(14, 222, "each row: one person's preferences, best first; grey: struck in phase 1 (proposals);", size=11, color="gray", anchor="start")
s.text(14, 238, "red: removed by the one rotation of phase 2; blue: the partner left, a stable matching", size=11, color="gray", anchor="start")
s.save("img/lists.svg")
print(seed, [names[fin[p][0]] for p in range(n)])
