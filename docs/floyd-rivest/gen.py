"""bracket: the 21 numbers of the post on a line. The five that were asked are blue, the area between 42 and 66 is light blue, and the
one in the middle of all is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A = [42, 39, 4, 65, 38, 41, 98, 68, 84, 59, 72, 66, 12, 55, 77, 30, 82, 94, 87, 3, 18]
asked = sorted(A[i] for i in (0, 3, 11, 18, 20)); u, v = asked[1], asked[3]
low, middle = [x for x in A if x < u], sorted(x for x in A if u <= x <= v)
assert asked == [18, 42, 65, 66, 87] and len(low) == 8 and middle == [42, 55, 59, 65, 66] and sorted(A)[10] == middle[10 - len(low)] == 59
s = SVG(600, 150)
X = lambda x: 12 + 5.76 * x
s.rect(X(u), 34, X(v) - X(u), 60, stroke="none", fill="#dde6ff")
s.line(X(0), 64, X(100), 64, color="gray", arrow=False, sw=1.6)
for x in A:
    on = x in asked; mid = x == 59
    s.circle(X(x), 64, 8 if on or mid else 5.5, stroke="blue" if on else "darkorange" if mid else "black", fill="blue" if on else "darkorange" if mid else "white", sw=1.6)
for x, t, col in ((u, "42", "blue"), (59, "59", "darkorange"), (v, "66", "blue")): s.text(X(x), 24, Plain(t), size=20, color=col)
for x, t in ((X(21), "8 numbers"), (X(54), "5 numbers"), (X(83), "8 numbers")): s.text(x, 126, Plain(t), size=20, color="gray")
s.save("img/bracket.svg")
