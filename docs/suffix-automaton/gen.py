"""Write dot/automaton.dot: the suffix automaton of "abcbc", transitions solid, suffix links dashed red."""
S = "abcbc"
length, link, nxt = [0], [-1], [{}]
last = 0
for c in S:
    cur = len(length); length.append(length[last] + 1); link.append(-1); nxt.append({})
    p = last
    while p != -1 and c not in nxt[p]:
        nxt[p][c] = cur; p = link[p]
    if p == -1:
        link[cur] = 0
    else:
        q = nxt[p][c]
        if length[p] + 1 == length[q]:
            link[cur] = q
        else:
            clone = len(length); length.append(length[p] + 1); link.append(link[q]); nxt.append(dict(nxt[q]))
            while p != -1 and nxt[p].get(c) == q:
                nxt[p][c] = clone; p = link[p]
            link[q] = link[cur] = clone
    last = cur
# the strings of each state, for the labels
subs = {}
for i in range(len(S)):
    for j in range(i + 1, len(S) + 1):
        v = 0
        for ch in S[i:j]:
            v = nxt[v][ch]
        subs.setdefault(v, set()).add(S[i:j])
terminal, v = set(), last
while v > 0:
    terminal.add(v); v = link[v]
out = ['digraph sam {', '  rankdir=LR; nodesep=0.35; ranksep=0.55;', '  node [shape=circle, fontname="Times", fontsize=11, width=0.5, fixedsize=false];', '  edge [fontname="Times", fontsize=12];']
for v in range(len(length)):
    words = sorted(subs.get(v, {""}), key=len)
    label = "ε" if v == 0 else "<br/>".join(words)
    shape = ', shape=doublecircle' if v in terminal else ''
    out.append(f'  s{v} [label=<{label}>{shape}];')
for v in range(len(length)):
    for c, w in sorted(nxt[v].items()):
        out.append(f'  s{v} -> s{w} [label="{c}"];')
for v in range(1, len(length)):
    out.append(f'  s{v} -> s{link[v]} [style=dashed, color=red, arrowsize=0.6, constraint=false];')
out.append('}')
open("dot/automaton.dot", "w").write("\n".join(out) + "\n")
print(len(length), "states", sum(len(m) for m in nxt), "transitions", sorted(terminal))
