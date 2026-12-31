"""Blossom example: the graph with its blossom, the contracted graph, and the augmented matching."""
import math
POS = {"r": (0, 0), "a": (1.1, 0), "b": (2.2, 0)}
for i, v in enumerate("cdef"):                    # pentagon b, c, d, e, f
    t = math.pi - 2 * math.pi * (i + 1) / 5
    POS[v] = (3.15 + 0.95 * math.cos(t), 0.95 * math.sin(t))
POS["g"] = (POS["c"][0] + 0.2, POS["c"][1] + 1.0)
NAMES = dict(r="Ann", a="Bob", b="Cleo", c="Dan", d="Eve", e="Finn", f="Gus", g="Hal", B="five")
POS = {v: (1.25 * x, 1.25 * y) for v, (x, y) in POS.items()}
EDGES = ["ra", "ab", "bc", "cd", "de", "ef", "fb", "cg"]
CYCLE = {"bc", "cd", "de", "ef", "fb"}
PATH = ["ra", "ab", "fb", "ef", "de", "cd", "cg"]


def has(es, e): return e in es or e[::-1] in es


def write(name, matched, red=(), blue=(), nodes=POS, edges=EDGES):
    with open(f"dot/{name}.dot", "w") as f:
        f.write('graph g {\n  layout=neato;\n  node [fontname="Times", shape=circle, width=0.62, fixedsize=true, fontsize=17];\n')
        for v, (x, y) in nodes.items():
            free = not any(v in e for e in matched)
            extra = ", style=dashed" if free else ""
            if v in blue: extra += ", color=blue, fontcolor=blue, penwidth=2"
            lab = NAMES[v]
            f.write(f'  {v} [label="{lab}", pos="{x:.2f},{y:.2f}!"{extra}];\n')
        for e in edges:
            m, r = has(matched, e), has(red, e)
            attrs = (["penwidth=3"] if m else []) + (["color=red"] if r else [] if m else ["color=gray"]) + (["style=dashed"] if r and not m else [])
            f.write(f"  {e[0]} -- {e[1]}" + (f" [{', '.join(attrs)}]" if attrs else "") + ";\n")
        f.write("}\n")


before = ["ab", "cd", "ef"]
write("blossom", before, red=CYCLE, blue="b")
CPOS = {"r": (0, 0), "a": (1.4, 0), "B": (2.8, 0), "g": (4.2, 0)}
write("contracted", ["aB"], red=["ra", "aB", "Bg"], nodes=CPOS, edges=["ra", "aB", "Bg"], blue="B")
after = [e for e in EDGES if has(PATH, e) and not has(before, e)] + [e for e in before if not has(PATH, e)]
write("augmented", after, red=[e for e in PATH if not has(before, e)])
print("after", after)
