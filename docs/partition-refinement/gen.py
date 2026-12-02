"""Minimising a DFA by partition refinement: states with the same colour are equivalent."""
DELTA = {0: (1, 2), 1: (1, 3), 2: (1, 2), 3: (1, 4), 4: (1, 2), 5: (4, 5)}   # states, letters a and b
ACC = {4}
n = 6
cls = [1 if q in ACC else 0 for q in range(n)]
rounds = [cls[:]]
while True:
    sig = [(cls[q], cls[DELTA[q][0]], cls[DELTA[q][1]]) for q in range(n)]
    ids = {}
    new = [ids.setdefault(s, len(ids)) for s in sig]
    rounds.append(new)
    if len(set(new)) == len(set(cls)): break
    cls = new
COL = ["blue", "darkgreen", "darkorange", "purple", "red", "teal"]
with open("dot/dfa.dot", "w") as f:
    f.write('digraph d {\n  rankdir=LR; nodesep=0.3;\n  node [fontname="Times", shape=circle, width=0.45, fixedsize=true];\n  edge [fontname="Times", fontsize=11, arrowsize=0.6];\n  start [shape=point, width=0.05]; start -> 0;\n')
    for q in range(n):
        f.write(f'  {q} [color={COL[cls[q]]}, fontcolor={COL[cls[q]]}, penwidth=2{", shape=doublecircle, width=0.5" if q in ACC else ""}];\n')
    for q, (a, b) in DELTA.items():
        if a == b: f.write(f'  {q} -> {a} [label="a,b"];\n')
        else: f.write(f'  {q} -> {a} [label="a"];\n  {q} -> {b} [label="b"];\n')
    f.write("}\n")
print("rounds", rounds)
