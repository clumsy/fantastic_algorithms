"""An RFC 6962 Merkle tree of 7 leaves, split at the largest power of two below the size (4 + 3, then 2 + 1). The
inclusion proof for leaf d4 is the three blue hashes; with d4 itself they recompute the red path up to the root."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG


def split(n):
    k = 1
    while k * 2 < n: k *= 2
    return k


nodes, edges = {}, []
def build(lo, hi, depth):                       # returns a node id; leaves are placed by index
    if hi - lo == 1:
        nid = f"d{lo}"; nodes[nid] = (lo, depth, True); return nid
    k = split(hi - lo)
    a, b = build(lo, lo + k, depth + 1), build(lo + k, hi, depth + 1)
    nid = f"[{lo},{hi})"; nodes[nid] = ((nodes[a][0] + nodes[b][0]) / 2, depth, False); edges.append((nid, a)); edges.append((nid, b))
    return nid


root = build(0, 7, 0)
target = "d4"
path, proof = [], []
def walk(lo, hi, i):
    nid = f"d{lo}" if hi - lo == 1 else f"[{lo},{hi})"; path.append(nid)
    if hi - lo == 1: return
    k = split(hi - lo)
    if i < lo + k: proof.append(f"d{lo + k}" if hi - lo - k == 1 else f"[{lo + k},{hi})"); walk(lo, lo + k, i)
    else: proof.append(f"d{lo}" if k == 1 else f"[{lo},{lo + k})"); walk(lo + k, hi, i)
walk(0, 7, 4)
maxd = max(d for _, d, _ in nodes.values())
s = SVG(520, 300)
X = lambda x: 40 + x * 72
Y = lambda d, leaf: 250 if leaf else 30 + d * 62
for a, b in edges:
    (x1, d1, l1), (x2, d2, l2) = nodes[a], nodes[b]
    on = a in path and b in path
    s.line(X(x1), Y(d1, l1) + 12, X(x2), Y(d2, l2) - 12, color="red" if on else "#999999", arrow=False, sw=2 if on else 1)
for nid, (x, d, leaf) in nodes.items():
    col = "red" if nid in path else "blue" if nid in proof else "black"
    if leaf: s.rect(X(x) - 18, Y(d, leaf) - 12, 36, 24, stroke=col, fill="white", sw=2 if col != "black" else 1)
    else: s.circle(X(x), Y(d, leaf), 12, stroke=col, fill="white", sw=2 if col != "black" else 1)
    s.text(X(x), Y(d, leaf) + 5, nid if leaf else "", size=12, color=col)
    if not leaf: s.text(X(x) + 16, Y(d, leaf) - 10, nid, size=10, color=col, anchor="start")
s.text(260, 292, "proof for d4, from the leaf up (blue): d5, d6, the root of [0,4); red: the path it recomputes", size=11, color="gray")
assert proof == ["[0,4)", "d6", "d5"], proof
s.save("img/tree.svg")
