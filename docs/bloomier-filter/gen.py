import sys
sys.path.insert(0, "../tools")
from svg import SVG

# a static map from four names to values, stored as XORs of three cells each
MAP = {"ann": 31, "bob": 42, "cy": 7, "di": 99}
SLOTS = {"ann": (0, 3, 6), "bob": (0, 4, 7), "cy": (1, 3, 7), "di": (2, 4, 6)}
M = 9


def build():
    order, removed = [], set()
    while len(removed) < len(MAP):
        for s in range(M):
            live = [k for k in SLOTS if k not in removed and s in SLOTS[k]]
            if len(live) == 1:
                order.append((live[0], s)); removed.add(live[0]); break
    cells = [0] * M
    for k, s in reversed(order):
        a, b, c = SLOTS[k]
        cells[s] = 0
        cells[s] = MAP[k] ^ cells[a] ^ cells[b] ^ cells[c]
    for k, (a, b, c) in SLOTS.items():
        assert cells[a] ^ cells[b] ^ cells[c] == MAP[k]
    return cells, order


cells, order = build()
CW = 52
X0 = 60
s = SVG(X0 + M * CW + 40, 200)
q = "cy"
for i in range(M):
    on = i in SLOTS[q]
    x = X0 + i * CW + (i // 3) * 10
    s.rect(x, 40, CW, 34, stroke="blue" if on else "black", sw=2 if on else 1)
    s.text(x + CW / 2, 62, cells[i], color="blue" if on else "black")
    s.text(x + CW / 2, 92, i, size=11, color="gray")
a, b, c = SLOTS[q]
s.text(X0, 130, f"get({q}) = C[{a}] ⊕ C[{b}] ⊕ C[{c}] = {cells[a]} ⊕ {cells[b]} ⊕ {cells[c]} = {cells[a] ^ cells[b] ^ cells[c]}", anchor="start", size=14, color="blue")
s.text(X0, 160, "stored: " + ", ".join(f"{k} → {v}" for k, v in MAP.items()) + "; the keys themselves are not stored", anchor="start", size=12, color="gray")
s.save("img/cells.svg")
print(cells, order)
