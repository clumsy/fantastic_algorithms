import sys
sys.path.insert(0, "../tools")
from svg import SVG
from hashes import hash32

KEYS = ["ant", "bee", "cat", "dog", "eel", "fox", "gnu", "hen"]
GAMMA = 1.5


def build(keys):
    levels, rest, trace = [], list(keys), []
    for l in range(10):
        if not rest: break
        size = max(1, -(-int(GAMMA * len(rest) * 10) // 10))
        size = int(GAMMA * len(rest) + 0.999)
        pos = {k: hash32(k, l + 1) % size for k in rest}
        hits = [0] * size
        for k in rest: hits[pos[k]] += 1
        bits = [1 if h == 1 else 0 for h in hits]
        settled = [k for k in rest if hits[pos[k]] == 1]
        trace.append((size, dict(pos), bits, settled))
        rest = [k for k in rest if hits[pos[k]] != 1]
        levels.append(bits)
    return trace


trace = build(KEYS)
CW = 40
s = SVG(120 + 12 * CW + 30, 40 + len(trace) * 120)
offset = 0
for l, (size, pos, bits, settled) in enumerate(trace):
    y = 40 + l * 120
    s.text(20, y + 22, f"level {l}", anchor="start", italic=True)
    # keys above their cells
    by_pos = {}
    for k, p in pos.items(): by_pos.setdefault(p, []).append(k)
    for p in range(size):
        x = 110 + p * CW
        col = "blue" if bits[p] else ("red" if p in by_pos else "black")
        s.rect(x, y, CW, 30, stroke=col if p in by_pos else "black", sw=2 if p in by_pos else 1)
        s.text(x + CW / 2, y + 20, bits[p], color="blue" if bits[p] else "gray")
        s.text(x + CW / 2, y + 46, p, size=10, color="gray")
        if p in by_pos:
            for r, k in enumerate(by_pos[p]):
                s.text(x + CW / 2, y - 6 - r * 14, k, size=12, color="blue" if bits[p] else "red", italic=True)
    ranks = []
    c = 0
    for p in range(size):
        if bits[p]:
            ranks.append((p, offset + c)); c += 1
    s.text(110, y + 72, "index: " + ", ".join(f"{[k for k in by_pos[p]][0]}→{r}" for p, r in ranks), anchor="start", size=12, color="blue")
    offset += c
s.save("img/levels.svg")
for size, pos, bits, settled in trace:
    print(size, bits, settled)
