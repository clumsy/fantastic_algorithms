"""insert: three words and the lamps they switch on, in a row of sixteen. query: owl has a lamp that is off (blue), and yak
finds all of its lamps on although nobody has put it in (red). The lamps are the ones the demo works out for m = 16, k = 3."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

M, CELL, X0 = 16, 38, 8
WORDS = {"dog": [7, 0, 9], "hen": [6, 13, 4], "rat": [15, 2, 5]}
QUERIES = {"owl": [10, 5, 0], "yak": [9, 4, 15]}
ON = {p for ps in WORDS.values() for p in ps}
assert len(ON) == 9 and [p for p in QUERIES["owl"] if p not in ON] == [10] and all(p in ON for p in QUERIES["yak"])
cx = lambda i: X0 + i * CELL + CELL / 2

def row(s, y, mark=None):
    for i in range(M):
        s.circle(cx(i), y, 15, stroke="blue" if i in ON or i == mark else "#999999", fill="#dde6ff" if i in ON else "white", sw=3.5 if i == mark else 1.6)
        s.text(cx(i), y + 40, Plain(str(i)), size=17, color="gray")

def word(s, w, x, ps, color, y=110):
    s.text(x, 22, Plain(w), size=22, color=color)
    for p in ps: s.line(x, 32, cx(p), y - 19, color=color, arrow=False, sw=1.8)

s = SVG(2 * X0 + M * CELL, 160)
for k, (w, ps) in enumerate(WORDS.items()): word(s, w, X0 + (k + 0.5) * M * CELL / 3, ps, "black")
row(s, 110); s.save("img/insert.svg")

s = SVG(2 * X0 + M * CELL, 160)
word(s, "owl", X0 + M * CELL * 0.25, QUERIES["owl"], "blue"); word(s, "yak", X0 + M * CELL * 0.75, QUERIES["yak"], "red")
row(s, 110, 10); s.save("img/query.svg")
