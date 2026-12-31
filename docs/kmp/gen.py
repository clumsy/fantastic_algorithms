"""shift: ananas in anananas. Five letters fit and the s doesn't; pushed by two, ana still fits (blue), and then the rest."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T, W = "anananas", "ananas"
note = [max(L for L in range(i + 1) if W[:L] == W[i + 1 - L:i + 1]) for i in range(len(W))]
assert note == [0, 0, 1, 2, 3, 0] and T[2:] == W and T[:5] == W[:5] and T[5] != W[5]
C, X0 = 52, 74
s = SVG(X0 + C * len(T) + 104, 252)
def row(y, word, shift, kinds):
    for j, ch in enumerate(word):
        kind = kinds[j]; x = X0 + (shift + j) * C
        s.rect(x, y, C, 44, stroke={"no": "red", "keep": "blue"}.get(kind, "#999999"), fill={"no": "#ffe5e5", "keep": "#dde6ff", "fit": "#eeeeee"}.get(kind, "white"), sw=2.2 if kind in ("no", "keep") else 1)
        s.text(x + C / 2, y + 30, Plain(ch), size=23, color="red" if kind == "no" else "black")
s.text(X0 - 10, 34, Plain("text"), size=19, color="gray", anchor="end")
row(6, T, 0, [""] * 5 + ["no"] + [""] * 2)
s.text(X0 - 10, 104, Plain("word"), size=19, color="gray", anchor="end")
row(76, W, 0, ["fit"] * 5 + ["no"])
row(154, W, 2, ["keep"] * 3 + ["fit"] * 3)
s.text(X0 + 2 * C + 1.5 * C, 226, Plain("three are kept"), size=19, color="blue")
s.line(X0 + 6, 176, X0 + 2 * C - 8, 176, color="gray", sw=2); s.text(X0 + C, 204, Plain("by two"), size=19, color="gray")
s.save("img/shift.svg")
