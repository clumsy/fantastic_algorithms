"""The Huffman tree of "abracadabra", built the way the demo's code builds it (ties to the older tree)."""
import heapq
import sys
sys.path.insert(0, "../tools")
from svg import SVG

TEXT = "abracadabra"
freq = {}
for c in TEXT:
    freq[c] = freq.get(c, 0) + 1
h, order = [], 0
for c, w in freq.items():
    heapq.heappush(h, (w, order, {"sym": c, "w": w})); order += 1
while len(h) > 1:
    a, b = heapq.heappop(h), heapq.heappop(h)
    heapq.heappush(h, (a[0] + b[0], order, {"w": a[0] + b[0], "l": a[2], "r": b[2]})); order += 1
root = h[0][2]

pos, nxt = {}, [0]
def place(t, d):
    if "sym" in t:
        pos[id(t)] = (nxt[0], d); nxt[0] += 1
    else:
        place(t["l"], d + 1); place(t["r"], d + 1)
        pos[id(t)] = ((pos[id(t["l"])][0] + pos[id(t["r"])][0]) / 2, d)
place(root, 0)
DX, DY, X0, Y0 = 70, 66, 40, 30
X = lambda t: X0 + pos[id(t)][0] * DX
Y = lambda t: Y0 + pos[id(t)][1] * DY
depth = max(d for _, d in pos.values())
s = SVG(X0 * 2 + (nxt[0] - 1) * DX, Y0 + depth * DY + 80)
codes = {}
def draw(t, code):
    if "sym" in t:
        codes[t["sym"]] = code
        s.rect(X(t) - 17, Y(t) - 15, 34, 30, fill="#eef2ff", stroke="blue")
        s.text(X(t), Y(t) + 1, t["sym"], size=15)
        s.text(X(t), Y(t) + 12, t["w"], size=9, color="gray")
        s.text(X(t), Y(t) + 32, code, size=12, color="blue")
        return
    for child, bit in ((t["l"], "0"), (t["r"], "1")):
        s.line(X(t), Y(t), X(child), Y(child), color="#999999", arrow=False)
        s.text((X(t) + X(child)) / 2 + (-9 if bit == "0" else 9), (Y(t) + Y(child)) / 2, bit, size=12, color="red")
        draw(child, code + bit)
    s.circle(X(t), Y(t), 14, fill="white")
    s.text(X(t), Y(t) + 5, t["w"], size=12)
draw(root, "")
bits = sum(freq[c] * len(codes[c]) for c in freq)
s.text(14, Y0 + depth * DY + 56, f'"{TEXT}": {bits} bits with these codes (blue), against {8 * len(TEXT)} in ASCII;', anchor="start", size=11, color="gray")
s.text(14, Y0 + depth * DY + 71, "circles hold the weights of the merged trees", anchor="start", size=11, color="gray")
s.save("img/tree.svg")
print(codes, bits)
