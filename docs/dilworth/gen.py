"""Points ordered by dominance, covered by the fewest chains; a largest antichain is circled."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
PTS = [(1, 1), (2, 3), (3, 2), (4, 4), (2, 5), (5, 1), (6, 3), (5, 6), (7, 5), (3, 6)]
n = len(PTS)
less = lambda i, j: i != j and PTS[i][0] <= PTS[j][0] and PTS[i][1] <= PTS[j][1]
adj = [[v for v in range(n) if less(u, v)] for u in range(n)]
mR, mL = [-1] * n, [-1] * n
def aug(u, seen):
    for v in adj[u]:
        if v in seen: continue
        seen.add(v)
        if mR[v] < 0 or aug(mR[v], seen): mR[v] = u; mL[u] = v; return True
    return False
for u in sorted(range(n), key=lambda i: PTS[i]): aug(u, set())
chains = []
for u in range(n):
    if mR[u] < 0:
        c = [u]
        while mL[c[-1]] >= 0: c.append(mL[c[-1]])
        chains.append(c)
visL, visR, q = set(u for u in range(n) if mL[u] < 0), set(), [u for u in range(n) if mL[u] < 0]
while q:
    u = q.pop()
    for v in adj[u]:
        if v not in visR:
            visR.add(v); w = mR[v]
            if w >= 0 and w not in visL: visL.add(w); q.append(w)
anti = [u for u in range(n) if u in visL and u not in visR]
COL = ["blue", "red", "#2a8a2a", "#cc7700", "purple"]
S, X0, Y0 = 44, 40, 20
X = lambda p: X0 + p[0] * S; Y = lambda p: Y0 + (7 - p[1]) * S
s = SVG(X0 + 8 * S, Y0 + 8 * S + 20)
s.line(X0, Y0 + 7 * S, X0 + 7.6 * S, Y0 + 7 * S, color="gray", arrow=True)
s.line(X0, Y0 + 7 * S, X0, Y0 + 0.2 * S, color="gray", arrow=True)
for k, c in enumerate(chains):
    for a, b in zip(c, c[1:]): s.line(X(PTS[a]), Y(PTS[a]), X(PTS[b]), Y(PTS[b]), color=COL[k % len(COL)], arrow=False, sw=2)
for k, c in enumerate(chains):
    for u in c: s.circle(X(PTS[u]), Y(PTS[u]), 5, stroke=COL[k % len(COL)], fill=COL[k % len(COL)])
for u in anti: s.circle(X(PTS[u]), Y(PTS[u]), 10, stroke="black", dash=True)
s.text(X0, Y0 + 8 * S + 10, f"{len(chains)} chains (colours), and an antichain of {len(anti)} points (dashed circles)", anchor="start", size=12, color="gray")
s.save("img/chains.svg")
print("chains", [[PTS[u] for u in c] for c in chains], "antichain", [PTS[u] for u in anti])
