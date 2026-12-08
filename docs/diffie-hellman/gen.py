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
