"""sheets: the sheets of three helpers with eight boxes each after a morning, with the boxes of kiwi (blue) and pear (red)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
from hashes import hash32

W, D = 8, 3
SOLD = [("apple", 6), ("kiwi", 4), ("fig", 3), ("plum", 2), ("lime", 1), ("pear", 1), ("date", 1)]
box = lambda x: [hash32(x, 0x9E3779B9 * (r + 1)) % W for r in range(D)]
sheet = [[0] * W for _ in range(D)]
for x, n in SOLD:
    for r, c in enumerate(box(x)): sheet[r][c] += n
said = lambda x: [sheet[r][c] for r, c in enumerate(box(x))]
assert said("kiwi") == [4, 5, 4] and said("pear") == [7, 5, 3] and box("kiwi")[1] == box("pear")[1]
C, X0 = 56, 86
s = SVG(X0 + W * C + 8, 236)
for r in range(D):
    y = 8 + r * 62
    s.text(X0 - 12, y + 31, Plain(["first", "second", "third"][r]), size=19, color="gray", anchor="end")
    for c in range(W):
        k, p = box("kiwi")[r] == c, box("pear")[r] == c
        s.rect(X0 + c * C, y, C, 48, stroke="blue" if k else "red" if p else "#bbbbbb", fill="#dde6ff" if k else "#ffe5e5" if p else "white", sw=2.4 if k or p else 1)
        if k and p: s.rect(X0 + c * C + 5, y + 5, C - 10, 38, stroke="red", fill="#ffe5e5", sw=2)
        s.text(X0 + c * C + C / 2, y + 31, Plain(str(sheet[r][c])), size=21, color="blue" if k and not p else "red" if p else "black" if sheet[r][c] else "#999999")
s.text(X0 + 2.5 * C, 222, Plain("kiwi"), size=20, color="blue"); s.text(X0 + 4.5 * C, 222, Plain("pear"), size=20, color="red")
s.save("img/sheets.svg")
