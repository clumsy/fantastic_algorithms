"""run: ten guests, four prizes, and the spins 3, 8, 3, 6; in each row one more guest takes part."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

N, SPINS = 10, [3, 8, 3, 6]
CW, CH, X0 = 42, 34, 84
s = SVG(X0 + N * CW + 8, 4 * 62 + 4)
won = []
for r, t in enumerate(SPINS):
    last, y = N - len(SPINS) + 1 + r, 22 + r * 62; new = last if t in won else t
    s.text(X0 - 12, y + 23, Plain(f"up to {last}"), size=17, color="gray", anchor="end")
    for i in range(1, N + 1):
        x = X0 + (i - 1) * CW; part = i <= last; w = i in won; n = i == new
        s.rect(x, y, CW, CH, stroke="#999999" if part else "#dddddd", fill="#ffe2d9" if n else "#dde6ff" if w else "white" if part else "#f4f4f4", sw=1.3)
        s.text(x + CW / 2, y + 23, Plain(str(i)), size=18, color="darkorange" if n else "blue" if w else "black" if part else "#bbbbbb")
    if t in won: a, b = X0 + (t - 0.5) * CW, X0 + (last - 0.5) * CW; s.path(f"M{a},{y - 3} C{a + 40},{y - 26} {b - 40},{y - 26} {b},{y - 4}", color="darkorange", sw=2.2)
    s.rect(X0 + (new - 1) * CW, y, CW, CH, stroke="darkorange", sw=2.6); won.append(new)
assert sorted(won) == [3, 6, 8, 9]
s.save("img/run.svg")
