"""The Aho-Corasick automaton of he, she, his, hers: trie edges, failure links and output links."""
from collections import deque

PATS = ["he", "she", "his", "hers"]
nxt, fail, out, word, label = [{}], [0], [0], [None], [""]
for p in PATS:
    v = 0
    for c in p:
        if c not in nxt[v]:
            nxt[v][c] = len(nxt); nxt.append({}); fail.append(0); out.append(0); word.append(None); label.append(label[v] + c)
        v = nxt[v][c]
    word[v] = p
q = deque(nxt[0].values())
while q:
    v = q.popleft()
    for c, u in nxt[v].items():
        f = fail[v]
        while f and c not in nxt[f]: f = fail[f]
        fail[u] = nxt[f][c] if c in nxt[f] and nxt[f][c] != u else 0
        out[u] = fail[u] if word[fail[u]] else out[fail[u]]
        q.append(u)
with open("dot/automaton.dot", "w") as f:
    f.write('digraph ac {\n  rankdir=LR; nodesep=0.25; ranksep=0.5;\n  node [fontname="Times", shape=circle, width=0.5, fixedsize=true, fontsize=12];\n  edge [fontname="Times", fontsize=12, arrowsize=0.6];\n')
    for v in range(len(nxt)):
        lab = label[v] or "ε"
        extra = ", shape=doublecircle, color=blue, fontcolor=blue" if word[v] else ""
        f.write(f'  n{v} [label="{lab}"{extra}];\n')
    for v in range(len(nxt)):
        for c, u in nxt[v].items():
            f.write(f'  n{v} -> n{u} [label="{c}"];\n')
    for v in range(1, len(nxt)):
        if fail[v]:
            f.write(f'  n{v} -> n{fail[v]} [style=dashed, color=gray, constraint=false];\n')
        if out[v]:
            f.write(f'  n{v} -> n{out[v]} [style=dotted, color=red, penwidth=1.5, constraint=false];\n')
    f.write("}\n")
print({label[v]: (label[fail[v]] or "ε", label[out[v]] if out[v] else None) for v in range(1, len(nxt))})
