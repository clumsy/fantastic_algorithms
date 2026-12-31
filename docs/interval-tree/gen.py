"""stab: the seven meetings as bars, the times of the three piles, and the question about half past ten."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

DAY = {"A": (8, 10), "B": (9, 12), "C": (10, 11), "D": (11, 14), "E": (13, 15), "F": (14, 17), "G": (16, 18)}
ends = lambda names: sorted(t for n in names for t in DAY[n])
mid = lambda names: ends(names)[len(names)]
assert mid("ABCDEFG") == 13 and mid("ABC") == 10 and mid("FG") == 17
ASK = 10.5
U, X0, Y0, ROW = 52, 24, 14, 32
X = lambda t: X0 + (t - 8) * U
s = SVG(X0 * 2 + 10 * U, Y0 + 7 * ROW + 40)
bottom = Y0 + 7 * ROW + 4
for t in (10, 13, 17): s.line(X(t), 6, X(t), bottom, color="blue" if t != 17 else "#aaaaaa", dash=True, arrow=False, sw=1.8)
for i, (n, (a, b)) in enumerate(DAY.items()):
    on = a <= ASK <= b; y = Y0 + i * ROW
    s.rect(X(a), y, (b - a) * U, 22, stroke="darkorange" if on else "#777777", fill="#ffe2d9" if on else "#eeeeee", sw=2 if on else 1.2)
    s.text(X(a) + 14, y + 17, Plain(n), size=18, color="darkorange" if on else "black")
s.line(X(ASK), 2, X(ASK), bottom, color="darkorange", arrow=False, sw=3)
for t in range(8, 19, 2): s.text(X(t), bottom + 24, Plain(str(t)), size=18, color="gray")
for t in (13, 17): s.text(X(t), bottom + 24, Plain(str(t)), size=18, color="blue" if t == 13 else "gray")
s.save("img/stab.svg")
