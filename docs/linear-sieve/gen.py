"""sieve: the numbers 2 to 49, coloured by the smallest divisor that crosses them out; primes have a thick frame."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

N = 49
spf, primes, times = [0] * (N + 1), [], [0] * (N + 1)
for i in range(2, N + 1):
    if not spf[i]: spf[i] = i; primes.append(i)
    for p in primes:
        if p * i > N: break
        spf[p * i] = p; times[p * i] += 1
        if i % p == 0: break
assert all(times[m] == (0 if m in primes else 1) for m in range(2, N + 1))
COL = {2: "#dde6ff", 3: "#ffe2d9", 5: "#dff2dd", 7: "#ecd9f7"}
C, X0, Y0, PER = 62, 8, 8, 8
s = SVG(X0 * 2 + PER * C, Y0 * 2 + 6 * 46)
for m in range(2, N + 1):
    k = m - 2; x, y = X0 + (k % PER) * C, Y0 + (k // PER) * 46; prime = spf[m] == m
    if not prime: s.rect(x, y, C, 46, stroke="#999999", fill=COL[spf[m]])
for m in range(2, N + 1):
    k = m - 2; x, y = X0 + (k % PER) * C, Y0 + (k // PER) * 46; prime = spf[m] == m
    if prime: s.rect(x + 1, y + 1, C - 2, 44, stroke="black", fill="white", sw=2.6)
    s.text(x + C / 2, y + (30 if prime else 21), Plain(str(m)), size=20 if prime else 18)
    if not prime: s.text(x + C / 2, y + 39, Plain(f"{spf[m]} · {m // spf[m]}"), size=15, color="gray")
s.save("img/sieve.svg")
