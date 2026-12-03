"""The expression tree of one solution of 25 50 75 100 3 6 -> 952, and the values reachable per subset size."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

NUMS = [25, 50, 75, 100, 3, 6]
n = len(NUMS)
vals = [set() for _ in range(1 << n)]
for i, x in enumerate(NUMS):
    vals[1 << i] = {x}
for S in range(1, 1 << n):
    if vals[S]:
        continue
    low = S & -S
    A = (S - 1) & S
    while A:
        if A & low:
            B = S ^ A
            for a in vals[A]:
                for b in vals[B]:
                    vals[S] |= {a + b, a * b}
                    if a != b: vals[S].add(abs(a - b))
                    if b > 1 and a % b == 0: vals[S].add(a // b)
                    if a > 1 and b % a == 0: vals[S].add(b // a)
        A = (A - 1) & S
by_size = {}
for S in range(1, 1 << n):
    k = bin(S).count("1")
    by_size.setdefault(k, set()).update(vals[S])
assert 952 in vals[(1 << n) - 1]
# the expression found by the demo's code: 25 + 75 × 6 ÷ 50 × (100 + 3)
T = ("+", 25, ("×", ("÷", ("×", 75, 6), 50), ("+", 100, 3)))
def val(t):
    if isinstance(t, int): return t
    a, b = val(t[1]), val(t[2])
    return {"+": a + b, "×": a * b, "÷": a // b, "−": a - b}[t[0]]
pos, nxt = {}, [0]
def place(t, d, path):
    if isinstance(t, int):
        pos[path] = (nxt[0], d, t); nxt[0] += 1; return
    place(t[1], d + 1, path + "l"); place(t[2], d + 1, path + "r")
    pos[path] = ((pos[path + "l"][0] + pos[path + "r"][0]) / 2, d, t)
place(T, 0, "")
DX, DY, X0, Y0 = 58, 56, 40, 30
X = lambda p: X0 + pos[p][0] * DX
Y = lambda p: Y0 + pos[p][1] * DY
s = SVG(X0 * 2 + (nxt[0] - 1) * DX + 300, Y0 + 4 * DY + 60)
for p in pos:
    if p:
        s.line(X(p[:-1]), Y(p[:-1]), X(p), Y(p), color="#999999", arrow=False)
for p, (_, _, t) in pos.items():
    leaf = isinstance(t, int)
    s.circle(X(p), Y(p), 17, fill="#eef2ff" if leaf else "white", stroke="blue" if leaf else "black")
    s.text(X(p), Y(p) + (5 if leaf else 2), t if leaf else t[0], size=13 if leaf else 15)
    if not leaf:
        s.text(X(p), Y(p) + 13, val(t), size=9, color="red")
bx = X0 + (nxt[0] - 1) * DX + 70
s.text(bx, Y0, "values reachable", anchor="start", size=12)
for i, k in enumerate(range(1, n + 1)):
    s.text(bx, Y0 + 22 + i * 18, f"from {k} number{'s' if k > 1 else ''}: {len(by_size[k]):,}", anchor="start", size=12, color="gray")
s.text(bx, Y0 + 22 + 6 * 18 + 8, f"over all 63 subsets: {sum(len(v) for v in vals[1:]):,}", anchor="start", size=12, color="gray")
s.text(14, Y0 + 4 * DY + 40, "25 + 75 × 6 ÷ 50 × (100 + 3) = 952: every inner node (red) is a positive whole number, and each number is used once", anchor="start", size=11, color="gray")
s.save("img/solution.svg")
print({k: len(v) for k, v in by_size.items()}, sum(len(v) for v in vals[1:]))
