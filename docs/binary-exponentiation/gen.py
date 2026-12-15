"""x^13 by binary exponentiation: the bits of 13 from the lowest, the repeated squares
x, x^2, x^4, x^8, and the ones multiplied into the result where the bit is 1."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

n = 13
bits = [int(b) for b in bin(n)[2:][::-1]]          # lowest first
s = SVG(480, 250)
X0, DX = 60, 100
sup = lambda k: "x" + "".join("\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079"[int(d)] for d in str(k)) if k > 1 else "x"
for i, b in enumerate(bits):
    x = X0 + i * DX
    s.text(x, 30, f"bit {i}: {b}", size=13, color="blue" if b else "gray")
    s.rect(x - 30, 50, 60, 34, stroke="blue" if b else "#999999", fill="#dde6ff" if b else "none", sw=2 if b else 1)
    s.text(x, 73, sup(2 ** i), size=16)
    if i + 1 < len(bits):
        s.line(x + 30, 67, x + DX - 32, 67, color="gray", arrow=True)
        s.text(x + DX / 2, 61, "square", size=10, color="gray")
    if b:
        s.line(x, 84, x, 140, color="blue", arrow=True, sw=1.5)
acc, k = [], 0
for i, b in enumerate(bits):
    if b:
        k += 2 ** i
        acc.append(k)
        x = X0 + i * DX
        s.rect(x - 30, 142, 60, 34, stroke="black", sw=1)
        s.text(x, 165, sup(k), size=16)
for (i, j) in zip([i for i, b in enumerate(bits) if b], [i for i, b in enumerate(bits) if b][1:]):
    s.line(X0 + i * DX + 30, 159, X0 + j * DX - 32, 159, color="black", arrow=True)
    s.text((X0 + i * DX + X0 + j * DX) / 2, 153, "multiply", size=10, color="gray")
s.text(14, 210, f"13 = 1101 in binary: 3 squarings make x\u00b2, x\u2074, x\u2078, and 2 multiplications combine x, x\u2074, x\u2078 into x\u00b9\u00b3", size=11, color="gray", anchor="start")
s.text(14, 228, "5 multiplications instead of 12; for the exponent 10\u00b9\u2078, 82 instead of 10\u00b9\u2078 - 1", size=11, color="gray", anchor="start")
s.save("img/bits.svg")
print(bits, acc)

# russian peasant multiplication: 13 x 18 by halving 13 and doubling 18, adding the rows where the half is odd. The
# same loop with + instead of x is square and multiply: x^13 = x * x^4 * x^8.
m, n = 13, 18
rows, a, b = [], m, n
while a:
    rows.append((a, b)); a //= 2; b *= 2
total = sum(b for a, b in rows if a % 2)
assert total == m * n == 234 and [a for a, _ in rows] == [13, 6, 3, 1]
s = SVG(600, 230)
s.text(40, 30, "halve", size=13, color="gray", anchor="start")
s.text(120, 30, "double", size=13, color="gray", anchor="start")
s.text(200, 30, "keep?", size=13, color="gray", anchor="start")
for i, (a, b) in enumerate(rows):
    y = 62 + i * 30; odd = a % 2
    s.text(70, y, a, size=16, color="black" if odd else "gray", anchor="end")
    s.text(160, y, b, size=16, color="blue" if odd else "gray", anchor="end")
    s.text(200, y, "odd: add" if odd else "even", size=13, color="blue" if odd else "gray", anchor="start")
    if not odd:
        s.line(36, y - 5, 168, y - 5, color="gray", arrow=False)
s.line(100, 62 + len(rows) * 30 - 16, 168, 62 + len(rows) * 30 - 16, color="black", arrow=False)
s.text(160, 62 + len(rows) * 30 + 6, f"{total}", size=16, color="red", anchor="end")
s.text(200, 62 + len(rows) * 30 + 6, "= 18 + 72 + 144", size=13, color="red", anchor="start")
X = 480
s.text(X, 30, "same steps, powers", size=13, color="gray")
for i, (a, _) in enumerate(rows):
    y = 62 + i * 30; odd = a % 2
    s.text(X - 40, y, a, size=16, color="black" if odd else "gray", anchor="end")
    s.text(X - 10, y, "x" + ["", "²", "⁴", "⁸"][i], size=16, color="blue" if odd else "gray", anchor="start")
s.text(X, 62 + len(rows) * 30 + 6, "x¹³ = x · x⁴ · x⁸", size=15, color="red")
s.save("img/peasant.svg")
