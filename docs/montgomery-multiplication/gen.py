"""redc: one Montgomery product for n = 97, R = 128: a = 45 and b = 78 in Montgomery form, their product t, the
multiple m n that clears t's low 7 bits, the sum, the shift right by 7, and the check against 45 * 78 mod 97."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

n, k = 97, 7
R = 1 << k
nprime = (-pow(n, -1, R)) % R
a, b = 45, 78
A, B = a * R % n, b * R % n
t = A * B
m = (t % R) * nprime % R
s_ = t + m * n
assert s_ % R == 0
u = s_ >> k
res = u - n if u >= n else u
assert res == a * b * R % n
assert res * pow(R, -1, n) % n == a * b % n

def bits(x, w=21):
    return format(x, "b").rjust(w)
s = SVG(760, 330)
s.text(20, 28, f"n = {n}, R = 2⁷ = {R}, n′ = −n⁻¹ mod R = {nprime}", size=13, anchor="start")
s.text(20, 50, f"Montgomery forms: a = {a} → aR mod n = {A},  b = {b} → bR mod n = {B}", size=13, anchor="start")
rows = [
    ("t = (aR)(bR)", t, "black", False),
    ("m = (t mod R) · n′ mod R", m, "gray", True),
    ("m · n", m * n, "blue", False),
    (Tex("$t + mn$"), s_, "black", False),
]
X0, Y0 = 20, 90
XE, CW = 480, 7.83          # right edge of the binary column, Menlo 13 px advance
mono = 'font-family="Menlo, monospace"'
for i, (label, v, col, small) in enumerate(rows):
    y = Y0 + 32 * i
    s.text(X0, y, label, size=13, color=col, anchor="start")
    s.text(X0 + 260, y, f"{v:,}", size=13, color=col, anchor="end")
    b_ = bits(v)
    hi, lo = b_[:-k], b_[-k:]
    s.parts.append(f'<text x="{XE}" y="{y}" font-size="13" {mono} text-anchor="end" fill="{col}">{hi.strip()}<tspan fill="{"red" if i == 3 else col}">{lo}</tspan></text>')
yl = Y0 + 32 * 3 + 8
s.line(XE - 14 * CW, yl - 30, XE, yl - 30, color="gray", arrow=False)
s.text(XE + 14, Y0 + 32 * 3, "low 7 bits all zero", size=12, color="red", anchor="start")
y = Y0 + 32 * 4 + 14
s.text(X0, y, "shift right by 7", size=13, anchor="start"); s.text(X0 + 260, y, f"{u:,}", size=13, anchor="end")
s.parts.append(f'<text x="{XE - k * CW:.1f}" y="{y}" font-size="13" {mono} text-anchor="end">{u:b}</text>')
y += 32
s.text(X0, y, Tex(r"minus $n$ if $\ge n$") if u >= n else "already below n", size=13, anchor="start"); s.text(X0 + 260, y, f"{res}", size=13, color="red", anchor="end")
s.text(X0 + 290, y, f"= abR mod n = {a}·{b}·{R} mod {n}", size=13, anchor="start")
y += 32
s.text(X0, y, f"back from Montgomery form: {res} · R⁻¹ mod n = {res * pow(R, -1, n) % n} = {a}·{b} mod {n}, and no division by {n} was needed", size=12, color="gray", anchor="start")
s.save("img/redc.svg")
print(nprime, A, B, t, m, s_, u, res)
