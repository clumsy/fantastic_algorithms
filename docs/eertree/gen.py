"""tree: the palindromes of eertree. Each grows from a shorter one with the same letter on both sides; the dashed arrow leads from
eertree to the longest one that it ends with (the arrows to the roots aren't drawn)."""
W = "eertree"
pal = list(dict.fromkeys(W[i:j] for j in range(1, 8) for i in range(j) if W[i:j] == W[i:j][::-1]))
assert sorted(pal) == sorted(["e", "ee", "r", "t", "rtr", "ertre", "eertree"])
arrow = {p: next((p[k:] for k in range(1, len(p)) if p[k:] == p[k:][::-1]), None) for p in pal}
assert arrow["eertree"] == "ee"
with open("dot/tree.dot", "w") as f:
    f.write('digraph e {\n  nodesep=0.45; ranksep=0.4;\n  node [fontname="Times", shape=box, style=rounded, fontsize=20, height=0.5, width=0.7];\n  edge [arrowsize=0.8];\n')
    f.write('  odd [style="rounded,dashed", color=gray, fontcolor=gray]; even [style="rounded,dashed", color=gray, fontcolor=gray];\n')
    for p in ("e", "r", "t", "rtr", "ertre", "eertree", "ee"):
        f.write(f'  n{p} [label="{p}"{", color=blue, fontcolor=blue, penwidth=2" if p == W else ""}];\n  {"n" + p[1:-1] if len(p) > 2 else "even" if len(p) == 2 else "odd"} -> n{p};\n')
    f.write(f'  n{W} -> n{arrow[W]} [style=dashed, color=blue, constraint=false];\n')
    f.write("}\n")
