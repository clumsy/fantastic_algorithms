"""Toy RSA with p = 61, q = 53: n = 3233, lambda = lcm(60, 52) = 780, e = 17, d = 17^-1 mod 780 = 413. The message
65 encrypts to 65^17 mod 3233 = 2790. Decryption directly, 2790^413 mod 3233, or by the Chinese remainder theorem:
mod 61 with exponent 413 mod 60 = 53, mod 53 with 413 mod 52 = 49, then recombined."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG, Tex

svg.COLORS["green"] = "#2a8a2a"
p, q, e = 61, 53, 17
n = p * q; lam = 780; d = pow(e, -1, lam); m = 65; c = pow(m, e, n)
m1, m2 = pow(c, d % (p - 1), p), pow(c, d % (q - 1), q); qinv = pow(q, -1, p); h = qinv * (m1 - m2) % p; mm = m2 + h * q
assert (n, d, c, mm) == (3233, 413, 2790, 65)
s = SVG(560, 250)
rows = [("key", "black", [f"p = {p}, q = {q}, n = p q = {n}", f"λ = lcm(p−1, q−1) = {lam}", f"e = {e}, d = e⁻¹ mod λ = {d}", "public (n, e); private d"]),
        ("encrypt", "blue", [f"m = {m}", f"c = mᵉ mod n = {m}^{e} mod {n}", Tex(rf"$\quad = {c}$")]),
        ("decrypt", "red", [f"m = cᵈ mod n = {c}^{d} mod {n} = {pow(c, d, n)}"]),
        ("with CRT", "green", [f"m₁ = c^(d mod 60) mod 61 = {c % p}^{d % (p - 1)} mod 61 = {m1}", f"m₂ = c^(d mod 52) mod 53 = {c % q}^{d % (q - 1)} mod 53 = {m2}", f"m = m₂ + q ((m₁ − m₂) q⁻¹ mod p) = {m2} + 53 × {h} = {mm}"])]
y = 24
for title, col, lines in rows:
    s.text(20, y, title, size=13, color=col, anchor="start")
    for k, t in enumerate(lines):
        s.text(110, y + 18 * k, t, size=12, color="black" if title == "key" else col, anchor="start")
    y += 18 * len(lines) + 12
s.save("img/toy.svg")
