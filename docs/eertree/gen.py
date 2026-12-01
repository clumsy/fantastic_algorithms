"""Builds the eertree of the example word and writes it as a Graphviz file."""
S = "eertree"
ln, link, nxt, last, s = [-1, 0], [0, 0], [{}, {}], 1, ""


def climb(v, i):
    while True:
        j = i - ln[v] - 1
        if j >= 0 and s[j] == s[i]: return v
        v = link[v]


for c in S:
    s += c; i = len(s) - 1
    cur = climb(last, i)
    if c in nxt[cur]: last = nxt[cur][c]; continue
    node = len(ln)
    ln.append(ln[cur] + 2); nxt.append({})
    link.append(1 if ln[node] == 1 else nxt[climb(link[cur], i)][c])
    nxt[cur][c] = node; last = node

word = {0: "", 1: ""}
stack = [0, 1]
while stack:
    v = stack.pop()
    for c, w in nxt[v].items():
        word[w] = c if v == 0 else c + word[v] + c; stack.append(w)

with open("dot/tree.dot", "w") as f:
    f.write('digraph e {\n  node [fontname="Times", shape=box, style=rounded, height=0.35];\n  edge [fontname="Times", fontsize=12, arrowsize=0.6];\n')
    f.write('  0 [label="len −1", shape=circle, style="", fixedsize=true, width=0.6, fontsize=11];\n  1 [label="len 0", shape=circle, style="", fixedsize=true, width=0.6, fontsize=11];\n')
    for v in range(2, len(ln)):
        f.write(f'  {v} [label="{word[v]}"];\n')
    for v in range(len(ln)):
        for c, w in nxt[v].items():
            f.write(f'  {v} -> {w} [label="{c}"];\n')
    for v in range(2, len(ln)):                  # links to the length-0 root are left out
        if link[v] != 1: f.write(f'  {v} -> {link[v]} [style=dashed, color=blue, constraint=false];\n')
    f.write('  1 -> 0 [style=dashed, color=blue, constraint=false];\n')
    f.write("}\n")
print({word[v]: word[link[v]] or ('len 0' if link[v] == 1 else 'len -1') for v in range(2, len(ln))})
