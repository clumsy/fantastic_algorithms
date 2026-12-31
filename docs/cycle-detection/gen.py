"""rho: the walk x -> x^2 + 7 mod 22 from 0, a tail of three rooms and a circle of six"""
M, C, X0 = 22, 7, 0
f = lambda x: (x * x + C) % M

seq, seen = [], {}
x = X0
while x not in seen:
    seen[x] = len(seq)
    seq.append(x)
    x = f(x)
MU = seen[x]

# rho-shaped graph of the sequence
with open("dot/rho.dot", "w") as fh:
    fh.write('digraph rho {\n  rankdir=LR;\n  node [shape=circle, fontname="Times", width=0.5, fixedsize=true];\n')
    for i, v in enumerate(seq):
        attrs = ' [penwidth=2, color=red, fontcolor=red]' if i == MU else ''
        fh.write(f'  n{v} [label="{v}"]{";" if not attrs else ""}\n' if not attrs else f'  n{v} [label="{v}", penwidth=2, color=red, fontcolor=red];\n')
    for i, v in enumerate(seq):
        nxt = f(v)
        back = i == len(seq) - 1
        fh.write(f'  n{v} -> n{nxt}{" [constraint=false]" if back else ""};\n')
    fh.write("}\n")
