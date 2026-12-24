import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

S = "mississippi"


def duval(s):
    n, out, i = len(s), [], 0
    while i < n:
        j, k = i + 1, i
        while j < n and s[k] <= s[j]:
            k = i if s[k] < s[j] else k + 1
            j += 1
        while i <= k:
            out.append(s[i:i + j - k]); i += j - k
    return out


f = duval(S)
CW = 30
X0 = 30
s = SVG(X0 * 2 + len(S) * CW + 20, 110)
x = X0
colors = ["red", "blue"]
pos = 0
for t, w in enumerate(f):
    col = colors[t % 2]
    for ch in w:
        s.rect(x, 30, CW, CW, stroke=col, sw=2)
        s.text(x + CW / 2, 30 + CW / 2 + 5, ch, color=col)
        s.text(x + CW / 2, 22, pos, size=10, color="gray")
        x += CW; pos += 1
    x += 8
s.text(X0, 90, Tex(r" $\ge$ ".join(f)), anchor="start", size=14)
s.save("img/factors.svg")
print(f)
