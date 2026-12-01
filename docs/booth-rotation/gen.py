import sys
sys.path.insert(0, "../tools")
from svg import SVG

S = "baacaa"
N = len(S)
T = S + S
CW, X0 = 30, 90


def booth(s):
    t, f, k, events = s + s, [-1] * 2 * len(s), 0, []
    for j in range(1, len(t)):
        c, i = t[j], f[j - k - 1]
        while i != -1 and c != t[k + i + 1]:
            if c < t[k + i + 1]:
                events.append((j, i, k, j - i - 1)); k = j - i - 1
            i = f[i]
        if c != t[k + i + 1]:
            if c < t[k]: events.append((j, -1, k, j)); k = j
            f[j - k] = -1
        else:
            f[j - k] = i + 1
    return k % len(s), events


K, EVENTS = booth(S)

# 1. all rotations, the least one marked
s = SVG(X0 + CW * N + 160, 30 + 34 * N)
for r in range(N):
    rot = S[r:] + S[:r]
    y = 10 + r * 34
    best = r == K
    s.text(X0 - 12, y + CW / 2 + 5, f"shift {r}", anchor="end", size=12, color="red" if best else "gray")
    for i, ch in enumerate(rot):
        s.rect(X0 + i * CW, y, CW, CW, stroke="red" if best else "black", sw=2 if best else 1)
        s.text(X0 + i * CW + CW / 2, y + CW / 2 + 5, ch, color="red" if best else "black")
    if best: s.text(X0 + N * CW + 12, y + CW / 2 + 5, "least", anchor="start", size=12, color="red")
s.save("img/rotations.svg")

# 2. the switch at j = 6: candidate k = 1 against the rotation starting at 4
j, i, old, new = next(e for e in EVENTS if e[1] >= 0)
s = SVG(X0 + CW * len(T) + 40, 175)
s.text(X0 - 12, 41, "s + s", anchor="end", italic=True)
for x, ch in enumerate(T):
    s.text(X0 + x * CW + CW / 2, 14, x, size=10, color="gray")
    s.rect(X0 + x * CW, 22, CW, CW, stroke="red" if x == j else "black", sw=2 if x == j else 1)
    s.text(X0 + x * CW + CW / 2, 22 + CW / 2 + 5, ch)
for y, start, col, label in [(80, old, "blue", f"candidate k = {old}"), (125, new, "red", f"new k = {new}")]:
    s.text(X0 + start * CW - 10, y + CW / 2 + 5, label, anchor="end", size=12, color=col)
    for q in range(i + 2):
        x = start + q
        last = q == i + 1
        s.rect(X0 + x * CW, y, CW, CW, stroke=col if last else "black", fill="white" if last else "#eef2ff", sw=2 if last else 1)
        s.text(X0 + x * CW + CW / 2, y + CW / 2 + 5, T[x], color=col if last else "black")
s.save("img/switch.svg")
print("least", K, EVENTS)
