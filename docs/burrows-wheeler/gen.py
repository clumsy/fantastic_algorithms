"""The sorted rotations of banana$, with the first and last columns, and the LF links for the a's."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

S = "banana$"
rot = sorted(S[i:] + S[:i] for i in range(len(S)))
CW, RH, X0, Y0 = 26, 26, 60, 40
n = len(S)
s = SVG(X0 + n * CW + 260, Y0 + n * RH + 56)
s.text(X0 + CW / 2, Y0 - 14, "F", size=13, color="blue", italic=True)
s.text(X0 + (n - 0.5) * CW, Y0 - 14, "L", size=13, color="red", italic=True)
for r, row in enumerate(rot):
    y = Y0 + r * RH
    s.text(X0 - 14, y + 18, r, size=11, color="gray")
    for c, ch in enumerate(row):
        first, last = c == 0, c == n - 1
        s.rect(X0 + c * CW, y, CW, RH, fill="#eef2ff" if first else "#ffe2d9" if last else "white", stroke="#cccccc")
        s.text(X0 + c * CW + CW / 2, y + 18, ch, size=14, color="blue" if first else "red" if last else "gray")
L = "".join(r[-1] for r in rot)
dollar = lambda t: t.replace("$", r"\$")
# the a's in L, in order, are the a's in F, in order
la = [r for r in range(n) if rot[r][-1] == "a"]
fa = [r for r in range(n) if rot[r][0] == "a"]
FX = X0 + n * CW + 110                      # a copy of F, to point at
s.text(FX + CW / 2, Y0 - 14, "F", size=13, color="blue", italic=True)
for r, row in enumerate(rot):
    s.rect(FX, Y0 + r * RH, CW, RH, fill="#eef2ff", stroke="#cccccc")
    s.text(FX + CW / 2, Y0 + r * RH + 18, row[0], size=14, color="blue")
for k, (ri, fi) in enumerate(zip(la, fa)):
    x1, y1, x2, y2 = X0 + n * CW + 3, Y0 + ri * RH + 13, FX - 3, Y0 + fi * RH + 13
    s.path(f"M{x1},{y1} C{x1 + 50},{y1} {x2 - 50},{y2} {x2},{y2}", color="red", arrow=True)
    s.text(FX + CW + 8, Y0 + fi * RH + 17, f"a #{k + 1}", anchor="start", size=11, color="red")
s.text(14, Y0 + n * RH + 24, Tex(f'sorted rotations of "{dollar(S)}": the last column $L$ = "{dollar(L)}" is the transform, the first column $F$ is $L$ sorted'), anchor="start", size=11, color="gray")
s.text(14, Y0 + n * RH + 40, Tex(r"the $k$-th a in $L$ is the $k$-th a in $F$ (the same a): following these links from the \$ row spells banana backwards"), anchor="start", size=11, color="gray")
s.save("img/rotations.svg")
print(L, la, fa)
