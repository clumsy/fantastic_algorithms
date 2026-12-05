"""The suffix tree of banana$: every suffix is a root-to-leaf path, edges carry substrings,
internal nodes are where suffixes branch; suffix links (dashed) join 'ana' to 'na' to 'a'."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = "banana$"
# build a naive suffix tree (compressed trie) for drawing
root = {}
for i in range(len(s)):
    node, suf = root, s[i:]
    node.setdefault(suf, {"#": i})
def compress(d):
    # turn a dict of suffix strings into a compressed trie
    out = {}
    groups = {}
    for k, v in d.items():
        groups.setdefault(k[0], []).append((k, v))
    for c, items in groups.items():
        if len(items) == 1:
            k, v = items[0]; out[k] = v; continue
        p = items[0][0]
        for k, _ in items:
            j = 0
            while j < len(p) and j < len(k) and p[j] == k[j]: j += 1
            p = p[:j]
        out[p] = compress({k[len(p):]: v for k, v in items})
    return out
T = compress(root)
pos, edges, labels, X = {}, [], {}, [0]
def place(d, path, depth):
    kids = sorted(d.items())
    xs = []
    for k, v in kids:
        if "#" in v and len(v) == 1:
            x = X[0]; X[0] += 1; pos[path + k] = (x, depth + 1); labels[path + k] = v["#"]
        else:
            x = place(v, path + k, depth + 1); pos[path + k] = (x, depth + 1)
        edges.append((path, path + k, k)); xs.append(x)
    return sum(xs) / len(xs)
rx = place(T, "", 0); pos[""] = (rx, 0)
s2 = SVG(480, 276)
P = lambda k: (30 + pos[k][0] * 70, 25 + pos[k][1] * 62)
for a, b, k in edges:
    (x1, y1), (x2, y2) = P(a), P(b)
    s2.line(x1, y1, x2, y2, color="black", arrow=False)
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; nx, ny = (y2 - y1) / L, -(x2 - x1) / L
    t = 0.62 if a == "" else 0.5
    s2.text(x1 + t * (x2 - x1) + 10 * nx, y1 + t * (y2 - y1) + 10 * ny + 4, k, size=12, color="blue")
for k, (x, y) in pos.items():
    (px, py) = P(k)
    if k in labels:
        s2.rect(px - 9, py - 9, 18, 18, stroke="black", fill="#eeeeee"); s2.text(px, py + 4, labels[k], size=11)
    else:
        s2.circle(px, py, 8, stroke="black", fill="white" if k else "black")
for a, b in (("ana", "na"), ("na", "a")):
    if a in pos and b in pos:
        (x1, y1), (x2, y2) = P(a), P(b)
        s2.path(f"M{x1},{y1} Q{(x1 + x2) / 2},{min(y1, y2) - 40} {x2 + (8 if x2 < x1 else -8)},{y2 - 6}", color="red", dash=True, arrow=True)
s2.text(14, 252, "squares: where each suffix starts; blue: edge labels, substrings of the text", size=11, color="gray", anchor="start")
s2.text(14, 268, "dashed red: suffix links from ana to na to a, which Ukkonen follows instead of rescanning", size=11, color="gray", anchor="start")
s2.save("img/banana.svg")
print(sorted(pos))
