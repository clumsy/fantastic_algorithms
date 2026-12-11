"""flow: two people encrypt their numbers under one public key and send the ciphertexts to a server, which
multiplies them without being able to read either; the key holder decrypts the product and gets the sum."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(640, 230)
def box(x, y, w, h, lines, col, fill):
    s.rect(x, y, w, h, stroke=col, fill=fill, sw=1.5)
    for k, t in enumerate(lines):
        s.text(x + w / 2, y + h / 2 + 6 + (k - (len(lines) - 1) / 2) * 20, t, size=16, color=col)
box(10, 20, 150, 56, ["Alice: a = 17", "E(a) = c₁"], "blue", "#e8eeff")
box(10, 150, 150, 56, ["Bob: b = 25", "E(b) = c₂"], "blue", "#e8eeff")
box(240, 85, 170, 60, ["server: c₁ · c₂ mod n²", "reads neither"], "#555555", "#f2f2f2")
box(490, 85, 140, 60, ["key holder:", "D(c₁ c₂) = 42"], "darkgreen", "#e6f4e6")
s.line(160, 48, 240, 100, color="gray", sw=1.5)
s.line(160, 178, 240, 130, color="gray", sw=1.5)
s.line(410, 115, 490, 115, color="gray", sw=1.5)
s.text(200, 60, "c₁", size=15, color="gray"); s.text(200, 176, "c₂", size=15, color="gray")
s.text(450, 106, "E(a + b)", size=15, color="gray")
s.save("img/flow.svg")
