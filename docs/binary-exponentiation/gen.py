"""Thirteen threes, joined in pairs: six nines and a three left over, then three times 81, then one 6561 and an 81 left over.
What is left over (red) is multiplied into the result: 3 * 81 * 6561 = 3^13."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain, Tex

sup = lambda k: "x" + "".join("\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079"[int(d)] for d in str(k)) if k > 1 else Tex("$x$")
s = SVG(470, 258)
count, value, over, y, D = 13, 3, [], 26, 26
while count:
    odd = count % 2
    for i in range(count):
        x = 24 + i * D * (1 if value == 3 else 1.25 if value == 9 else 1.8 if value == 81 else 2.4)
        step = D * (1 if value == 3 else 1.25 if value == 9 else 1.8)
        last = odd and i == count - 1
        if i % 2 == 0 and not last:
            s.rect(x - step * 0.44, y - 15, step * 1.88, 30, stroke="blue", fill="#eef2ff", sw=1.3)
        s.text(x, y + 6, Plain(str(value)), size=18, color="red" if last else "black", anchor="start" if value == 6561 else "middle")
    s.text(462, y + 6, Plain("nothing over" if not odd else f"{value} left over"), size=15, color="red" if odd else "gray", anchor="end")
    if odd: over.append(value)
    count //= 2; value *= value; y += 58
assert over == [3, 81, 6561] and 3 * 81 * 6561 == 3 ** 13 == 1594323
s.text(235, 250, Plain("3 · 81 · 6561 = 1,594,323"), size=18, color="red")
s.save("img/pairs.svg")

# russian peasant multiplication: 13 x 18 by halving 13 and doubling 18, adding the rows where the half is odd. The
# same loop with + instead of x is square and multiply: x^13 = x * x^4 * x^8.
m, n = 13, 18
rows, a, b = [], m, n
while a:
    rows.append((a, b)); a //= 2; b *= 2
total = sum(b for a, b in rows if a % 2)
assert total == m * n == 234 and [a for a, _ in rows] == [13, 6, 3, 1]
s = SVG(600, 250)
s.text(36, 30, "halve", size=17, color="gray", anchor="start")
s.text(106, 30, "double", size=17, color="gray", anchor="start")
s.text(200, 30, "keep?", size=17, color="gray", anchor="start")
for i, (a, b) in enumerate(rows):
    y = 66 + i * 34; odd = a % 2
    s.text(70, y, a, size=19, color="black" if odd else "gray", anchor="end")
    s.text(160, y, b, size=19, color="blue" if odd else "gray", anchor="end")
    s.text(200, y, "odd: add" if odd else "even", size=17, color="blue" if odd else "gray", anchor="start")
    if not odd:
        s.line(36, y - 5, 168, y - 5, color="gray", arrow=False)
s.line(100, 66 + len(rows) * 34 - 18, 168, 66 + len(rows) * 34 - 18, color="black", arrow=False)
s.text(160, 66 + len(rows) * 34 + 6, f"{total}", size=19, color="red", anchor="end")
s.text(200, 66 + len(rows) * 34 + 6, "= 18 + 72 + 144", size=17, color="red", anchor="start")
X = 480
s.text(X, 30, "same, with powers", size=17, color="gray")
for i, (a, _) in enumerate(rows):
    y = 66 + i * 34; odd = a % 2
    s.text(X - 40, y, a, size=19, color="black" if odd else "gray", anchor="end")
    s.text(X - 10, y, sup(2 ** i), size=19, color="blue" if odd else "gray", anchor="start")
s.text(X, 66 + len(rows) * 34 + 6, "x¹³ = x · x⁴ · x⁸", size=18, color="red")
s.save("img/peasant.svg")
