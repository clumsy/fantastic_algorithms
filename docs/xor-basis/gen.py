"""insert: 5, 9, 12 and 6 entering an XOR basis, bit by bit from the top. Each number is reduced by the basis number
of its leading bit until it gets a new leading bit (blue, a new basis number) or vanishes (12 = 9 xor 5)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
basis, rows = {}, []
for x in (5, 9, 12, 6):
    steps, y = [x], x
    while y:
        top = y.bit_length() - 1
        if top not in basis: basis[top] = y; break
        y ^= basis[top]; steps.append(y)
    rows.append((x, steps, y))
assert sorted(basis.values()) == [3, 5, 9] and rows[2][2] == 0
S = SVG(660, 210)
bits = lambda v: format(v, "04b")
for r, (x, steps, last) in enumerate(rows):
    y = 30 + r * 45
    S.text(40, y + 17, str(x), size=16, anchor="end")
    for k, v in enumerate(steps):
        x0 = 60 + k * 150
        col = "blue" if (k == len(steps) - 1 and v) else ("gray" if v == 0 else "black")
        for i, b in enumerate(bits(v)):
            S.rect(x0 + i * 24, y, 22, 24, stroke=col, fill="#dde6ff" if col == "blue" and b == "1" else "white")
            S.text(x0 + i * 24 + 11, y + 17, b, size=15, color=col)
        if k + 1 < len(steps):
            S.text(x0 + 116, y + 17, "xor " + str(steps[k] ^ steps[k + 1]), size=13, color="gray")
    S.text(560, y + 17, "new, bit " + str(last.bit_length() - 1) if last else "dependent", size=14, color="blue" if last else "gray", anchor="start")
S.save("img/insert.svg")
print("basis", basis)
