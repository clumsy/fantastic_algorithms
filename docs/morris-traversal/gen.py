"""A search tree in the middle of a Morris traversal: the threads made on the way down (red)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

KEYS = [6, 3, 9, 1, 5, 8, 10, 4, 7]
L, R = {}, {}
root = KEYS[0]
for k in KEYS[1:]:
    t = root
    while True:
        side = L if k < t else R
        if t in side:
            t = side[t]
        else:
            side[t] = k; break
pos, nxt = {}, [0]
def place(t, d):
    if t in L: place(L[t], d + 1)
    pos[t] = (nxt[0], d); nxt[0] += 1
    if t in R: place(R[t], d + 1)
place(root, 0)
DX, DY, X0, Y0 = 56, 70, 40, 34
X = lambda t: X0 + pos[t][0] * DX
Y = lambda t: Y0 + pos[t][1] * DY
# walk until cur reaches 1, recording threads
threads, cur = [], root
while cur in L:
    pred = L[cur]
    while pred in R: pred = R[pred]
    threads.append((pred, cur)); cur = L[cur]
s = SVG(X0 * 2 + (nxt[0] - 1) * DX, Y0 + 3 * DY + 70)
for t in KEYS:
    for side in (L, R):
        if t in side:
            s.line(X(t), Y(t), X(side[t]), Y(side[t]), color="#999999", arrow=False)
for a, b in threads:                             # curved, from the predecessor's right side up to the node
    x1, y1, x2, y2 = X(a) + 14, Y(a) - 6, X(b) + 10, Y(b) + 12
    s.path(f"M{x1},{y1} C{x1 + 40},{y1 - 20} {x2 + 30},{y2 + 30} {x2},{y2}", color="red", dash=True)
for t in KEYS:
    s.circle(X(t), Y(t), 15, fill="white", stroke="blue" if t == cur else "black", sw=2.5 if t == cur else 1)
    s.text(X(t), Y(t) + 5, t, size=14)
s.text(14, Y0 + 3 * DY + 44, f"on the way down to {cur} (blue), the predecessors " + " and ".join(str(a) for a, _ in threads) + " got a right link back to " + " and ".join(str(b) for _, b in threads), anchor="start", size=11, color="gray")
s.text(14, Y0 + 3 * DY + 60, f"(red); {cur} has no left child, so it is visited, and its thread leads back to {threads[-1][1]}, which then removes it", anchor="start", size=11, color="gray")
s.save("img/threads.svg")
print(threads, cur)
