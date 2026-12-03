"""Two rankings of six wines joined by lines: every crossing is a pair the judges order differently."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

A = list("ABCDEF")
B = list("CABEDF")
pos = {x: i for i, x in enumerate(B)}
seq = [pos[x] for x in A]
pairs = [(A[i], A[j]) for i in range(6) for j in range(i + 1, 6) if seq[i] > seq[j]]
crossing = {x for p in pairs for x in p}
DX, X0, YA, YB = 80, 90, 40, 190
s = SVG(X0 + 6 * DX, 270)
s.text(20, YA + 5, "judge 1", anchor="start", size=13, color="gray")
s.text(20, YB + 5, "judge 2", anchor="start", size=13, color="gray")
for i, x in enumerate(A):
    j = pos[x]
    bad = any(x in p for p in pairs)
    s.line(X0 + i * DX, YA + 16, X0 + j * DX, YB - 16, color="red" if bad else "#999999", arrow=False, sw=2 if bad else 1)
for row, y in ((A, YA), (B, YB)):
    for i, x in enumerate(row):
        s.circle(X0 + i * DX, y, 15, fill="white")
        s.text(X0 + i * DX, y + 5, x, size=14)
s.text(20, 238, f"{len(pairs)} crossings = {len(pairs)} pairs ordered differently: " + ", ".join("".join(p) for p in pairs) + f"; Kendall's tau = 1 - 2 × {len(pairs)} / 15 = {1 - 2 * len(pairs) / 15:.2f}", anchor="start", size=11, color="gray")
s.text(20, 254, f"reading judge 1's order in judge 2's positions gives {' '.join(map(str, seq))}, whose inversions are those pairs", anchor="start", size=11, color="gray")
s.save("img/crossings.svg")
print(seq, pairs)
