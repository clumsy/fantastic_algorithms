"""dot/tree.dot: the tree of 3 + 4 * 2 / (1 - 5) ^ 2 ^ 3, built by applying the precedence and associativity rules
by hand; the post's test checks that both parsers build exactly this tree."""
import os
os.makedirs("dot", exist_ok=True)
tree = ("+", 3, ("/", ("*", 4, 2), ("^", ("-", 1, 5), ("^", 2, 3))))
def value(t):
    if isinstance(t, int): return t
    a, b = value(t[1]), value(t[2])
    return {"+": a + b, "-": a - b, "*": a * b, "/": a / b, "^": a ** b}[t[0]]
assert value(tree) == 3 + 8 / 65536
lines, k = ['digraph g {', '  node [fontname="Times", fontsize=18, shape=circle, width=0.45, fixedsize=true]; edge [arrowhead=none];'], [0]
def walk(t):
    i = k[0]; k[0] += 1
    if isinstance(t, int):
        lines.append(f'  n{i} [label="{t}", shape=box, width=0.4, height=0.4, color=gray];'); return i
    lines.append(f'  n{i} [label="{t[0]}", color={"red" if t[0] == "^" else "blue"}, fontcolor={"red" if t[0] == "^" else "blue"}];')
    for c in t[1:]: j = walk(c); lines.append(f"  n{i} -> n{j};")
    return i
walk(tree); lines.append("}")
open("dot/tree.dot", "w").write("\n".join(lines) + "\n")
print("value", value(tree))
