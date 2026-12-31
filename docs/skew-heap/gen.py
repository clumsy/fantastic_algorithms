"""meld: two waiting rooms with the way to the right in orange. result: after joining, the merged way lies on the left and is blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain


def join(a, b):
    if not a or not b: return a or b
    if b[0] < a[0]: a, b = b, a
    return (a[0], join(a[2], b), a[1])


one = (1, (5, None, None), (3, (9, None, None), (7, None, None)))
two = (2, (4, None, None), (8, None, None))
both = join(one, two)
assert both == (1, (2, (3, (7, (8, None, None), None), (9, None, None)), (4, None, None)), (5, None, None))


def draw(s, t, x, y, w, col, fill, side, on=True, H=62):
    """side: which child carries on the coloured way; w: half the width that the children get"""
    for k, kid in ((1, t[1]), (2, t[2])):
        if kid:
            hot = on and k == side; X, Y = x + (-w if k == 1 else w), y + H
            s.line(x, y, X, Y, color=col if hot else "#999999", arrow=False, sw=4 if hot else 1.8); draw(s, kid, X, Y, w * 0.62, col, fill, side, hot, H)
    s.circle(x, y, 19, stroke=col if on else "black", fill=fill if on else "white", sw=2); s.text(x, y + 7, Plain(str(t[0])), size=20, color=col if on else "black")


s = SVG(500, 176)
draw(s, one, 120, 26, 72, "darkorange", "#ffe2d9", 2); draw(s, two, 380, 26, 66, "darkorange", "#ffe2d9", 2)
s.save("img/meld.svg")
s = SVG(420, 306)
draw(s, both, 290, 26, 88, "blue", "#dde6ff", 1)
s.save("img/result.svg")
