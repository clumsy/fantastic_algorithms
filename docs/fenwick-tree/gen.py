import sys
sys.path.insert(0, "../tools")
from svg import SVG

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
X0, Y0 = 30, 20
LEVEL_H = 34


def figure(fname, red=(), blue=(), red_cells=(), blue_cells=(), note=None):
    levels = 5  # lowbit in 1, 2, 4, 8, 16
    H = Y0 + levels * LEVEL_H + 90 + (20 if note else 0)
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
            s.text((x1 + x2) / 2, y + LEVEL_H / 2, T[i], size=12, color=col)
        else:
            s.text(x2 - 4, y + LEVEL_H / 2, f"t[{i}] = {T[i]}", size=12, anchor="end", color=col)
    for i in range(1, N + 1):
        col = "red" if i in red_cells else "blue" if i in blue_cells else "black"
        s.rect(X0 + (i - 1) * CW, base + 6, CW, 28, stroke=col, sw=2 if col != "black" else 1)
        s.text(X0 + (i - 1) * CW + CW / 2, base + 25, A[i - 1], color=col)
        s.text(X0 + (i - 1) * CW + CW / 2, base + 50, i, size=12)
        s.text(X0 + (i - 1) * CW + CW / 2, base + 64, format(i, "05b"), size=10, color="gray")
    s.text(X0 - 8, base + 25, "a", italic=True, anchor="end")
    if note:
        s.text(X0, H - 8, note[0], anchor="start", size=13, color=note[1])
    s.save(fname)


figure("img/intervals.svg")
figure("img/query.svg", red={13, 12, 8}, red_cells=set(range(1, 14)),
       note=(f"prefix(13) = t[13] + t[12] + t[8] = {T[13]} + {T[12]} + {T[8]} = {T[13] + T[12] + T[8]}", "red"))
figure("img/update.svg", blue={5, 6, 8, 16}, blue_cells={5},
       note=("add(5, δ) changes t[5], t[6], t[8] and t[16]: every interval containing position 5", "blue"))
print("t =", T[1:])


# --- lowerBound descent figure ---
A = [5, 2, 9, 1, 3, 6, 4, 8, 2, 7, 1, 5, 3, 9, 6, 2]
N = len(A)
lowbit = lambda i: i & -i
T = [0] * (N + 1)
for i in range(1, N + 1):
    T[i] += A[i - 1]
    j = i + lowbit(i)
    if j <= N: T[j] += T[i]

target = 40
pos, rem, steps, step = 0, target, [], 16
while step:
    nxt = pos + step
    if nxt <= N:
        take = T[nxt] < rem
        steps.append((step, nxt, T[nxt], rem, take))
        if take: pos, rem = nxt, rem - T[nxt]
    step >>= 1
ans = pos + 1
prefix = [sum(A[:i]) for i in range(N + 1)]
assert prefix[ans] >= target > prefix[ans - 1]

CW, LH, X0, Y0 = 38, 34, 30, 20
s = SVG(X0 * 2 + N * CW, Y0 + 5 * LH + 120)
base = Y0 + 5 * LH
visited = {n for _, n, _, _, _ in steps}
taken = {n for _, n, _, _, t in steps if t}
for i in range(1, N + 1):
    lb = lowbit(i); lvl = lb.bit_length() - 1
    y = base - (lvl + 1) * LH + 6
    x1, x2 = X0 + (i - lb) * CW + 3, X0 + i * CW - 3
    col = "blue" if i in taken else "red" if i in visited else "black"
    s.rect(x1, y, x2 - x1, LH - 12, stroke=col, sw=2 if col != "black" else 1, fill="white" if col != "black" else "#eeeeee")
    s.text((x1 + x2) / 2 if lb == 1 else x2 - 4, y + LH / 2, T[i] if lb == 1 else f"t[{i}] = {T[i]}", size=12, anchor="middle" if lb == 1 else "end", color=col)
for i in range(1, N + 1):
    col = "blue" if i <= pos else "red" if i == ans else "black"
    s.rect(X0 + (i - 1) * CW, base + 6, CW, 28, stroke=col, sw=2 if col != "black" else 1)
    s.text(X0 + (i - 1) * CW + CW / 2, base + 25, A[i - 1], color=col)
    s.text(X0 + (i - 1) * CW + CW / 2, base + 50, i, size=12)
line = "; ".join(f"t[{n}] = {v} {'<' if t else '≥'} {r}" for _, n, v, r, t in steps)
s.text(X0, base + 76, f"lowerBound({target}): {line}", anchor="start", size=12, color="black")
s.text(X0, base + 96, f"answer {ans}: a[1..{ans}] sums to {prefix[ans]}, the first prefix ≥ {target}", anchor="start", size=12, color="red")
s.save("img/descent.svg")
print(steps, ans)
