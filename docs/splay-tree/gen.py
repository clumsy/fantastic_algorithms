"""Before/after pictures of the zig-zig and zig-zag splay steps, one Graphviz file each."""
import os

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
            col = ", color=red, fontcolor=red, penwidth=2" if n == "x" else ""
            f.write(f'  {n} [shape={"box" if leaf else "circle"}{col}];\n')
            if not leaf:
                for c in kids[n]:
                    f.write(f"  {n} -> {c};\n"); go(c)
        go(root)
        f.write("}\n")
for old in ("dot/zigzig.dot", "dot/zigzag.dot", "img/zigzig.svg", "img/zigzag.svg"):
    if os.path.exists(old): os.remove(old)
