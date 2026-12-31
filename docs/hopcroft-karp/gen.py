"""Runs Hopcroft-Karp phase by phase on the example and draws the matching after each phase."""
ADJ = {1: [1, 2], 2: [1], 3: [2, 3, 5], 4: [3], 5: [4]}
mL, mR = {}, {}


def phase():
    dist, q, found = {}, [], False
    for u in ADJ:
        if u not in mL: dist[u] = 0; q.append(u)
    for u in q:
        for v in ADJ[u]:
            w = mR.get(v)
            if w is None: found = True
            elif w not in dist: dist[w] = dist[u] + 1; q.append(w)
    paths = []

    def dfs(u, path):
        for v in ADJ[u]:
            w = mR.get(v)
            if w is None or (dist.get(w) == dist[u] + 1 and dfs(w, path + [(u, v), (w, v)])):
                if w is None: paths.append(path + [(u, v)])
                mL[u] = v; mR[v] = u; return True
        dist[u] = -1
        return False
    if found:
        for u in list(ADJ):
            if u not in mL: dfs(u, [])
    return found, paths


def draw(name, hl):
    with open(f"dot/{name}.dot", "w") as f:
        f.write('graph g {\n  rankdir=LR; nodesep=0.25; ranksep=1.6;\n  node [fontname="Times", fontsize=17, shape=box, style=rounded, width=0.85, height=0.42, fixedsize=true];\n')
        f.write("  { rank=same; " + " ".join(f"u{u}" for u in ADJ) + " }\n")
        f.write("  { rank=same; " + " ".join(f"v{v}" for v in range(1, 6)) + " }\n")
        for u in ADJ: f.write(f'  u{u} [label="{['Ann', 'Bob', 'Cleo', 'Dan', 'Eve'][u - 1]}"' + ("" if u in mL else ', style="rounded,dashed"') + "];\n")
        for v in range(1, 6): f.write(f'  v{v} [label="{['bar', 'grill', 'music', 'door', 'dishes'][v - 1]}"' + ("" if v in mR else ', style="rounded,dashed"') + "];\n")
        for i in range(1, 5): f.write(f"  u{i} -- u{i + 1} [style=invis]; v{i} -- v{i + 1} [style=invis];\n")
        for u, vs in ADJ.items():
            for v in vs:
                m = mL.get(u) == v
                attrs = ["penwidth=3" if m else "color=gray"]
                if (u, v) in hl: attrs = [f"color=red, penwidth={3 if m else 1.5}" + ("" if m else ", style=dashed")]
                f.write(f"  u{u} -- v{v} [{', '.join(attrs)}];\n")
        f.write("}\n")


_, p1 = phase()
before = dict(mL)
_, p2 = phase()
after = dict(mL)
path = set(p2[0])


def setm(m):
    mL.clear(); mL.update(m); mR.clear(); mR.update({v: u for u, v in m.items()})


setm(before); draw("phase1", path)    # the matching after phase 1, with phase 2's augmenting path
setm(after); draw("phase2", path)     # the perfect matching after phase 2
print("phase 1 paths", p1, "phase 2 paths", p2, "final", after)
