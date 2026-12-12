"""tree: a small BK-tree of words under edit distance, each child on an edge labelled with its distance to its
parent. A search for words within 1 of "cat" computes d = 1 at the root "bat", so it follows only the edges
labelled 0 to 2 (blue) and skips the others (grey)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

def lev(a, b):
    p = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        c = [i] + [0] * len(b)
        for j in range(1, len(b) + 1): c[j] = min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] != b[j - 1]))
        p = c
    return p[-1]
words = ["bat", "cat", "bath", "boat", "books", "mat", "bats", "brother", "cart", "bo", "boot"]
root = {"w": words[0], "k": {}}
for w in words[1:]:
    n = root
    while True:
        d = lev(w, n["w"])
        if d in n["k"]: n = n["k"][d]
        else: n["k"][d] = {"w": w, "k": {}}; break
q, K = "cat", 1
s = SVG(640, 290)
pos = {}
def width(n): return max(1, sum(width(c) for c in n["k"].values()))
def place(n, x0, depth, visited):
    w = width(n) * 640 / width(root)
    x = x0 + w / 2; y = 30 + depth * 78
    pos[id(n)] = (x, y)
    xs = x0
    d = lev(q, n["w"])
    for j in sorted(n["k"]):
        c = n["k"][j]; cw = width(c) * 640 / width(root)
        go = visited and d - K <= j <= d + K
        cx, cy = xs + cw / 2, y + 78
        s.line(x, y + 14, cx, cy - 14, color="blue" if go else "#bbbbbb", arrow=False, sw=2 if go else 1)
        s.text((x + cx) / 2 + 9, (y + cy) / 2 + 4, str(j), size=15, color="blue" if go else "gray")
        place(c, xs, depth + 1, go)
        xs += cw
    col = "red" if visited and d <= K else ("black" if visited else "#aaaaaa")
    s.rect(x - 36, y - 14, 72, 28, stroke=col, fill="white", sw=2 if visited else 1)
    s.text(x, y + 6, n["w"], size=16, color=col)
place(root, 0, 0, True)
s.save("img/tree.svg")
