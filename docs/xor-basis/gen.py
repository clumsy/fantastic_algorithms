"""switches: four switches, each wired to two of the lamps A to D. Switch 3 (red) does the same as 1 and 2 together."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

wires = {1: "BD", 2: "AD", 3: "AB", 4: "BC"}
assert set(wires[1]) ^ set(wires[2]) == set(wires[3])
s = SVG(560, 250)
sx = lambda k: 100 + (k - 1) * 120
lx = {c: 100 + i * 120 for i, c in enumerate("ABCD")}
for k, w in wires.items():
    for c in w: s.line(sx(k), 62, lx[c], 182, color="red" if k == 3 else "black", arrow=False, sw=2.2 if k == 3 else 1.6)
for k in wires:
    s.rect(sx(k) - 22, 22, 44, 40, stroke="red" if k == 3 else "black", fill="white", sw=1.6)
    s.text(sx(k), 49, Plain(str(k)), size=21, color="red" if k == 3 else "black")
for c, x in lx.items():
    s.circle(x, 204, 22, stroke="blue", fill="#dde6ff"); s.text(x, 211, Plain(c), size=21, color="blue")
s.save("img/switches.svg")
