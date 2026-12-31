"""timeline: seven operations; the three edges live during [0, 3), [1, 7) and [5, 7). Each lifetime is cut into the
segment-tree nodes that cover it exactly (boxes), at most two per level; the queries at times 2, 4 and 6 see the
edges whose boxes lie above them."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
ops = ["open 1-2", "open 2-3", "ask", "close 1-2", "ask", "open 1-3", "ask"]
spans = {"1-2": (0, 3), "2-3": (1, 7), "1-3": (5, 7)}
q = len(ops)
def cover(lo, hi, a, b, out):
    if b <= lo or hi <= a: return
    if a <= lo and hi <= b: out.append((lo, hi)); return
    m = (lo + hi) // 2; cover(lo, m, a, b, out); cover(m, hi, a, b, out)
pieces = {k: [] for k in spans}
for k, (a, b) in spans.items(): cover(0, q, a, b, pieces[k])
print(pieces)
assert pieces["2-3"] == [(1, 3), (3, 7)]
alive = lambda t: [k for k, (a, b) in spans.items() if a <= t < b]
answers = [None, None, "yes", None, "no", None, "yes"]
def conn(t):
    es = alive(t); p = {1: 1, 2: 2, 3: 3}
    f = lambda x: x if p[x] == x else f(p[x])
    for e in es: u, v = map(int, e.split("-")); p[f(u)] = f(v)
    return "yes" if f(1) == f(3) else "no"
assert [conn(t) if answers[t] else None for t in range(q)] == answers
S = SVG(660, 264)
X = lambda t: 110 + t * 76
for t, op in enumerate(ops):
    S.text(X(t) + 38, 232, op, size=16, color="red" if op == "ask" else "black")
    S.line(X(t), 30, X(t), 210, color="gray", dash=True, arrow=False); S.text(X(t) + 38, 22, t, size=16, color="gray")
S.line(X(q), 30, X(q), 210, color="gray", dash=True, arrow=False)
for r, (k, ps) in enumerate(pieces.items()):
    y = 50 + r * 50
    S.text(96, y + 19, k, size=18, anchor="end")
    for lo, hi in ps: S.rect(X(lo) + 3, y, X(hi) - X(lo) - 6, 26, stroke="blue", fill="#dde6ff")
for t, a in enumerate(answers):
    if a: S.text(X(t) + 38, 255, a, size=18, color="red")
S.save("img/timeline.svg")
