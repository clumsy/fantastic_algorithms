import sys
sys.path.insert(0, "../tools")
from svg import SVG

N, K = 10, 4
# a worked run: (j, t) pairs, chosen to include one collision
STEPS = [(7, 3), (8, 8), (9, 3), (10, 6)]
CW = 32


def run(steps):
    S, rows = [], []
    for j, t in steps:
        pick = j if t in S else t
        S.append(pick)
        rows.append((j, t, pick, list(S)))
    return rows


rows = run(STEPS)
X0, Y0 = 170, 34
s = SVG(X0 + CW * N + 30, Y0 + len(rows) * (CW + 14) + 10)
for v in range(1, N + 1):
    s.text(X0 + (v - 1) * CW + CW / 2, Y0 - 10, v, size=12, color="gray")
for r, (j, t, pick, S) in enumerate(rows):
    y = Y0 + r * (CW + 14)
    collide = pick != t
    s.text(X0 - 14, y + CW / 2 + 5, f"j = {j}, t = {t}" + (" → j" if collide else ""), anchor="end", size=13,
           color="blue" if collide else "black")
    for v in range(1, N + 1):
        in_range = v <= j
        col = "blue" if v == pick and collide else "red" if v == pick else "black"
        if v == t and collide:
            col = "gray"
        fill = "white" if in_range else "#f2f2f2"
        s.rect(X0 + (v - 1) * CW, y, CW, CW, stroke=col if col != "gray" else "black", sw=2 if col in ("red", "blue") else 1, fill=fill)
        if v in S:
            s.text(X0 + (v - 1) * CW + CW / 2, y + CW / 2 + 5, "●", color=col if col in ("red", "blue") else "black", size=14)
        if v == t and collide:
            s.text(X0 + (v - 1) * CW + CW / 2, y - 2, "t", color="gray", size=11)
s.save("img/run.svg")
print([(j, t, p) for j, t, p, _ in rows], "final", sorted(rows[-1][3]))

# the two cases of the proof for one step: j = 5, S of size 2 in 1..4
s = SVG(520, 150)
for panel, (title, S, t, pick, note) in enumerate([
        ("t is new", [2, 4], 3, 3, "add t"),
        ("t already in S", [2, 4], 4, 5, "add j instead")]):
    x0 = 20 + panel * 260
    s.text(x0 + 2.5 * CW, 20, title, italic=True)
    y = 36
    for v in range(1, 6):
        col = "red" if v == pick else "black"
        s.rect(x0 + (v - 1) * CW, y, CW, CW, stroke=col, sw=2 if col == "red" else 1)
        if v in S or v == pick:
            s.text(x0 + (v - 1) * CW + CW / 2, y + CW / 2 + 5, "●", color=col)
        s.text(x0 + (v - 1) * CW + CW / 2, y + CW + 14, v, size=11, color="gray")
    s.line(x0 + (t - 1) * CW + CW / 2, y + CW + 40, x0 + (t - 1) * CW + CW / 2, y + CW + 20, color="blue")
    s.text(x0 + (t - 1) * CW + CW / 2, y + CW + 54, f"t = {t}", color="blue", size=12)
    s.text(x0 + 5 * CW + 10, y + CW / 2 + 5, note, anchor="start", color="red", size=13)
s.save("img/cases.svg")
