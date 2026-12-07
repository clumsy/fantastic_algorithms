"""One step of Moser-Tardos on a small 3-CNF formula: variables on top (filled = true), clauses below, each
joined to its three variables. Clause C3 is false under the current assignment (red), so its variables x3,
x4, x6 are drawn afresh (blue rings). Only the clauses that share one of them (dashed) can change; the others
keep their values, which is why the Local Lemma's limit on shared variables bounds the work."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

x = {1: True, 2: False, 3: True, 4: False, 5: True, 6: False, 7: True, 8: False}
C = {1: [1, -2, 5], 2: [-1, 7, 8], 3: [-3, 4, 6], 4: [2, -4, 8], 5: [5, -6, 7], 6: [-7, -8, 2]}
value = lambda c: any((l > 0) == x[abs(l)] for l in c)
assert [i for i, c in C.items() if not value(c)] == [3]
bad, rs = 3, {abs(l) for l in C[3]}
near = {i for i, c in C.items() if i != bad and rs & {abs(l) for l in c}}
s = SVG(520, 230)
VX = lambda v: 40 + (v - 1) * 62
CX = lambda i: 70 + (i - 1) * 76
for i, c in C.items():
    for l in c:
        col = "red" if i == bad else "#bbbbbb"
        s.line(CX(i), 150, VX(abs(l)), 50, color=col, arrow=False, sw=1.6 if i == bad else 1, dash=l < 0)
for v, val in x.items():
    s.circle(VX(v), 40, 13, stroke="black", fill="#444444" if val else "white")
    if v in rs: s.circle(VX(v), 40, 19, stroke="blue", sw=2)
    s.text(VX(v), 20 if v not in rs else 14, f"x{v}", size=12, color="blue" if v in rs else "gray")
for i, c in C.items():
    col = "red" if i == bad else "black"
    s.rect(CX(i) - 26, 150, 52, 26, stroke=col, fill="white", dash=i in near, sw=2 if i == bad else 1)
    s.text(CX(i), 168, f"C{i}", size=13, color=col)
s.text(260, 205, "filled: true; red: the false clause; blue rings: its variables, drawn again;", size=11, color="gray")
s.text(260, 221, "dashed: clauses that share them; dashed lines: negated literals", size=11, color="gray")
s.save("img/step.svg")
