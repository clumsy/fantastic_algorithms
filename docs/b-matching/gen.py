"""gadget: the table for the game of Ann and Bob, with a joy of 4. Left they don't play and the chairs are pushed together,
right the first Ann and Bob sit on them."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

JOY = 4
assert 4 * JOY == 16 and 3 * JOY == 12
s = SVG(660, 208)
for k, plays in enumerate((False, True)):
    x0 = 10 + 340 * k
    A1, A2, X, Y, Q = (x0 + 26, 40), (x0 + 26, 130), (x0 + 126, 85), (x0 + 186, 85), (x0 + 276, 85)
    for a, b, on, n in ((A1, X, plays, 12), (A2, X, False, 12), (Q, Y, plays, 12), (X, Y, not plays, 16)):
        s.line(*a, *b, color="blue" if on else "gray", arrow=False, sw=4 if on else 1.2, dash=not on)
        if on: s.text((a[0] + b[0]) / 2 + (4 if a[1] != b[1] else 0), (a[1] + b[1]) / 2 - (12 if a[1] == b[1] else 14), Plain(str(n)), size=19, color="blue", anchor="start" if a[1] != b[1] else "middle")
    for p, name, on in ((A1, "Ann", plays), (A2, "Ann", False), (Q, "Bob", plays)):
        s.circle(*p, 25, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2 if on else 1.3); s.text(p[0], p[1] + 6, Plain(name), size=18, color="blue" if on else "black")
    for p in (X, Y): s.rect(p[0] - 13, p[1] - 13, 26, 26, stroke="blue", fill="#dde6ff", sw=1.8)
    s.text(x0 + 156, 196, Plain("they play" if plays else "they don't play"), size=19)
s.save("img/gadget.svg")
