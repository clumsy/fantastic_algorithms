"""Forward chaining on a small Horn formula: facts, rules, and the order in which variables become true."""
RULES = [([], "rain"), (["rain"], "wet"), (["wet", "cold"], "ice"), (["wet"], "slippery"), (["ice"], "closed"), ([], "cold"), (["closed", "slippery"], None)]
true, order, fired = set(), {}, []
changed = True
while changed:
    changed = False
    for i, (body, head) in enumerate(RULES):
        if i in fired or not all(b in true for b in body): continue
        fired.append(i); changed = True
        if head is None: order["⊥"] = len(order) + 1; break
        if head not in true: true.add(head); order[head] = len(order) + 1
    if "⊥" in order: break
with open("dot/chain.dot", "w") as f:
    f.write('digraph g {\n  rankdir=LR; nodesep=0.25; ranksep=0.45;\n  node [fontname="Times", fontsize=12];\n  edge [arrowsize=0.6];\n')
    vs = sorted({b for body, _ in RULES for b in body} | {h for _, h in RULES if h})
    for v in vs:
        f.write(f'  "{v}" [shape=box, style="rounded,filled", fillcolor="#eef2ff", color=blue, fontcolor=blue, label=<{v}<br/><font point-size="9" color="gray">step {order[v]}</font>>];\n' if v in order else f'  "{v}" [shape=box, style=rounded];\n')
    f.write('  bot [label="false", shape=box, style="rounded,filled", fillcolor="#ffe5e5", color=red, fontcolor=red];\n')
    for i, (body, head) in enumerate(RULES):
        r = f"r{i}"
        f.write(f'  {r} [shape=point, width=0.08, color={"blue" if i in fired else "gray"}];\n')
        for b in body: f.write(f'  "{b}" -> {r} [arrowhead=none, color={"blue" if i in fired else "gray"}];\n')
        f.write(f'  {r} -> {"bot" if head is None else chr(34) + head + chr(34)} [color={"blue" if i in fired else "gray"}];\n')
    f.write("}\n")
print("order", order, "fired", fired)
