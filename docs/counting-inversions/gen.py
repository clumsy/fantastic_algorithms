"""Two rankings of six wines joined by lines: every crossing is a pair the judges order differently. Above the first
ranking, the places that the second judge gives: the queue in which these pairs stand the wrong way round."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A = list("ABCDEF")
B = list("CABEDF")
pos = {x: i for i, x in enumerate(B)}
seq = [pos[x] for x in A]
pairs = [(A[i], A[j]) for i in range(6) for j in range(i + 1, 6) if seq[i] > seq[j]]
crossing = {x for p in pairs for x in p}
DX, X0, YA, YB = 80, 110, 66, 206
s = SVG(X0 + 6 * DX, 250)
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
s.text(20, 25, Plain("place with"), anchor="start", size=13, color="blue")
s.text(20, 40, Plain("judge 2"), anchor="start", size=13, color="blue")
for i, j in enumerate(seq):
    s.text(X0 + i * DX, 33, str(j + 1), size=15, color="blue")
assert [j + 1 for j in seq] == [2, 3, 1, 5, 4, 6] and pairs == [("A", "C"), ("B", "C"), ("D", "E")]
s.save("img/crossings.svg")
print(seq, pairs)
