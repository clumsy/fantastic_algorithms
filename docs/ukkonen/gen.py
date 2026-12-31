"""tree: all endings of cocoa from left to right, with the fork furthest along in blue and the sign between the two forks in orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

WORD = "cocoa"
endings = [WORD[i:] for i in range(5)]


def tree(es, done=0):                             # [(label, end or None, branches)]
    out = []
    for c in sorted({e[done] for e in es}, key=lambda c: "coa".index(c)):
        g = [e for e in es if e[done] == c]; k = done + 1
        if len(g) == 1: out.append((g[0][done:], g[0], [])); continue
        while len({e[k:k + 1] for e in g}) == 1: k += 1
        out.append((g[0][done:k], None, tree(g, k)))
    return out


T = tree(endings)
assert [(a, [b[0] for b in kids]) for a, _, kids in T] == [("co", ["coa", "a"]), ("o", ["coa", "a"]), ("a", [])]
s = SVG(470, 232); X = (24, 170, 322); row = [0]
forks = {}


def draw(kids, x, y, depth, path):
    for lab, end, sub in kids:
        if end: yy = 24 + 44 * row[0]; row[0] += 1; xx = X[2]
        else: r = row[0]; yy = 24 + 44 * (r + (len(sub) - 1) / 2); xx = X[depth + 1]
        s.line(x, y, xx, yy, color="#777777", arrow=False, sw=1.6)
        mx, my = x + (xx - x) * 0.55, y + (yy - y) * 0.55; s.circle(mx, my, 13, stroke="none", fill="white"); s.text(mx, my + 6, Plain(lab), size=19)
        if end: s.rect(xx - 6, yy - 6, 12, 12, fill="#eeeeee", sw=1.4); s.text(xx + 18, yy + 6, Plain(end), size=18, color="gray", anchor="start"); s.text(xx + 80, yy + 6, Plain(f"from {WORD.index(end) + 1}"), size=16, color="gray", anchor="start")
        else: forks[path + lab] = (xx, yy); draw(sub, xx, yy, depth + 1, path + lab)


draw(T, X[0], 112, 0, "")
s.circle(X[0], 112, 7, fill="black")
(ax, ay), (bx, by) = forks["co"], forks["o"]
s.path(f"M{ax + 4},{ay + 11} C{ax + 24},{ay + 34} {bx + 24},{by - 34} {bx + 6},{by - 12}", color="darkorange", dash=True, sw=2)
for f, (x, y) in forks.items(): on = f == max(forks, key=len); s.circle(x, y, 9, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2.4 if on else 1.6)
s.save("img/tree.svg")
