"""The slips of a Fenwick tree above sixteen days: all of them, the three that make the sum of the first 13 days, and the
four that change with day 5."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A = [5, 2, 9, 1, 3, 6, 4, 8, 2, 7, 1, 5, 3, 9, 6, 2]
N = len(A)


def lowbit(i):
    return i & -i


def build(a):
    t = [0] * (len(a) + 1)
    for i in range(1, len(a) + 1):
        t[i] += a[i - 1]
        j = i + lowbit(i)
        if j <= len(a):
            t[j] += t[i]
    return t


T = build(A)
CW = 38
X0, Y0 = 8, 6
LEVEL_H = 34


def figure(fname, red=(), blue=(), red_cells=(), blue_cells=(), note=None):
    levels = 5  # lowbit in 1, 2, 4, 8, 16
    H = Y0 + levels * LEVEL_H + 62 + (26 if note else 0)
    s = SVG(X0 * 2 + N * CW, H)
    base = Y0 + levels * LEVEL_H  # top of the array row
    for i in range(1, N + 1):
        lb = lowbit(i)
        lvl = lb.bit_length() - 1
        y = base - (lvl + 1) * LEVEL_H + 6
        x1, x2 = X0 + (i - lb) * CW + 3, X0 + i * CW - 3
        col = "red" if i in red else "blue" if i in blue else "black"
        s.rect(x1, y, x2 - x1, LEVEL_H - 12, stroke=col, sw=2 if col != "black" else 1,
               fill="#eeeeee" if col == "black" else "white")
        if lb == 1:  # too narrow for a label; the column already says which i
            s.text((x1 + x2) / 2, y + LEVEL_H / 2, Plain(str(T[i])), size=16, color=col)
        else:
            s.text((x1 + x2) / 2, y + LEVEL_H / 2, Plain(str(T[i])), size=16, color=col)
    for i in range(1, N + 1):
        col = "red" if i in red_cells else "blue" if i in blue_cells else "black"
        s.rect(X0 + (i - 1) * CW, base + 6, CW, 28, stroke=col, sw=2 if col != "black" else 1)
        s.text(X0 + (i - 1) * CW + CW / 2, base + 26, Plain(str(A[i - 1])), size=17, color=col)
        s.text(X0 + (i - 1) * CW + CW / 2, base + 54, Plain(str(i)), size=15, color="gray")
    if note:
        s.text(X0, H - 8, Plain(note[0]), anchor="start", size=19, color=note[1])
    s.save(fname)


figure("img/intervals.svg")
figure("img/query.svg", red={13, 12, 8}, red_cells=set(range(1, 14)),
       note=(f"{T[8]} + {T[12]} + {T[13]} = {T[13] + T[12] + T[8]}", "red"))
figure("img/update.svg", blue={5, 6, 8, 16}, blue_cells={5},
       note=("slips 5, 6, 8 and 16 change", "blue"))
assert T[1:9] == [5, 7, 9, 17, 3, 9, 4, 38]
