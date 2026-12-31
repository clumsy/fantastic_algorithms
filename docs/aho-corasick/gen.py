"""automaton: the map of he, she, his and hers. The four words are blue, the dashed arrows lead to the longest ending that is on
the map too (those to the start aren't drawn)."""
from collections import deque

WORDS = ["he", "she", "his", "hers"]
places = [""] + sorted({w[:k] for w in WORDS for k in range(1, len(w) + 1)}, key=lambda p: (len(p), p))
jump = {p: next(p[k:] for k in range(1, len(p) + 1) if p[k:] in places) for p in places if p}
assert {p: j for p, j in jump.items() if j} == {"sh": "h", "she": "he", "his": "s", "hers": "s"}
name = lambda p: "n" + p
with open("dot/automaton.dot", "w") as f:
    f.write('digraph ac {\n  rankdir=LR; nodesep=0.5; ranksep=0.55;\n  node [fontname="Times", shape=box, style=rounded, width=0.75, height=0.5, fontsize=20];\n  edge [arrowsize=0.8];\n')
    for p in places:
        f.write(f'  {name(p)} [label="{p or "start"}"{", color=blue, fontcolor=blue, penwidth=2" if p in WORDS else ""}];\n')
    for p in places[1:]: f.write(f"  {name(p[:-1])} -> {name(p)};\n")
    for p, j in jump.items():
        if j: f.write(f"  {name(p)} -> {name(j)} [style=dashed, color=gray, constraint=false];\n")
    f.write("}\n")
