import sys
sys.path.insert(0, "../tools")
from svg import SVG

MASK = 0xFFFFFFFF


def imul(a, b):
    return (a * b) & MASK


def hash32(s):
    """Same as hash32 in the demo: FNV-1a then the murmur3 finaliser."""
    h = 2166136261
    for ch in s.encode("utf-16-le")[::2]:  # ASCII words: one code unit each
        h ^= ch
        h = imul(h, 16777619)
    h ^= h >> 16; h = imul(h, 0x85EBCA6B)
    h ^= h >> 13; h = imul(h, 0xC2B2AE35)
    h ^= h >> 16
    return h


def rho(bits):
    return bits.index("1") + 1


FRUIT = "apple banana cherry date elder fig grape honeydew kiwi lemon mango nectarine olive peach quince raspberry".split()
P = 3
SHOW = 16  # bits drawn per hash
CELL = 22


def bitrow(s, x, y, bits, idx_bits=0):
    """Draw bits; first idx_bits in blue, then leading zeros + first 1 in red."""
    r = rho(bits[idx_bits:])
    for i, b in enumerate(bits):
        if i < idx_bits:
            col = "blue"
        elif i < idx_bits + r:
            col = "red"
        else:
            col = "black"
        s.rect(x + i * CELL, y, CELL, CELL, stroke="black" if col == "black" else col)
        s.text(x + i * CELL + CELL / 2, y + CELL / 2 + 5, b, color=col if col != "black" else "gray", size=13)
    return r


def registers(s, x, y, M, label=None, highlight=None, w=40):
    for j, v in enumerate(M):
        hl = highlight if isinstance(highlight, (set, list)) else {highlight}
        col = "red" if j in hl else "black"
        s.rect(x + j * w, y, w, 30, stroke=col, sw=2 if col == "red" else 1)
        s.text(x + j * w + w / 2, y + 20, v, color=col)
        s.text(x + j * w + w / 2, y + 44, j, size=11)
    if label:
        s.text(x - 10, y + 20, label, anchor="end", italic=True)


def regs_for(words):
    M = [0] * (1 << P)
    for w in words:
        b = format(hash32(w), "032b")
        j = int(b[:P], 2)
        M[j] = max(M[j], rho(b[P:]))
    return M


# 1. leading zeros of a few hashes
s = SVG(640, 190)
for row, w in enumerate(["apple", "date", "fig", "kiwi", "elder"]):
    y = 10 + row * 34
    s.text(110, y + 16, w, anchor="end", italic=True)
    r = bitrow(s, 125, y, format(hash32(w), "032b")[:SHOW])
    s.text(125 + SHOW * CELL + 14, y + 16, f"ρ = {r}", anchor="start", color="red")
    s.text(125 + SHOW * CELL + 70, y + 16, f"P = 1/{2 ** r}", anchor="start", color="gray", size=13)
s.save("img/zeros.svg")

# 2. split one hash into register index and rank
w = "peach"
b = format(hash32(w), "032b")[:SHOW]
j = int(b[:P], 2)
s = SVG(640, 200)
s.text(110, 36, w, anchor="end", italic=True)
r = bitrow(s, 125, 20, b, idx_bits=P)
s.text(125 + P * CELL / 2, 14, f"j = {j}", color="blue", size=13)
s.text(125 + (P + r / 2) * CELL, 14, f"ρ = {r}", color="red", size=13)
M = regs_for(FRUIT[:FRUIT.index(w)])
before = M[j]
M[j] = max(M[j], r)
rx = 160
registers(s, rx, 120, M, label="M", highlight=j)
s.line(125 + P * CELL / 2, 44, rx + j * 40 + 20, 118, color="blue")
s.text(rx + j * 40 + 20 + 8, 100, f"max({before}, {r}) = {M[j]}", anchor="start", color="red", size=13)
s.save("img/split.svg")

# 3. all sixteen fruit
M = regs_for(FRUIT)
m = len(M)
s = SVG(640, 70)
registers(s, 160, 10, M, label="M")
s.save("img/registers.svg")
inv = sum(2.0 ** -v for v in M)
alpha = 0.7213 / (1 + 1.079 / m)
print("registers", M, "harmonic E =", round(alpha * m * m / inv, 1),
      "arithmetic E =", round(alpha * m * sum(2 ** v for v in M) / m, 1))

# 4. merging two sketches
A, B = FRUIT[:8], FRUIT[8:]
MA, MB = regs_for(A), regs_for(B)
MU = [max(a, b) for a, b in zip(MA, MB)]
assert MU == regs_for(FRUIT)
s = SVG(640, 220)
registers(s, 160, 10, MA, label="A", highlight={j for j in range(m) if MA[j] >= MB[j]})
registers(s, 160, 80, MB, label="B", highlight={j for j in range(m) if MB[j] > MA[j]})
registers(s, 160, 160, MU, label="max(A, B)")
s.save("img/merge.svg")
print("A", MA, "B", MB)
