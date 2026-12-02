"""A small vocabulary in a trie; each node is labelled with the most frequent word below it."""
WORDS = [("the", 50), ("then", 9), ("they", 30), ("this", 25), ("tree", 6), ("trie", 2), ("to", 40), ("toe", 1)]
root = {"kids": {}, "best": None, "f": -1, "word": None}
for w, f in WORDS:
    n = root
    for node in [n]:
        pass
    path = [root]
    for c in w:
        n = n["kids"].setdefault(c, {"kids": {}, "best": None, "f": -1, "word": None})
        path.append(n)
    n["word"] = w
    for m in path:
        if f > m["f"]: m["best"], m["f"] = w, f
ids = {}
with open("dot/trie.dot", "w") as out:
    out.write('digraph t {\n  node [fontname="Times", shape=box, style=rounded, fontsize=12, height=0.3];\n  edge [fontname="Times", fontsize=12, arrowsize=0.6];\n')
    def go(n, name, prefix):
        hl = ', color=blue, fontcolor=blue, penwidth=2' if prefix == "th" else ''
        tag = f'{prefix or "ε"}' + (" ✓" if n["word"] else "")
        out.write(f'  {name} [label=<{tag}<br/><font point-size="10" color="gray">→ {n["best"]}</font>>{hl}];\n')
        for c, m in sorted(n["kids"].items()):
            child = name + "_" + c
            out.write(f'  {name} -> {child} [label="{c}"];\n')
            go(m, child, prefix + c)
    go(root, "r", "")
    out.write("}\n")
