"""weighted: four players in a row with the marks 2, 3 and 2. Taking the best game first gives 3 and leaves two of them over;
the two outer games give 4."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

s = SVG(620, 214)
X = [60 + 120 * i for i in range(4)]
for k, (name, pick, total) in enumerate((("best game first", {1}, 3), ("best evening", {0, 2}, 4))):
    y = 42 + 112 * k
    assert total == sum((2, 3, 2)[i] for i in pick)
    for i, w in enumerate((2, 3, 2)):
        on = i in pick
        s.line(X[i], y, X[i + 1], y, color="red" if on else "gray", arrow=False, sw=5 if on else 1.4)
        s.text((X[i] + X[i + 1]) / 2, y - 12, Plain(str(w)), size=20, color="red" if on else "gray")
    for i, who in enumerate(("Ann", "Bob", "Cleo", "Dan")):
        free = not any(i in (e, e + 1) for e in pick)
        s.circle(X[i], y, 24, stroke="#999999" if free else "black", fill="white", sw=1.6, dash=free); s.text(X[i], y + 7, Plain(who), size=18, color="gray" if free else "black")
    s.text(470, y + 7, Plain(f"{total}"), size=24, color="red", anchor="start")
    s.text(60 - 24, y + 50, Plain(name), size=18, color="gray", anchor="start")
s.save("img/weighted.svg")
