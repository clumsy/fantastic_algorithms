import sys
sys.path.insert(0, "../tools")
from svg import SVG

S = "aabxaabxcaabxaabxay"


def z_array(s):
    n, Z, l, r, trace = len(s), [0] * len(s), 0, 0, []
    for i in range(1, n):
        k = min(r - i, Z[i - l]) if i < r else 0
        start = k
        while i + k < n and s[k] == s[i + k]:
            k += 1
        Z[i] = k
        trace.append((i, l, r, start, k))
        if i + k > r:
            l, r = i, i + k
    return Z, trace


Z, trace = z_array(S)
CW = 28
X0 = 50

# 1. string with Z values
s = SVG(X0 + CW * len(S) + 20, 110)
s.text(X0 - 10, 41, "s", anchor="end", italic=True)
s.text(X0 - 10, 75, "Z", anchor="end", italic=True)
for i, ch in enumerate(S):
    s.text(X0 + i * CW + CW / 2, 14, i, size=10, color="gray")
    s.rect(X0 + i * CW, 22, CW, CW)
    s.text(X0 + i * CW + CW / 2, 22 + CW / 2 + 5, ch)
    col = "red" if Z[i] >= 4 else "black"
    s.rect(X0 + i * CW, 56, CW, CW, stroke=col, sw=2 if col == "red" else 1)
    s.text(X0 + i * CW + CW / 2, 56 + CW / 2 + 5, Z[i] if i else "–", color=col)
s.save("img/zarray.svg")


# 2. the Z-box at i = 13: [l, r) = [9, 17), mirrored at i - l = 4
def box_fig(fname, i):
    (_, l, r, start, k) = next(t for t in trace if t[0] == i)
    s = SVG(X0 + CW * len(S) + 20, 170)
    for j, ch in enumerate(S):
        s.text(X0 + j * CW + CW / 2, 14, j, size=10, color="gray")
        in_box = l <= j < r
        in_prefix = 0 <= j < r - l
        col = "blue" if in_box or in_prefix else "black"
        s.rect(X0 + j * CW, 22, CW, CW, stroke="black", fill="#eef2ff" if (in_box or in_prefix) else "white")
        s.text(X0 + j * CW + CW / 2, 22 + CW / 2 + 5, ch)
    # brackets
    for a, b, label in [(0, r - l, "s[0 .. r−l)"), (l, r, f"Z-box s[{l} .. {r})")]:
        x1, x2 = X0 + a * CW + 2, X0 + b * CW - 2
        s.path(f"M{x1},{60} L{x1},{68} L{x2},{68} L{x2},{60}", color="blue", arrow=False)
        s.text((x1 + x2) / 2, 84, label, size=12, color="blue")
    # mirror arrow from i to i-l
    xi, xm = X0 + i * CW + CW / 2, X0 + (i - l) * CW + CW / 2
    s.path(f"M{xi},{96} C{xi},{130} {xm},{130} {xm},{98}", color="red")
    s.text((xi + xm) / 2, 140, f"Z[{i}] ≥ min(r − i, Z[{i - l}]) = min({r - i}, {Z[i - l]}) = {start}", size=13, color="red")
    s.text((xi + xm) / 2, 160, f"then compare from offset {start}: Z[{i}] = {k}", size=13, color="black")
    s.save(fname)


box_fig("img/zbox.svg", 13)
print("Z", Z)
print([t for t in trace if t[0] in (5, 13, 14)])
