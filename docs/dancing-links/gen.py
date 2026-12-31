"""dance: Bob steps out between Ann and Cleo, who join hands, and still knows both of them."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

s = SVG(520, 262)
def who(x, y, name, out=False):
    s.rect(x - 42, y - 22, 84, 44, stroke="blue" if out else "black", fill="#dde6ff" if out else "white", sw=1.8)
    s.text(x, y + 7, Plain(name), size=21, color="blue" if out else "black")
A, B, C = 60, 260, 460
for a, b in ((A, B), (B, C)):
    s.line(a + 44, 32, b - 45, 32, sw=2); s.line(b - 44, 46, a + 45, 46, sw=2)
for x, n in ((A, "Ann"), (B, "Bob"), (C, "Cleo")): who(x, 39, n)
s.line(A + 44, 140, C - 45, 140, sw=2); s.line(C - 44, 154, A + 45, 154, sw=2)
s.line(B - 44, 218, A + 38, 172, color="blue", dash=True, sw=2); s.line(B + 44, 218, C - 38, 172, color="blue", dash=True, sw=2)
for x, n in ((A, "Ann"), (C, "Cleo")): who(x, 147, n)
who(B, 230, "Bob", True)
s.save("img/dance.svg")
