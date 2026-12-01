"""Melds the two heaps of dot/meld.dot with the skew-heap rule and writes the result."""
class N:
    def __init__(s, k, l=None, r=None): s.k, s.l, s.r = k, l, r


def meld(a, b, path):
    if not a: return b
    if not b: return a
    if b.k < a.k: a, b = b, a
    path.append(a.k)
    m = meld(a.r, b, path)
    a.r = a.l; a.l = m
    return a


A = N(1, N(5), N(3, N(9), N(7)))
B = N(2, N(4), N(8))
path = []
root = meld(A, B, path)
with open("dot/result.dot", "w") as f:
    f.write('digraph r {\n  node [fontname="Times", shape=circle, width=0.45, fixedsize=true];\n  edge [arrowhead=none];\n  ordering=out;\n')
    def go(n):
        col = ', color=blue, fontcolor=blue, penwidth=2' if n.k in path else ''
        f.write(f'  n{n.k} [label="{n.k}"{col}];\n')
        for side, c in (("l", n.l), ("r", n.r)):
            if c: f.write(f"  n{n.k} -> n{c.k};\n"); go(c)
            else: f.write(f'  e{n.k}{side} [label="", style=invis, width=0.1]; n{n.k} -> e{n.k}{side} [style=invis];\n')
    go(root)
    f.write("}\n")
print("merge path", path)
