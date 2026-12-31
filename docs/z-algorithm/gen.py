"""box: the nine letters abcabcabd and how many letters agree with the beginning at each place. The letters 3 to 7 are a copy
of 0 to 4, so place 6 is looked up at place 3, but only two letters of the copy are left there."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

W = "abcabcabd"
Z = [0] * len(W); l = r = 0; seen = {}
for i in range(1, len(W)):
    k = min(Z[i - l], r - i) if i < r else 0
    seen[i] = (l, r)
    while i + k < len(W) and W[k] == W[i + k]: k += 1
    Z[i] = k
    if i + k > r: l, r = i, i + k
assert Z == [0, 0, 0, 5, 0, 0, 2, 0, 0] and seen[6] == (3, 8)
C, X0 = 58, 10
s = SVG(2 * X0 + C * len(W), 214)
X = lambda i: X0 + i * C
for i, ch in enumerate(W):
    s.text(X(i) + C / 2, 64, Plain(str(i)), size=17, color="gray")
    s.rect(X(i), 74, C, 44, stroke="#999999", fill="#dde6ff" if 3 <= i <= 7 else "white")
    s.text(X(i) + C / 2, 104, Plain(ch), size=24)
    s.text(X(i) + C / 2, 200, Plain(str(Z[i])) if i else "\u2013", size=22, color="red" if i in (3, 6) else "black")
s.rect(X(3), 74, 5 * C, 44, stroke="blue", sw=2.6)
s.path(f"M{X(0) + 2},126 L{X(0) + 2},134 L{X(5) - 2},134 L{X(5) - 2},126", color="blue", arrow=False)
s.text((X(0) + X(3)) / 2, 156, Plain("original"), size=18, color="blue"); s.text(X(6) + C / 2, 142, Plain("copy"), size=18, color="blue")
s.path(f"M{X(6) + C / 2},48 C{X(6) + C / 2},8 {X(3) + C / 2},8 {X(3) + C / 2},48", color="red")
s.text(X(4) + C, 14, Plain("look it up"), size=18, color="red")
s.save("img/box.svg")
