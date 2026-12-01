"""Treap figures as Graphviz files: key on top, priority below."""
KEYS = [(5, 91), (2, 63), (8, 77), (1, 12), (4, 40), (7, 55), (9, 30), (3, 18), (6, 25)]


class Node:
    def __init__(self, k, p):
        self.k, self.p, self.l, self.r = k, p, None, None


def split(t, key):
    if not t:
        return None, None
    if t.k < key:
        a, b = split(t.r, key); t.r = a; return t, b
    a, b = split(t.l, key); t.l = b; return a, t


def merge(a, b):
    if not a: return b
    if not b: return a
    if a.p > b.p:
        a.r = merge(a.r, b); return a
    b.l = merge(a, b.l); return b


def insert(t, k, p):
    a, b = split(t, k)
    return merge(merge(a, Node(k, p)), b)


def dot(fname, roots, hl=(), blue=(), labels=None):
    with open(fname, "w") as f:
        f.write('digraph t {\n  node [shape=circle, fontname="Times", width=0.62, fixedsize=true];\n  edge [arrowhead=none];\n')
        for ri, (title, root) in enumerate(roots):
            if title:
                f.write(f'  subgraph cluster{ri} {{ label="{title}"; fontname="Times"; style=dashed; color=gray;\n')
            stack = [root]
            while stack:
                n = stack.pop()
                if not n: continue
                col = ", color=red, fontcolor=red, penwidth=2" if n.k in hl else ", color=blue, fontcolor=blue, penwidth=2" if n.k in blue else ""
                f.write(f'  n{ri}_{n.k} [label=<<b>{n.k}</b><br/><font point-size="9" color="gray">{n.p}</font>>{col}];\n')
                for c in (n.l, n.r):
                    if c:
                        f.write(f"  n{ri}_{n.k} -> n{ri}_{c.k};\n")
                        stack.append(c)
                # keep left/right order with invisible placeholders
                if bool(n.l) != bool(n.r):
                    f.write(f'  ph{ri}_{n.k} [label="", style=invis, width=0.1];\n')
                    if n.l: f.write(f"  n{ri}_{n.k} -> ph{ri}_{n.k} [style=invis];\n")
                    else: f.write(f"  n{ri}_{n.k} -> ph{ri}_{n.k} [style=invis];\n")
            if title:
                f.write("  }\n")
        f.write("}\n")


def ordered_dot(fname, root, hl=(), blue=()):
    """Like dot() but emits children in left-to-right order so Graphviz keeps BST layout."""
    with open(fname, "w") as f:
        f.write('digraph t {\n  node [shape=circle, fontname="Times", width=0.62, fixedsize=true];\n  edge [arrowhead=none];\n  ordering=out;\n')

        def go(n):
            col = ", color=red, fontcolor=red, penwidth=2" if n.k in hl else ", color=blue, fontcolor=blue, penwidth=2" if n.k in blue else ""
            f.write(f'  n{n.k} [label=<<b>{n.k}</b><br/><font point-size="9" color="gray">{n.p}</font>>{col}];\n')
            for side, c in (("l", n.l), ("r", n.r)):
                if c:
                    f.write(f"  n{n.k} -> n{c.k};\n"); go(c)
                else:
                    f.write(f'  e{n.k}{side} [label="", style=invis, width=0.1]; n{n.k} -> e{n.k}{side} [style=invis];\n')
        go(root)
        f.write("}\n")


root = None
for k, p in KEYS:
    root = insert(root, k, p)
ordered_dot("dot/tree.dot", root)

# split at 5.5 -> keys < 6 and >= 6 (show as two trees)
import copy
a, b = split(copy.deepcopy(root), 6)
with open("dot/split.dot", "w") as f:
    f.write('digraph t {\n  node [shape=circle, fontname="Times", width=0.62, fixedsize=true];\n  edge [arrowhead=none];\n  ordering=out;\n')
    def go(n, pre, color):
        f.write(f'  {pre}{n.k} [label=<<b>{n.k}</b><br/><font point-size="9" color="gray">{n.p}</font>>, color={color}, fontcolor={color}];\n')
        for side, c in (("l", n.l), ("r", n.r)):
            if c: f.write(f"  {pre}{n.k} -> {pre}{c.k};\n"); go(c, pre, color)
            else: f.write(f'  {pre}e{n.k}{side} [label="", style=invis, width=0.1]; {pre}{n.k} -> {pre}e{n.k}{side} [style=invis];\n')
    f.write('  subgraph cluster_a { label="keys < 6"; fontname="Times"; style=dashed; color=gray;\n'); go(a, "a", "blue"); f.write("  }\n")
    f.write('  subgraph cluster_b { label="keys ≥ 6"; fontname="Times"; style=dashed; color=gray;\n'); go(b, "b", "red"); f.write("  }\n")
    f.write("}\n")

# insert 6.5? keep integers: insert 10 with high priority 95 -> becomes root
r2 = insert(copy.deepcopy(root), 10, 95)
ordered_dot("dot/insert.dot", r2, hl={10})


def show(n, d=0):
    return "" if not n else show(n.l, d + 1) + f"{'  ' * d}{n.k}/{n.p}\n" + show(n.r, d + 1)
print(show(root))
