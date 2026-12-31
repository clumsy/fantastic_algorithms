"""fold: the chain from 7 to 1 before and after a question for 1. The four small pictures show the two moves, one Graphviz file each."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

TREES = {
    "zigzig-before": ("z", {"z": ("y", "D"), "y": ("x", "C"), "x": ("A", "B")}),
    "zigzig-after": ("x", {"x": ("A", "y"), "y": ("B", "z"), "z": ("C", "D")}),
    "zigzag-before": ("z", {"z": ("y", "D"), "y": ("A", "x"), "x": ("B", "C")}),
    "zigzag-after": ("x", {"x": ("y", "z"), "y": ("A", "B"), "z": ("C", "D")}),
}
for name, (root, kids) in TREES.items():
    with open(f"dot/{name}.dot", "w") as f:
        f.write('digraph s {\n  node [fontname="Times", width=0.4, height=0.4, fixedsize=true];\n  edge [arrowhead=none];\n  ordering=out;\n')
        def go(n):
            leaf = n not in kids
            col = ", color=blue, fontcolor=blue, penwidth=2" if n == "x" else ""
            f.write(f'  {n} [shape={"box" if leaf else "circle"}{col}];\n')
            if not leaf:
                for c in kids[n]:
                    f.write(f"  {n} -> {c};\n"); go(c)
        go(root)
        f.write("}\n")

before = (7, (6, (5, (4, (3, (2, (1, 0, 0), 0), 0), 0), 0), 0), 0)


def over(t, left):
    """the left (or right) child goes over t"""
    k, a, b = t
    return (a[0], a[1], (k, a[2], b)) if left else (b[0], (k, a, b[1]), b[2])


def ask(t, key):
    if not t or t[0] == key: return t
    k, a, b = t
    if key < k:
        if not a: return t
        if key < a[0]: t = over((k, (a[0], ask(a[1], key), a[2]), b), True)
        elif key > a[0]:
            a = (a[0], a[1], ask(a[2], key)); t = (k, over(a, False) if a[2] else a, b)
        return over(t, True) if t[1] else t
    return t


def depths(t, d=0): return {} if not t else {t[0]: d, **depths(t[1], d + 1), **depths(t[2], d + 1)}


after = ask(before, 1)
assert depths(after) == {1: 0, 2: 3, 3: 4, 4: 2, 5: 3, 6: 1, 7: 2}
s = SVG(600, 334)
for t, x0 in ((before, 0), (after, 320)):
    d = depths(t); X = lambda k: x0 + 22 + 37 * (k - 1); Y = lambda k: 24 + 48 * d[k]
    def lines(t):
        for c in t[1:]:
            if c: s.line(X(t[0]), Y(t[0]), X(c[0]), Y(c[0]), color="gray", arrow=False, sw=1.6); lines(c)
    lines(t)
    for k in d:
        on = k == 1
        s.circle(X(k), Y(k), 17, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2.4 if on else 1.3)
        s.text(X(k), Y(k) + 7, Plain(str(k)), size=19, color="blue" if on else "black")
s.line(262, 150, 312, 150, color="gray", sw=2)
s.save("img/fold.svg")
