"""batch: Montgomery's trick for 3, 5 and 7 modulo 11. Going right, the products; one inversion of the last product; going
left, the inverse of what is still left, from which each number's own inverse comes."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

p = 11
a = [3, 5, 7]
c = [3]
for x in a[1:]:
    c.append(c[-1] * x % p)
hand = [0, 0, pow(c[2], -1, p)]
for i in (2, 1):
    hand[i - 1] = hand[i] * a[i] % p
inv = [hand[i] * (c[i - 1] if i else 1) % p for i in range(3)]
assert c == [3, 4, 6] and hand == [4, 3, 2] and inv == [4, 9, 8] and all(x * y % p == 1 for x, y in zip(a, inv))

s = SVG(430, 272)
X, W = (lambda i: 150 + i * 115), 50
rows = [("numbers", 14, a, "black", "none"), ("products", 74, c, "black", "none"), ("in hand", 154, hand, "blue", "none"), ("inverses", 226, inv, "blue", "#dde6ff")]
for name, y, values, col, fill in rows:
    s.text(8, y + 21, Plain(name), size=16, color="gray", anchor="start")
    for i, v in enumerate(values):
        if name != "numbers":
            s.rect(X(i) - W / 2, y, W, 30, stroke=col, fill=fill)
        s.text(X(i), y + 21, Plain(str(v)), size=18, color=col)
for i in (0, 1):
    s.line(X(i) + W / 2, 89, X(i + 1) - W / 2 - 2, 89)
    s.text((X(i) + X(i + 1)) / 2, 82, Plain(f"× {a[i + 1]}"), size=15, color="gray")
    s.line(X(i + 1) - W / 2, 169, X(i) + W / 2 + 2, 169, color="blue")
    s.text((X(i) + X(i + 1)) / 2, 162, Plain(f"× {a[i + 1]}"), size=15, color="gray")
s.line(X(2), 105, X(2), 152, color="red", sw=1.6)
s.text(X(2) - 10, 134, Plain("invert once"), size=15, color="red", anchor="end")
for i in range(3):
    s.line(X(i), 185, X(i), 224, color="gray")
    if i:
        s.text(X(i) + 7, 210, Plain(f"× {c[i - 1]}"), size=15, color="gray", anchor="start")
s.save("img/batch.svg")
print(c, hand, inv)

# wilson: the residues 1 to 10 modulo 11 on a circle, each joined to its inverse. Every chord multiplies to 1;
# only 1 and 10 are their own inverses, so 10! = 1 * 10 = -1 (mod 11).
import math
p = 11
pairs = sorted({tuple(sorted((x, pow(x, p - 2, p)))) for x in range(1, p)})
selfs = [x for x in range(1, p) if x * x % p == 1]
assert selfs == [1, p - 1] and math.factorial(p - 1) % p == p - 1
s = SVG(560, 320)
cx, cy, R = 170, 160, 120
pos = {x: (cx + R * math.sin(2 * math.pi * (x - 1) / (p - 1)), cy - R * math.cos(2 * math.pi * (x - 1) / (p - 1))) for x in range(1, p)}
for a_, b_ in pairs:
    if a_ != b_:
        s.line(*pos[a_], *pos[b_], color="blue", arrow=False, sw=1.5)
for x, (x_, y_) in pos.items():
    s.circle(x_, y_, 17, stroke="red" if x in selfs else "blue", fill="white", sw=2)
    s.text(x_, y_ + 6, x, size=17, color="red" if x in selfs else "black")
X = 330
s.text(X, 50, "product 1 (mod 11):", size=17, color="gray", anchor="start")
for k, (a_, b_) in enumerate([q for q in pairs if q[0] != q[1]]):
    s.text(X, 80 + k * 26, f"{a_} · {b_} = {a_ * b_} ≡ 1", size=17, color="blue", anchor="start")
s.text(X, 194, "own inverses: 1, 10", size=17, color="red", anchor="start")
s.text(X, 234, "10! ≡ 1 · 10 ≡ −1", size=18, anchor="start")
s.text(X, 260, f"10! = {math.factorial(10):,}", size=16, color="gray", anchor="start")
s.save("img/wilson.svg")
print("wilson", pairs)
