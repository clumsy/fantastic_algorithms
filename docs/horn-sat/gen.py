"""chain: the facts and rules about the bus. What is certain is blue, and the rule that still waits is grey."""
RULES = [(["it rained"], "wet road"), (["wet road", "freezing"], "ice"), (["ice"], "no bus"), (["no bus", "car broken"], "walk")]
known = ["it rained", "freezing"]
for x in known:                                                                   # grows while we go through it
    known += [h for b, h in RULES if x in b and set(b) <= set(known) and h not in known]
assert known == ["it rained", "freezing", "wet road", "ice", "no bus"]
with open("dot/chain.dot", "w") as f:
    f.write('digraph g {\n  rankdir=LR; nodesep=0.3; ranksep=0.35;\n  node [fontname="Times", fontsize=15, shape=box, height=0.45, margin="0.12,0.05"];\n  edge [arrowsize=0.7, penwidth=1.3];\n')
    for v in dict.fromkeys(x for b, h in RULES for x in b + [h]):
        f.write(f'  "{v}" [style="rounded,filled", fillcolor="#eef2ff", color=blue, fontcolor=blue];\n' if v in known else f'  "{v}" [style="rounded,dashed", color=gray, fontcolor=gray];\n')
    for i, (body, head) in enumerate(RULES):
        col = "blue" if head in known else "gray"
        if len(body) == 1: f.write(f'  "{body[0]}" -> "{head}" [color={col}];\n'); continue
        f.write(f'  r{i} [shape=point, width=0.09, height=0.09, color={col}];\n')
        for b in body: f.write(f'  "{b}" -> r{i} [arrowhead=none, color={"blue" if b in known else "gray"}];\n')
        f.write(f'  r{i} -> "{head}" [color={col}];\n')
    f.write("}\n")
