"""positions: Hamming(7,4) for the data 1 0 1 1. Positions 1 to 7 with their numbers in binary; parity bits at the
powers of two 1, 2, 4, data elsewhere. The codeword is computed below, then position 5 is flipped: the XOR of the
positions of the received 1 bits is 101 in binary, 5, which names the bad bit."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

def encode(d):
    c = [0] * 8; it = iter(d)
    for p in range(1, 8):
        if p & (p - 1): c[p] = next(it)
    s = 0
    for p in range(1, 8):
        if c[p]: s ^= p
    for j in range(3):
        if s >> j & 1: c[1 << j] = 1
    return c[1:]
data = [1, 0, 1, 1]
cw = encode(data)
rx = cw[:]; rx[4] ^= 1
syn = 0
for i, b in enumerate(rx):
    if b: syn ^= i + 1
assert syn == 5 and cw == [0, 1, 1, 0, 0, 1, 1], cw
C, X0 = 62, 150
s = SVG(640, 300)
labels = ["position", "in binary", "role", "sent", "received"]
for r, lab in enumerate(labels): s.text(X0 - 14, 40 + r * 44, lab, size=12, color="gray", anchor="end")
for p in range(1, 8):
    x = X0 + (p - 1) * C; par = not (p & (p - 1))
    s.text(x + C / 2, 40, p, size=14)
    s.text(x + C / 2, 84, format(p, "03b"), size=13, color="blue" if par else "black")
    s.text(x + C / 2, 128, "parity" if par else "data", size=12, color="blue" if par else "gray")
    s.rect(x + 8, 152, C - 16, 28, stroke="blue" if par else "black", fill="#dde6ff" if par else "none")
    s.text(x + C / 2, 171, cw[p - 1], size=14)
    bad = p == 5
    s.rect(x + 8, 196, C - 16, 28, stroke="red" if bad else "black", fill="#ffdede" if bad else "none", sw=2 if bad else 1)
    s.text(x + C / 2, 215, rx[p - 1], size=14, color="red" if bad else "black")
ones = [i + 1 for i, b in enumerate(rx) if b]
s.text(X0, 262, "received 1s at positions " + ", ".join(map(str, ones)) + ":  " + " ⊕ ".join(format(p, "03b") for p in ones) + f" = {syn:03b} = {syn}", size=13, color="red", anchor="start")
s.text(X0, 284, "the syndrome is the position of the flipped bit; for a codeword it is 000", size=12, color="gray", anchor="start")
s.save("img/positions.svg")
print(cw, rx, syn)

# three circles: the same codeword as a Venn diagram. Circle j holds the positions with bit j set, so each circle
# must hold an even number of 1s. Position 5 flipped: circles 1 and 4 fail, circle 2 passes, and only one region
# lies inside 1 and 4 but outside 2.
import math
s = SVG(600, 380)
C = {1: (240, 145), 2: (360, 145), 4: (300, 245)}
R = 92
region = {1: (200, 120), 2: (400, 120), 4: (300, 290), 3: (300, 100), 5: (250, 192), 6: (350, 192), 7: (300, 165)}
bad = [j for j in (1, 2, 4) if sum(rx[p - 1] for p in range(1, 8) if p & j) % 2]
assert bad == [1, 4]
for j, (cx, cy) in C.items():
    col = "red" if j in bad else "blue"
    s.circle(cx, cy, R, stroke=col, sw=2)
lab = {1: (150, 36), 2: (450, 36), 4: (300, 366)}
for j, (x, y) in lab.items():
    ones = sum(rx[p - 1] for p in range(1, 8) if p & j)
    s.text(x, y, f"check {j}: {ones} ones, " + ("odd" if j in bad else "even"), size=13, color="red" if j in bad else "blue")
for p, (x, y) in region.items():
    flipped = p == 5
    s.text(x, y + 4, rx[p - 1], size=18, color="red" if flipped else "black")
    s.text(x, y + 20, f"pos {p}", size=11, color="gray")
s.text(470, 250, "inside 1 and 4,", size=13, color="red", anchor="start")
s.text(470, 268, "outside 2:", size=13, color="red", anchor="start")
s.text(470, 286, "position 5", size=13, color="red", anchor="start")
s.save("img/circles.svg")
