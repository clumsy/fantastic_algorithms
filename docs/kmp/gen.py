import sys
sys.path.insert(0, "../tools")
from svg import SVG

P = "ababaca"
T = "bacbababaabcbab"


def prefix(p):
    pi, k = [0] * len(p), 0
    for i in range(1, len(p)):
        while k and p[i] != p[k]: k = pi[k - 1]
        if p[i] == p[k]: k += 1
        pi[i] = k
    return pi


PI = prefix(P)
CW, X0 = 30, 60

# 1. the pattern with its prefix function, and the border of p[0..4]
s = SVG(X0 + CW * len(P) + 200, 150)
s.text(X0 - 10, 41, "p", anchor="end", italic=True)
s.text(X0 - 10, 75, "π", anchor="end", italic=True)
for i, ch in enumerate(P):
    s.text(X0 + i * CW + CW / 2, 14, i, size=10, color="gray")
    s.rect(X0 + i * CW, 22, CW, CW)
    s.text(X0 + i * CW + CW / 2, 22 + CW / 2 + 5, ch)
    col = "red" if i == 4 else "black"
    s.rect(X0 + i * CW, 56, CW, CW, stroke=col, sw=2 if i == 4 else 1)
    s.text(X0 + i * CW + CW / 2, 56 + CW / 2 + 5, PI[i], color=col)
for a, b in [(0, 3), (2, 5)]:
    x1, x2 = X0 + a * CW + 3, X0 + b * CW - 3
    y = 98 + (a // 2) * 10
    s.path(f"M{x1},{y - 6} L{x1},{y} L{x2},{y} L{x2},{y - 6}", color="blue", arrow=False)
s.text(X0, 138, "π[4] = 3: \"aba\" is both a prefix and a suffix of \"ababa\"", anchor="start", size=13, color="blue")
s.save("img/prefix.svg")

# 2. a mismatch and the shift
def row(s, y, shift, matched, status):
    for j in range(len(P)):
        x = X0 + (shift + j) * CW
        if j < matched: fill, col = "#eef2ff", "blue"
        elif j == matched: fill, col = "white", "red"
        else: fill, col = "white", "gray"
        s.rect(x, y, CW, CW, stroke=col if j == matched else "black", fill=fill, sw=2 if j == matched else 1)
        s.text(x + CW / 2, y + CW / 2 + 5, P[j], color="gray" if j > matched else "black")
    s.text(X0 + (shift + len(P)) * CW + 12, y + CW / 2 + 5, status, anchor="start", size=12, color="gray")


s = SVG(X0 + CW * len(T) + 200, 170)
s.text(X0 - 10, 41, "text", anchor="end", italic=True)
for i, ch in enumerate(T):
    s.text(X0 + i * CW + CW / 2, 14, i, size=10, color="gray")
    s.rect(X0 + i * CW, 22, CW, CW, stroke="red" if i == 9 else "black", sw=2 if i == 9 else 1)
    s.text(X0 + i * CW + CW / 2, 22 + CW / 2 + 5, ch)
row(s, 70, 4, 5, "5 matched, then a ≠ c")
row(s, 120, 6, 3, "keep π[4] = 3, compare again")
s.save("img/shift.svg")

# 3. the automaton: forward edges in black, fall-back edges in gray, edges to 0 left out
delta = []
for k in range(len(P) + 1):
    delta.append({c: k + 1 if k < len(P) and P[k] == c else (delta[PI[k - 1]][c] if k else 0) for c in "abc"})
with open("dot/automaton.dot", "w") as f:
    f.write('digraph a {\n  rankdir=LR; nodesep=0.3;\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n  edge [fontname="Times", fontsize=11, arrowsize=0.6];\n')
    f.write(f'  {len(P)} [shape=doublecircle, width=0.45];\n')
    for k, row in enumerate(delta):
        for c, nxt in row.items():
            if nxt == k + 1:
                f.write(f'  {k} -> {nxt} [label="{c}", penwidth=1.5];\n')
            elif nxt > 0:
                f.write(f'  {k} -> {nxt} [label="{c}", color=gray, fontcolor=gray, constraint=false];\n')
    f.write("}\n")
print("pi", PI)
