"""hall: seven people in two groups. Cleo and Eve have a dog and change places with the first of their groups."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

row, groups, called = ["Ann", "Bob", "Cleo", "Dan", "Eve", "Finn", "Gus"], [(0, 3), (3, 7)], ["Cleo", "Eve"]
after = row[:]
for (a, b), who in zip(groups, called): i = after.index(who); after[a], after[i] = after[i], after[a]
assert after == ["Cleo", "Bob", "Ann", "Eve", "Dan", "Finn", "Gus"]
C, X0, GAP = 70, 8, 22
s = SVG(560, 236)
X = lambda i, cuts: X0 + i * C + GAP * sum(c <= i for c in cuts) * (1 if len(cuts) == 1 else 0.6)
for r, (names, cuts) in enumerate(((row, [3]), (after, [1, 3, 4]))):
    y = 58 + r * 116
    for i, n in enumerate(names):
        on = n in called; x = X(i, cuts)
        s.rect(x, y, C - 6, 44, stroke="darkorange" if on else "black", fill="#ffe2d9" if on else "white", sw=2.4 if on else 1.4); s.text(x + C / 2 - 3, y + 29, Plain(n), size=19, color="darkorange" if on else "black")
for a, b in ((0, 2), (3, 4)):
    x, p = X(a, [3]) + C / 2 - 3, X(b, [3]) + C / 2 - 3
    s.path(f"M{p},{54} C{p},{16} {x},{16} {x},{54}", color="darkorange", sw=2.2); s.path(f"M{x + 12},{54} C{x + 12},{30} {p - 12},{30} {p - 12},{54}", color="gray", sw=1.6)
s.save("img/hall.svg")
