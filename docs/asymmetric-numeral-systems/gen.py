"""slots: the numbers 0 to 31 in groups of four, three blue ones for the letter a and a red one for b. From x = 5 the
letter a leads to the blue number in place 5, which is 6, and the letter b to the red one in place 5, which is 23."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

s = SVG(560, 200)
w, x0 = 34, 8
at = lambda n: (x0 + n % 16 * w + w / 2, 56 + n // 16 * 84)
for n in range(32):
    x, y = at(n); red = n % 4 == 3
    s.rect(x - w / 2, y, w, 34, stroke="red" if red else "blue", fill="#ffe5e5" if red else "#dde6ff", sw=2.6 if n in (5, 6, 23) else 1)
    s.text(x, y + 23, n, size=16, color="red" if red else "blue")
(x5, y5), (x6, _), (x23, y23) = at(5), at(6), at(23)
s.path(f"M{x5},{y5 - 3} C{x5},{y5 - 26} {x6},{y5 - 26} {x6},{y5 - 4}", color="blue", sw=2)
s.text(x6 + 16, y5 - 16, "a", size=18, color="blue", italic=True)
s.path(f"M{x5},{y5 + 37} C{x5},{y5 + 60} {x23},{y23 - 26} {x23},{y23 - 4}", color="red", sw=2)
s.text(x23 + 14, y23 - 14, "b", size=18, color="red", italic=True)
s.text(x0, 194, Tex("blue: $a$, red: $b$"), size=16, color="gray", anchor="start")
s.save("img/slots.svg")
assert [n for n in range(32) if n % 4 != 3][5] == 6 and [n for n in range(32) if n % 4 == 3][5] == 23
