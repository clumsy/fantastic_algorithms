"""Numbers 2..71: primes in black; every composite coloured by its smallest prime factor, the one that crosses it out."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
N = 71
spf = [0] * (N + 1); primes = []
for i in range(2, N + 1):
    if not spf[i]: spf[i] = i; primes.append(i)
    for p in primes:
        if p > spf[i] or p * i > N: break
        spf[p * i] = p
COL = {2: "#dde6ff", 3: "#ffe2d9", 5: "#dff2dd", 7: "#f3e0ff"}
CW, CH, X0, Y0, PER = 52, 40, 20, 20, 10
s = SVG(X0 + PER * CW + 20, Y0 + 7 * CH + 50)
for m in range(2, N + 1):
    k = m - 2; x, y = X0 + (k % PER) * CW, Y0 + (k // PER) * CH
    prime = spf[m] == m
    s.rect(x, y, CW, CH, stroke="black", fill="white" if prime else COL.get(spf[m], "#eeeeee"), sw=2 if prime else 1)
    s.text(x + CW / 2, y + 17, m, size=14, color="black")
    if not prime: s.text(x + CW / 2, y + 33, f"{spf[m]}·{m // spf[m]}", size=10, color="gray")
s.text(X0, Y0 + 7 * CH + 30, "each composite m is crossed out once, as p · (m / p) with p its smallest prime factor (colour)", anchor="start", size=12, color="gray")
s.save("img/sieve.svg")
