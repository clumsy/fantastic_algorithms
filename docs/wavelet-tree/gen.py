"""Wavelet tree figure: each node shows its sequence and the bit for each element."""
A = [3, 1, 6, 4, 7, 2, 5, 0]


def node(a, lo, hi, path, out, edges):
    nid = "n" + path
    if lo == hi or not a:
        leaf = ", color=red, penwidth=2" if path == "010" else ""
        out.append(f'  {nid} [label=<<font point-size="12">{" ".join(map(str, a)) or "∅"}</font><br/><font point-size="9" color="gray">[{lo}]</font>>, shape=box, style=rounded{leaf}];')
        return nid
    mid = (lo + hi) // 2
    bits = ["0" if x <= mid else "1" for x in a]
    hl = path in ("", "0", "01")       # the path of kth(0, 8, 2) in the post
    seq = " ".join(map(str, a))
    out.append(f'  {nid} [label=<<font point-size="12">{seq}</font><br/><font point-size="12" color="blue">{" ".join(bits)}</font><br/><font point-size="9" color="gray">[{lo}..{hi}], 0 = ≤ {mid}</font>>, shape=box{", color=red, penwidth=2" if hl else ""}];')
    l = node([x for x in a if x <= mid], lo, mid, path + "0", out, edges)
    r = node([x for x in a if x > mid], mid + 1, hi, path + "1", out, edges)
    edges.append(f"  {nid} -> {l} [label=\" 0\"]; {nid} -> {r} [label=\" 1\"];")
    return nid


out, edges = [], []
node(A, 0, 7, "", out, edges)
with open("dot/tree.dot", "w") as f:
    f.write('digraph w {\n  node [fontname="Times"]; edge [fontname="Times", fontsize=11, arrowsize=0.6];\n')
    f.write("\n".join(out) + "\n" + "\n".join(edges) + "\n}\n")
