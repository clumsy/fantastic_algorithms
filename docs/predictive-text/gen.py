"""trie: the five words of the post in a tree of beginnings. Below each beginning stands its most frequent word."""
WORDS = [("to", 40), ("tree", 6), ("the", 50), ("this", 25), ("they", 30)]
new = lambda: {"next": {}, "note": None, "f": -1}
root = new()
for w, f in WORDS:
    n = root
    for c in w:
        n = n["next"].setdefault(c, new())
        if f > n["f"]: n["note"], n["f"] = w, f
t = root["next"]["t"]
assert (t["note"], t["next"]["h"]["note"], t["next"]["r"]["note"]) == ("the", "the", "tree")
with open("dot/trie.dot", "w") as out:
    out.write('digraph t {\n  nodesep=0.35; ranksep=0.35;\n  node [fontname="Times", shape=box, style=rounded, fontsize=18, height=0.5, width=0.8];\n  edge [arrowsize=0.7];\n')
    out.write('  r [label="start"];\n')
    def go(n, name, begin):
        for c, m in sorted(n["next"].items()):
            b = begin + c; hl = ", color=blue, fontcolor=blue, penwidth=2" if b == "th" else ""
            out.write(f'  n{b} [label=<{b}<br/><font point-size="16" color="gray">{m["note"]}</font>>{hl}];\n  {name} -> n{b}{" [color=blue, penwidth=2]" if b in ("t", "th") else ""};\n')
            go(m, "n" + b, b)
    go(root, "r", "")
    out.write("}\n")
