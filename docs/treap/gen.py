"""tree: the seven numbers of the post with their lots. insert: the tree cut in two at 35, and joined again with 35 and its lot 80."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

LOT = {10: 12, 20: 63, 30: 18, 40: 40, 50: 91, 60: 55, 70: 77, 35: 80}


def build(keys):
    if not keys: return None
    k = max(keys, key=LOT.get)
    return k, build([x for x in keys if x < k]), build([x for x in keys if x > k])


def depths(t, d=0): return {} if not t else {t[0]: d, **depths(t[1], d + 1), **depths(t[2], d + 1)}


def draw(s, t, X, Y, r, size, blue=()):
    d = depths(t); left = set()                  # the lot stands on the side where no line comes in
    def sides(t):
        if t[1]: left.add(t[1][0])
        for c in t[1:]:
            if c: sides(c)
    sides(t)
    def lines(t):
        for c in t[1:]:
            if c: s.line(X(t[0]), Y(d[t[0]]), X(c[0]), Y(d[c[0]]), color="gray", arrow=False, sw=1.6); lines(c)
    lines(t)
    for k in d:
        on = k in blue
        s.circle(X(k), Y(d[k]), r, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2.4 if on else 1.3)
        s.text(X(k), Y(d[k]) + 0.36 * size, Plain(str(k)), size=size, color="blue" if on else "black")
        s.text(X(k) + (-r - 4 if k in left else r + 4), Y(d[k]) - 1, Plain(str(LOT[k])), size=size - 3, color="gray", anchor="end" if k in left else "start")


keys = [10, 20, 30, 40, 50, 60, 70]
t = build(keys)
assert depths(t) == {50: 0, 20: 1, 70: 1, 10: 2, 40: 2, 60: 2, 30: 3}
s = SVG(540, 268)
draw(s, t, lambda k: 52 + 7 * (k - 10), lambda d: 34 + 66 * d, 20, 20)
s.save("img/tree.svg")

a, b, c = build([10, 20, 30]), build([40, 50, 60, 70]), build([10, 20, 30, 35, 40, 50, 60, 70])
assert depths(c)[35] == 1 and (a[0], b[0], c[0]) == (20, 50, 50)
s = SVG(710, 238)
draw(s, a, lambda k: 44 + 3.6 * (k - 10), lambda d: 80 + 58 * d, 17, 18)
draw(s, b, lambda k: 208 + 3.6 * (k - 40), lambda d: 26 + 58 * d, 17, 18)
s.line(162, 14, 162, 226, color="blue", arrow=False, dash=True, sw=2)
s.line(350, 120, 386, 120, color="gray", sw=2)
order = [10, 20, 30, 35, 40, 50, 60, 70]
draw(s, c, lambda k: 424 + 32 * order.index(k) + (22 if k >= 50 else 0), lambda d: 26 + 58 * d, 17, 18, blue=(35,))
s.save("img/insert.svg")
