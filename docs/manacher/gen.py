"""mirror: "was it a car or a cat I saw" with the number of palindromes around each letter; the C on the right copies its number
from the C on the left."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T = "WASITACARORACATISAW"
n = len(T); d = []
for i in range(n):
    k = 1
    while i - k >= 0 and i + k < n and T[i - k] == T[i + k]: k += 1
    d.append(k)
a, b = 6, n - 1 - 6
assert T == T[::-1] and T[a] == T[b] == "C" and d[a] == d[b] == 2 and d[9] == 10 and sum(d) == n + 9 + 2
W, Y = 31, 62
s = SVG(8 + n * W, 158)
cx = lambda i: 4 + W * (i + 0.5)
for i, x in enumerate(T):
    on = i in (a - 1, a, a + 1, b - 1, b, b + 1)
    s.rect(4 + i * W, Y, W, 40, stroke="gray", fill="#dde6ff" if on else "white", sw=1.2)
    s.text(cx(i), Y + 28, Plain(x), size=22, color="blue" if on else "red" if i == 9 else "black")
    s.text(cx(i), Y + 68, Plain(str(d[i])), size=20, color="blue" if i in (a, b) else "red" if i == 9 else "gray")
s.path(f"M{cx(a)},{Y - 4} C{cx(a)},{Y - 60} {cx(b)},{Y - 60} {cx(b)},{Y - 6}", color="blue", sw=2)
s.line(cx(9), Y + 76, cx(9), Y + 94, color="red", arrow=False, sw=1.6, dash=True)
s.save("img/mirror.svg")
