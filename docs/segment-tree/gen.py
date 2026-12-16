"""The segment tree over 8 values after add(1, 5, +3): blocks the update stopped at carry a lazy note."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

A = [5, 2, 7, 1, 4, 6, 3, 8]
N = len(A)
L, R, V = 1, 5, 3
sums, lazy, kind = {}, {}, {}
def build(k, lo, hi):
    if lo == hi:
        sums[k] = A[lo]
    else:
        m = (lo + hi) // 2
        build(2 * k, lo, m); build(2 * k + 1, m + 1, hi)
        sums[k] = sums[2 * k] + sums[2 * k + 1]
    lazy[k] = 0
build(1, 0, N - 1)
def add(k, lo, hi):
    if R < lo or hi < L:
        return
    if L <= lo and hi <= R:
        kind[k] = "whole"; sums[k] += V * (hi - lo + 1); lazy[k] += V; return
    kind[k] = "split"
    m = (lo + hi) // 2
    add(2 * k, lo, m); add(2 * k + 1, m + 1, hi)
    sums[k] = sums[2 * k] + sums[2 * k + 1]
add(1, 0, N - 1)

CW, LH, X0, Y0 = 64, 62, 20, 20
s = SVG(X0 * 2 + N * CW, Y0 + 4 * LH + 70)
def draw(k, lo, hi, d):
    x1, x2, y = X0 + lo * CW + 3, X0 + (hi + 1) * CW - 3, Y0 + d * LH
    kd = kind.get(k)
    s.rect(x1, y, x2 - x1, 38, fill="#ffe2d9" if kd == "whole" else "#eef2ff" if kd == "split" else "white",
           stroke="red" if kd == "whole" else "blue" if kd == "split" else "#999999", sw=2 if kd else 1)
    s.text((x1 + x2) / 2, y + 17, f"sum {sums[k]}", size=12)
    note = lazy[k] and lo < hi                     # a leaf has no children to pass a note to
    s.text((x1 + x2) / 2, y + 31, (f"[{lo}, {hi}]" if lo < hi else f"[{lo}]") + (f"  +{lazy[k]} pending" if note else ""), size=10, color="red" if note else "gray")
    if lo < hi:
        m = (lo + hi) // 2
        draw(2 * k, lo, m, d + 1); draw(2 * k + 1, m + 1, hi, d + 1)
draw(1, 0, N - 1, 0)
for i, v in enumerate(A):
    s.text(X0 + i * CW + CW / 2, Y0 + 4 * LH + 4, f"a[{i}] = {v + (V if L <= i <= R else 0)}", size=11, color="black" if L <= i <= R else "gray")
s.text(14, Y0 + 4 * LH + 32, f"add({L}, {R}, +{V}) on 5 2 7 1 4 6 3 8: it splits the blue blocks and stops at the red ones, which cover [{L}, {R}] exactly;", anchor="start", size=11, color="gray")
s.text(14, Y0 + 4 * LH + 48, "their sums are already right, and the note reaches the leaves below only when a later operation goes there", anchor="start", size=11, color="gray")
s.save("img/lazy.svg")
print({k: v for k, v in kind.items()}, sums[1])

# tournament: the minimum tree as a knockout bracket over the same 8 values. Every match sends the smaller value up.
# The query for the minimum of positions 1..5 needs only the winners of three sub-brackets: [1], [2..3] and [4..5].
import math
from svg import SVG as _S
win = {}
def play(k, lo, hi):
    win[k] = A[lo] if lo == hi else min(play(2 * k, lo, (lo + hi) // 2), play(2 * k + 1, (lo + hi) // 2 + 1, hi))
    win[(k, "r")] = (lo, hi)
    return win[k]
play(1, 0, N - 1)
need = []
def cover(k, lo, hi, l, r):
    if r < lo or hi < l: return
    if l <= lo and hi <= r: need.append(k); return
    m = (lo + hi) // 2; cover(2 * k, lo, m, l, r); cover(2 * k + 1, m + 1, hi, l, r)
cover(1, 0, N - 1, 1, 5)
assert sorted(win[(k, "r")] for k in need) == [(1, 1), (2, 3), (4, 5)] and min(win[k] for k in need) == min(A[1:6]) == 1
t = _S(640, 300)
lev = lambda k: int(math.log2(k))
def pos(k):
    d = lev(k); i = k - 2 ** d; w = 600 / 2 ** d
    return 20 + w * (i + 0.5), 40 + d * 66
for k in range(2, 2 * N):
    (x1, y1), (x2, y2) = pos(k), pos(k // 2)
    t.line(x1, y1 - 16, x1, y2 + 18, color="gray", arrow=False); t.line(x1, y2 + 18, x2, y2 + 18, color="gray", arrow=False)
for k in range(1, 2 * N):
    x, y = pos(k); hit = k in need
    t.circle(x, y, 17, stroke="red" if hit else "black", fill="#ffe5e5" if hit else "white", sw=2.5 if hit else 1.5)
    t.text(x, y + 6, win[k], size=17, color="red" if hit else "black")
for i in range(N):
    x, _ = pos(N + i); t.text(x, 300 - 8, f"pos {i}", size=15, color="blue" if 1 <= i <= 5 else "gray")
t.text(320, 18, "every match sends the smaller value up", size=16, color="gray")
t.save("img/tournament.svg")
print("tournament", need)
