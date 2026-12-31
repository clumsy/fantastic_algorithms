"""tree: the text in four pieces, with the way to its 13th letter. insert: after "full_" has been put in behind the 9th letter."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

text = lambda t: t if isinstance(t, str) else text(t[0]) + text(t[1])
OLD = (("Hello", "_my_na"), ("me_is", "_Simon"))
NEW = ((("Hello", "_my_"), "full_"), ("na", ("me_is", "_Simon")))
assert text(OLD) == "Hello_my_name_is_Simon" and text(OLD)[12] == "e" and text(NEW) == "Hello_my_full_name_is_Simon"


def draw(tree, way, new, name, W, step, H=64):
    s = SVG(W, 0); nodes, lines, x = [], [], [0]

    def walk(t, d, path):
        if isinstance(t, str): p = ((x[0] + 0.5) * step, d); x[0] += 1
        else:
            a, b = walk(t[0], d + 1, path + "L"), walk(t[1], d + 1, path + "R"); p = ((a[0] + b[0]) / 2, d)
            lines.extend([(p, a, path + "L"), (p, b, path + "R")])
        nodes.append((t, p, path)); return p

    walk(tree, 0, ""); depth = max(p[1] for _, p, _ in nodes); Y = lambda d: 28 + d * H
    s.h = Y(depth) + 28
    for a, b, path in lines: on = way is not None and way.startswith(path); s.line(a[0], Y(a[1]), b[0], Y(b[1]), color="darkorange" if on else "#999999", arrow=False, sw=3.4 if on else 1.6)
    for t, (x_, d), path in nodes:
        on = way is not None and way.startswith(path); fresh = path in new; col = "darkorange" if on else "blue" if fresh else "black"; fill = "#ffe2d9" if on else "#dde6ff" if fresh else "white"
        if isinstance(t, str): w = 10 * len(t) + 14; s.rect(x_ - w / 2, Y(d) - 17, w, 34, stroke=col, fill=fill, sw=1.8); s.text(x_, Y(d) + 6, Plain(t), size=18, color=col)
        else: s.circle(x_, Y(d), 20, stroke=col, fill=fill, sw=1.8); s.text(x_, Y(d) + 7, Plain(str(len(text(t[0])))), size=19, color=col)
    s.save(f"img/{name}.svg")


draw(OLD, "RL", (), "tree", 480, 120)
draw(NEW, None, ("", "L", "LL", "R", "LR"), "insert", 556, 92)
