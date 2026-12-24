import sys
sys.path.insert(0, "../tools")
from svg import Plain, SVG, Tex

# A tiny worked example with hand-chosen slots (3 blocks of 3), fingerprints 8-bit.
KEYS = {"cat": ((0, 3, 6), 0x5A), "dog": ((0, 4, 7), 0x3C), "emu": ((1, 3, 7), 0xA1), "fox": ((2, 4, 6), 0x0F)}
M = 9


def peel():
    count = [0] * M
    users = [[] for _ in range(M)]
    for k, (sl, _) in KEYS.items():
        for s in sl:
            count[s] += 1; users[s].append(k)
    order, removed = [], set()
    changed = True
    while changed:
        changed = False
        for s in range(M):
            live = [k for k in users[s] if k not in removed]
            if len(live) == 1:
                k = live[0]
                order.append((k, s)); removed.add(k); changed = True
                break
    return order


order = peel()
B = [0] * M
assigned = {}
for k, s in reversed(order):
    sl, fp = KEYS[k]
    B[s] = 0
    B[s] = fp ^ B[sl[0]] ^ B[sl[1]] ^ B[sl[2]]
    assigned[k] = s
for k, (sl, fp) in KEYS.items():
    assert B[sl[0]] ^ B[sl[1]] ^ B[sl[2]] == fp, k

CW = 52
X0, Y0 = 70, 130


def array(s, vals, hl=None, color="red", y=Y0, show=True):
    for i in range(M):
        on = hl is not None and i in hl
        blockgap = (i // 3) * 10
        x = X0 + i * CW + blockgap
        s.rect(x, y, CW, 32, stroke=color if on else "black", sw=2 if on else 1)
        s.text(x + CW / 2, y + 21, (Plain(f"{vals[i]:02X}") if show else "") if vals is not None else "", color=color if on else "black", size=14)
        s.text(x + CW / 2, y + 48, i, size=11, color="gray")
    for b in range(3):
        s.text(X0 + b * (3 * CW + 10) + 1.5 * CW, y + 66, f"block {b}", size=12, color="gray")


def cx(i):
    return X0 + i * CW + (i // 3) * 10 + CW / 2


# 1. hypergraph: each key points to its three slots
s = SVG(X0 + M * CW + 40, 210)
names = list(KEYS)
for n_i, k in enumerate(names):
    kx = X0 + (n_i + 0.5) * (M * CW + 20) / len(names)
    s.text(kx, 26, k, size=15, italic=True)
    for sl in KEYS[k][0]:
        s.line(kx, 32, cx(sl), Y0 - 2, color="gray")
array(s, None)
s.save("img/slots.svg")

# 2. peeling order
rows = [(k, s_, KEYS[k][0]) for k, s_ in order]
W = 520
s = SVG(W, 30 + 26 * (len(rows) + 1))
hdr = ["step", "slot used once", "key", "its slots"]
xs = [40, 170, 290, 400]
for c, h in enumerate(hdr):
    s.text(xs[c], 24, h, italic=True, size=14)
s.line(10, 32, W - 10, 32, arrow=False)
for r, (k, s_, sl) in enumerate(rows):
    y = 30 + 26 * (r + 1) + 12
    for c, v in enumerate([r + 1, s_, k, ", ".join(map(str, sl))]):
        s.text(xs[c], y, v, size=14, color="red" if c == 1 else "black")
s.save("img/peel.svg")

# 3. final array with one query
s = SVG(X0 + M * CW + 40, 150)
q = "cat"
sl, fp = KEYS[q]
array(s, B, hl=set(sl), color="blue", y=40)
x = r" \oplus ".join(rf"\text{{{B[i]:02X}}}" for i in sl)
s.text(X0, 140, Tex(rf"has({q}): $B[{sl[0]}] \oplus B[{sl[1]}] \oplus B[{sl[2]}] = {x} = \text{{{B[sl[0]] ^ B[sl[1]] ^ B[sl[2]]:02X}}} = \text{{fingerprint}}(\text{{{q}}})$"), anchor="start", size=13, color="blue")
s.save("img/query.svg")
print("order", order, "B", [f"{b:02X}" for b in B])
