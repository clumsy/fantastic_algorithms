"""The length L of the shortest recurrence after each term, for two sequences mod 998244353: one that obeys
an order-4 recurrence (L climbs to 4 and stays) and one of random terms (L follows about i/2)."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = 998244353


def lengths(s):
    C, B, L, m, b, out = [1], [1], 0, 1, 1, []
    for i in range(len(s)):
        d = sum(C[j] * s[i - j] for j in range(L + 1) if j < len(C)) % P
        if d == 0:
            m += 1
        else:
            coef, T = d * pow(b, P - 2, P) % P, C[:]
            C += [0] * max(0, len(B) + m - len(C))
            for j in range(len(B)): C[j + m] = (C[j + m] - coef * B[j]) % P
            if 2 * L <= i: L, B, b, m = i + 1 - L, T, d, 1
            else: m += 1
        out.append(L)
    return out


random.seed(3)
N = 30
c = [5, 0, P - 2, 7]
rec = [random.randrange(P) for _ in range(4)]
for i in range(4, N): rec.append(sum(c[j] * rec[i - 1 - j] for j in range(4)) % P)
rnd = [random.randrange(P) for _ in range(N)]
s = SVG(600, 292)
X = lambda i: 40 + i * 18
Y = lambda l: 236 - l * 13.6
s.line(X(0), Y(0), X(N), Y(0), color="gray", arrow=False)
s.line(X(0), Y(0), X(0), Y(16), color="gray", arrow=False)
for l in (0, 4, 8, 12, 16):
    s.text(X(0) - 8, Y(l) + 6, l, size=17, color="gray", anchor="end")
for i in (0, 10, 20, 30):
    s.text(X(i), Y(0) + 24, i, size=17, color="gray")
s.text(X(N / 2), Y(0) + 48, Plain("numbers seen"), size=18, color="gray")
s.text(X(0) + 10, Y(16) + 6, Plain("length of the rule"), size=18, color="gray", anchor="start")
for seq, col, label, ly in ((rnd, "red", Plain("random"), Y(16) + 6), (rec, "blue", Plain("with a rule"), Y(4) - 12)):
    L = lengths(seq)
    d = f"M{X(0)},{Y(0)}"
    for i, l in enumerate(L):
        d += f" L{X(i)},{Y(L[i - 1] if i else 0)} L{X(i)},{Y(l)}"
    d += f" L{X(N)},{Y(L[-1])}"
    s.path(d, color=col, arrow=False, sw=2)
    s.text(X(N) - (2 if col == "blue" else 60), ly, label, size=18, color=col, anchor="end")
s.save("img/profile.svg")
assert lengths(rec)[7:] == [4] * 23 and 13 < lengths(rnd)[-1] < 17
