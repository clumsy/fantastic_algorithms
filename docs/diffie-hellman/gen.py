"""Diffie-Hellman with toy numbers: p = 23 = 2 * 11 + 1 and g = 4, which generates the subgroup of order 11.
Alice keeps a = 3 and sends A = 4^3 mod 23; Bob keeps b = 7 and sends B = 4^7 mod 23; each raises what it received to
its own secret and both get the same number. Eve sees only p, g, A and B (gray)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

p, g, a, b = 23, 4, 3, 7
A, B = pow(g, a, p), pow(g, b, p)
sA, sB = pow(B, a, p), pow(A, b, p)
assert sA == sB
s = SVG(540, 230)
for x, name, col, sec, pub, other, sh in ((90, "Alice", "blue", f"a = {a}", f"A = 4^{a} mod 23 = {A}", f"B^a = {B}^{a} mod 23", sA),
                                          (450, "Bob", "red", f"b = {b}", f"B = 4^{b} mod 23 = {B}", f"A^b = {A}^{b} mod 23", sB)):
    s.text(x, 24, name, size=15, color=col)
    s.text(x, 48, "secret " + sec, size=12, color=col)
    s.text(x, 72, pub, size=12)
    s.text(x, 176, other + f" = {sh}", size=12, color=col)
s.line(170, 92, 370, 112, color="black")
s.text(270, 92, f"A = {A}", size=12)
s.line(370, 128, 170, 148, color="black")
s.text(270, 158, f"B = {B}", size=12)
s.rect(200, 186, 140, 34, stroke="#999999", fill="none", dash=True)
s.text(270, 200, "Eve sees p = 23, g = 4,", size=11, color="gray")
s.text(270, 214, f"A = {A}, B = {B}", size=11, color="gray")
s.text(270, 128, "public: p = 23, g = 4", size=11, color="gray")
s.save("img/exchange.svg")
print(A, B, sA)

# paint mixing: everyone sees the common yellow and the two mixtures sent, orange and green; each side adds its
# own secret colour to the other's mixture, and both end with the same brown. Unmixing paint is the hard part.
s = SVG(640, 330)
def pot(x, y, col, label, sub=""):
    s.rect(x - 22, y - 18, 44, 36, stroke="black", fill=col, sw=1.5)
    s.text(x, y + 36, label, size=13)
    if sub: s.text(x, y + 52, sub, size=11, color="gray")
s.text(130, 26, "Alice", size=15); s.text(510, 26, "Bob", size=15); s.text(320, 26, "seen by everyone", size=13, color="gray")
pot(320, 70, "gold", "common")
pot(70, 70, "red", "secret"); pot(570, 70, "blue", "secret")
pot(190, 170, "darkorange", "sends", "yellow + red"); pot(450, 170, "green", "sends", "yellow + blue")
s.line(215, 170, 425, 162, color="gray"); s.line(425, 178, 215, 178, color="gray")
pot(130, 275, "saddlebrown", "shared", "green + red"); pot(510, 275, "saddlebrown", "shared", "orange + blue")
s.line(95, 90, 168, 148, color="gray"); s.line(295, 85, 212, 150, color="gray")
s.line(545, 90, 472, 148, color="gray"); s.line(345, 85, 428, 150, color="gray")
s.line(70, 95, 115, 252, color="gray", dash=True); s.line(570, 95, 525, 252, color="gray", dash=True)
s.text(320, 310, "brown = yellow + red + blue either way", size=13, color="saddlebrown")
s.save("img/paint.svg")
