"""remove: the numbers of six coats for four cloakrooms. C is closed, so only the two coats that were there go to their second choice."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
from hrw import owner, score

COATS, ROOMS = "Ann Cleo Eve Gina Hal Leo".split(), "ABCD"
num = {(n, r): int(100 * score(n, r)) for n in COATS for r in ROOMS}
assert [num["Leo", r] for r in ROOMS] == [57, 0, 97, 28]
C, H, X0, Y0 = 92, 40, 84, 40
s = SVG(X0 + 4 * C + 14, Y0 + 6 * H + 12)
for j, r in enumerate(ROOMS): s.text(X0 + j * C + C / 2, 27, Plain(r), size=21, color="#aaaaaa" if r == "C" else "black")
for i, n in enumerate(COATS):
    s.text(X0 - 14, Y0 + i * H + 27, Plain(n), size=20, anchor="end"); old, new = owner(n, list(ROOMS)), owner(n, list("ABD"))
    for j, r in enumerate(ROOMS):
        moved = old != new and r == new; stays = old == new == r; gone = r == "C"
        col = "blue" if moved else "black" if stays else "#aaaaaa"
        s.rect(X0 + j * C + 3, Y0 + i * H + 3, C - 6, H - 6, stroke=col, fill="#dde6ff" if moved else "white", sw=2.6 if moved or stays else 1)
        s.text(X0 + j * C + C / 2, Y0 + i * H + 27, Plain(str(num[n, r])), size=20, color="blue" if moved else "black" if stays else "#aaaaaa")
x = X0 + 2 * C
s.line(x + 10, 34, x + C - 10, Y0 + 6 * H + 4, color="darkorange", arrow=False, sw=3); s.line(x + C - 10, 34, x + 10, Y0 + 6 * H + 4, color="darkorange", arrow=False, sw=3)
s.save("img/remove.svg")
