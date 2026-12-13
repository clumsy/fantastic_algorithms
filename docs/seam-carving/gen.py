"""table: a 5 x 6 grid of pixel energies (left) and the dynamic program's table M (right), where each entry is the
pixel's energy plus the smallest of the three entries above it. The cheapest seam ends at the smallest entry of the
last row and is traced back up (red)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

E = [[5, 8, 2, 9, 4, 6], [7, 1, 6, 3, 8, 5], [4, 9, 2, 7, 1, 6], [8, 3, 5, 2, 9, 4], [2, 6, 8, 4, 3, 7]]
H, W = len(E), len(E[0])
M = [E[0][:]]; F = [[0] * W]
for i in range(1, H):
    m, f = [], []
    for j in range(W):
        b = min([k for k in (j - 1, j, j + 1) if 0 <= k < W], key=lambda k: M[i - 1][k]); m.append(E[i][j] + M[i - 1][b]); f.append(b)
    M.append(m); F.append(f)
j = min(range(W), key=lambda k: M[H - 1][k]); seam = [0] * H
for i in range(H - 1, -1, -1): seam[i] = j; j = F[i][j]
s = SVG(620, 250)
for k, (T, title) in enumerate(((E, "energy e"), (M, "M = e + min of the three above"))):
    x0 = 20 + k * 320
    for i in range(H):
        for j in range(W):
            on = seam[i] == j
            s.rect(x0 + j * 44, 20 + i * 40, 42, 38, stroke="#d63031" if on else "#bbbbbb", fill="#ffe0e0" if on else "white", sw=2 if on else 0.8)
            s.text(x0 + j * 44 + 21, 20 + i * 40 + 25, str(T[i][j]), size=16, color="#d63031" if on else "black")
    s.text(x0 + 132, 242, title, size=15, color="gray")
s.save("img/table.svg")
print(seam, M[-1])
