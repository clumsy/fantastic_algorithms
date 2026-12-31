"""people: who stands on the letters of ana after each letter of banana; the two finds are slopes (red). mistake: brwn in brown,
without a mistake nobody gets past the r, with one somebody reaches the n."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

def floors(text, word, k):
    B = {}
    for j, c in enumerate(word): B[c] = B.get(c, 0) | 1 << j
    F = [(1 << d) - 1 for d in range(k + 1)]; out = []
    for c in text:
        b = B.get(c, 0); new = [((F[0] << 1) | 1) & b]
        for d in range(1, k + 1): new.append((((F[d] << 1) | 1) & b) | F[d - 1] | (F[d - 1] << 1) | 1 | (new[d - 1] << 1))
        F = new; out.append(F)
    return out

C = 46
def grid(s, x0, y0, text, word, cols, red=()):
    for i, c in enumerate(text): s.text(x0 + i * C + C / 2, y0 - 12, Plain(c), size=21)
    for j, c in enumerate(word): s.text(x0 - 14, y0 + j * C + C / 2 + 7, Plain(c), size=21, anchor="end")
    for i, D in enumerate(cols):
        for j in range(len(word)):
            s.rect(x0 + i * C, y0 + j * C, C, C, stroke="#bbbbbb", fill="white")
            if D >> j & 1: hot = (i, j) in red; s.circle(x0 + i * C + C / 2, y0 + j * C + C / 2, 12, stroke="red" if hot else "blue", fill="#ffe5e5" if hot else "#dde6ff", sw=2)

s = SVG(50 + 6 * C + 10, 40 + 3 * C + 10)
F = [f[0] for f in floors("banana", "ana", 0)]
assert F == [0, 1, 2, 5, 2, 5]
grid(s, 50, 40, "banana", "ana", F, {(e - 2 + j, j) for e in (3, 5) for j in range(3)})
for e in (3, 5):
    for j in range(2): s.line(50 + (e - 2 + j) * C + C / 2 + 9, 40 + j * C + C / 2 + 9, 50 + (e - 1 + j) * C + C / 2 - 9, 40 + (j + 1) * C + C / 2 - 9, color="red", arrow=False, sw=2)
s.save("img/people.svg")

T = floors("brown", "brwn", 1)
assert [f[0] & 15 for f in T] == [1, 2, 0, 0, 0] and T[-1][1] >> 3 & 1 and not any(f[1] >> 3 & 1 for f in T[:-1])
s = SVG(2 * (50 + 5 * C) + 60, 40 + 4 * C + 46)
grid(s, 40, 40, "brown", "brwn", [f[0] & 15 for f in T])
grid(s, 40 + 5 * C + 80, 40, "brown", "brwn", [f[1] & 15 for f in T], {(1, 1), (2, 1), (3, 2), (4, 3)})
s.text(40 + 2.5 * C, 40 + 4 * C + 32, Plain("no mistake"), size=19, color="gray"); s.text(40 + 7.5 * C + 80, 40 + 4 * C + 32, Plain("one mistake"), size=19, color="gray")
s.save("img/mistake.svg")
