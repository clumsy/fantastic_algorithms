"""The butterfly network of an 8-point FFT: inputs in bit-reversed order, three stages of butterflies."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
N = 8
rev = [int(f"{i:03b}"[::-1], 2) for i in range(N)]
X0, Y0, DX, DY = 70, 30, 150, 40
s = SVG(X0 + 3 * DX + 120, Y0 + N * DY + 30)
for i in range(N):
    s.text(X0 - 14, Y0 + i * DY + 5, f"a{rev[i]}", anchor="end", size=13, italic=True)
    s.text(X0 + 3 * DX + 14, Y0 + i * DY + 5, f"A{i}", anchor="start", size=13, italic=True)
COL = ["blue", "red", "#2a8a2a"]
for st in range(3):
    half = 1 << st
    x1, x2 = X0 + st * DX, X0 + (st + 1) * DX
    for i in range(N):
        s.line(x1, Y0 + i * DY, x2, Y0 + i * DY, color="#cccccc", arrow=False)
    for blk in range(0, N, 2 * half):
        for k in range(half):
            a, b = blk + k, blk + k + half
            s.line(x1, Y0 + a * DY, x2, Y0 + b * DY, color=COL[st], arrow=False)
            s.line(x1, Y0 + b * DY, x2, Y0 + a * DY, color=COL[st], arrow=False)
            if k == 0 and blk == 0: s.text((x1 + x2) / 2, Y0 + N * DY, f"stage {st + 1}: size {2 * half}", size=11, color=COL[st])
for st in range(4):
    for i in range(N):
        s.circle(X0 + st * DX, Y0 + i * DY, 3, stroke="black", fill="black")
s.save("img/butterfly.svg")
